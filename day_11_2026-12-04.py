# === Day 11 (2026-12-04) - Classes & Methods ===

# --- class.py ---
class student():
    name = "ravi"
    marks = 98
    insitute ="LPU"
    def study(self):
        print(f"{self.name} is study btechin{self.insitute}")
    def placement(self):
        print(f"{self.name} is placed in google")
    def trip(self):
        print(f"{self.name} is tarveleld diiferent places like manali")
s1=student()
print(s1.name,s1.marks,s1.insitute)
s1.study()
s1.placement()
s1.trip()
