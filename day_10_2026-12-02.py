# === Day 10 (2026-12-02) - OOP & Constructors ===

# --- oops2.py ---
class mentor:
    def teach(self):
        print(f"{self.name} is teaching {self.skills}")
m1= mentor()
m1.name ="ravi"
m1.age = 23
m1.skills = "jave"
print(m1.name,m1.age,m1.skills)
m1.teach()

m2 = mentor()
m2.name = "prabhas"
m2.age = 25
m2.skills = "python"
print(m2.name,m2.age,m2.skills)
m2.teach()

# --- constructor.py ---
class mentor():
    def __init__(self,name,age,skills):
        self.name = name
        self.age = age
        self.skills=skills
    def teach(self):
        print(f"{self.name} is teaching {self.skills}")
m1 = mentor("rsvi",23,"python")
print(m1.name,m1.age,m1.skills)
m1.teach()
