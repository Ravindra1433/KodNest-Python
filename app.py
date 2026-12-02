# Entrypoint alias for projrct.py
from projrct import app

if __name__ == "__main__":
    import os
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
