"""
Varakuntla Grama Panchayat Election Polling System
Author: Ravindra Kumar
KodNest Python Project

A complete polling system with:
1. Public Voter Interface (Displays candidate real pictures & symbols, records vote, hides percentages).
2. Secure Admin Dashboard (View real-time vote counts, percentages, leader, reset option).
"""

import os
import sqlite3
from datetime import datetime
from flask import Flask, render_template, request, jsonify, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "varakuntla_panchayat_secret_key_2026"

DB_FILE = os.path.join(os.path.dirname(__file__), "polling.db")
ADMIN_PASSWORD = "admin"  # Default admin password: change anytime

def get_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    
    # Candidates table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS candidates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            candidate_key TEXT UNIQUE,
            name_te TEXT NOT NULL,
            name_en TEXT NOT NULL,
            symbol_te TEXT NOT NULL,
            symbol_en TEXT NOT NULL,
            card_image TEXT NOT NULL,
            symbol_image TEXT NOT NULL,
            color TEXT NOT NULL,
            votes INTEGER DEFAULT 0
        )
    """)
    
    # Votes audit log
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS votes_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            candidate_id INTEGER,
            voter_ip TEXT,
            voted_at TEXT,
            FOREIGN KEY (candidate_id) REFERENCES candidates(id)
        )
    """)
    
    # Insert default candidates from the poster if table is empty
    cursor.execute("SELECT COUNT(*) FROM candidates")
    if cursor.fetchone()[0] == 0:
        candidates_data = [
            (
                "konda_akkamma",
                "కొండ అక్కమ్మ",
                "Konda Akkamma",
                "మంచం",
                "Cot (Charpai)",
                "/static/images/c1_full.png",
                "/static/images/symbol_cot.png",
                "#dc2626",
                0
            ),
            (
                "panga_nagamma",
                "పంగా నాగమ్మ",
                "Panga Nagamma",
                "కత్తెర",
                "Scissors",
                "/static/images/c2_full.png",
                "/static/images/symbol_scissors.png",
                "#2563eb",
                0
            ),
            (
                "boyilla_venkata_subbamma",
                "బోయిళ్ల వెంకట సుబ్బమ్మ",
                "Boyilla Venkata Subbamma",
                "ఉంగరం",
                "Diamond Ring",
                "/static/images/c3_full.png",
                "/static/images/symbol_ring.png",
                "#15803d",
                0
            )
        ]
        cursor.executemany("""
            INSERT INTO candidates 
            (candidate_key, name_te, name_en, symbol_te, symbol_en, card_image, symbol_image, color, votes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, candidates_data)
    
    conn.commit()
    conn.close()

# Initialize DB on start
init_db()


@app.route("/")
def index():
    """Public voting page - candidates and symbols shown, NO results or percentages displayed"""
    conn = get_db()
    candidates = conn.execute("SELECT id, name_te, name_en, symbol_te, symbol_en, card_image, symbol_image, color FROM candidates").fetchall()
    conn.close()
    return render_template("index.html", candidates=candidates)


@app.route("/api/vote", methods=["POST"])
def vote():
    """Cast a vote. Increases voting count, does NOT disclose results to voter."""
    data = request.get_json() or {}
    candidate_id = data.get("candidate_id")
    
    if not candidate_id:
        return jsonify({"success": False, "message": "దయచేసి ఒక అభ్యర్థిని ఎంచుకోండి (Please select a candidate)"}), 400

    voter_ip = request.remote_addr or "unknown"
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = get_db()
    cursor = conn.cursor()

    # Check candidate validity
    candidate = cursor.execute("SELECT id, name_te FROM candidates WHERE id = ?", (candidate_id,)).fetchone()
    if not candidate:
        conn.close()
        return jsonify({"success": False, "message": "చెల్లని అభ్యర్థి (Invalid Candidate)"}), 404

    # Increment vote
    cursor.execute("UPDATE candidates SET votes = votes + 1 WHERE id = ?", (candidate_id,))
    cursor.execute("INSERT INTO votes_log (candidate_id, voter_ip, voted_at) VALUES (?, ?, ?)",
                   (candidate_id, voter_ip, now_str))
    conn.commit()
    conn.close()

    return jsonify({
        "success": True,
        "message": f"{candidate['name_te']} గారికి మీ ఓటు విజయవంతంగా నమోదైంది! (Your vote has been recorded successfully!)"
    })


@app.route("/admin", methods=["GET", "POST"])
def admin():
    """Admin page - Password protected. Shows live percentages and vote breakdown."""
    error = None
    if request.method == "POST":
        password = request.form.get("password", "")
        if password == ADMIN_PASSWORD:
            session["admin_logged_in"] = True
            return redirect(url_for("admin"))
        else:
            error = "తప్పుడు పాస్‌వర్డ్! దయచేసి మళ్లీ ప్రయత్నించండి (Incorrect Password! Please try again)"

    if not session.get("admin_logged_in"):
        return render_template("admin_login.html", error=error)

    # Fetch stats
    stats = get_voting_stats()
    return render_template("admin.html", **stats)


def get_voting_stats():
    conn = get_db()
    candidates = conn.execute("SELECT * FROM candidates ORDER BY votes DESC, id ASC").fetchall()
    total_votes = sum(c["votes"] for c in candidates)
    
    candidate_list = []
    leader = None
    max_votes = -1

    for c in candidates:
        v = c["votes"]
        pct = round((v / total_votes * 100), 1) if total_votes > 0 else 0.0
        c_dict = dict(c)
        c_dict["percentage"] = pct
        candidate_list.append(c_dict)

        if v > max_votes and v > 0:
            max_votes = v
            leader = c_dict

    conn.close()
    return {
        "candidates": candidate_list,
        "total_votes": total_votes,
        "leader": leader
    }


@app.route("/api/admin/results")
def admin_results():
    """Real-time JSON endpoint for live updating admin dashboard."""
    if not session.get("admin_logged_in"):
        return jsonify({"error": "Unauthorized"}), 401

    stats = get_voting_stats()
    return jsonify(stats)


@app.route("/admin/reset", methods=["POST"])
def admin_reset():
    """Reset all voting counts to zero (Admin only)."""
    if not session.get("admin_logged_in"):
        return jsonify({"error": "Unauthorized"}), 401

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE candidates SET votes = 0")
    cursor.execute("DELETE FROM votes_log")
    conn.commit()
    conn.close()
    return jsonify({"success": True, "message": "అన్ని ఓట్లు విజయవంతంగా రీసెట్ చేయబడ్డాయి (All votes have been reset to 0)"})


@app.route("/admin/logout")
def admin_logout():
    session.pop("admin_logged_in", None)
    return redirect(url_for("admin"))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print("\n" + "="*60)
    print("  వరకుంట గ్రామ పంచాయతీ ఎన్నికల పోలింగ్ సిస్టమ్ (Varakuntla Polling System)")
    print("="*60)
    print(f"  * Local Link:          http://127.0.0.1:{port}/")
    print(f"  * Same Wi-Fi Link:     http://192.168.40.1:{port}/")
    print(f"  * Admin Dashboard:     http://127.0.0.1:{port}/admin")
    print("  * Admin Password:      admin")
    print("="*60 + "\n")
    app.run(debug=False, host="0.0.0.0", port=port)
