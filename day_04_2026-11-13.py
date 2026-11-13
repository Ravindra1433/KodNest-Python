# === Day 04 (2026-11-13) - Variables, Slicing & Patterns ===

# --- variable.py ---
name ="ravi"
age=23
print(id(name))
print(id(age))
print(type(name))
print(type(age))
print("my name is",name, "and my age is",age)
print("my name is ")

a , b , c = 10,20,30
print(a+b+c)
a,b,c="ravi","sourabh","nithin"
print(a+b+c)
x ,y ,z =10,20,23
print(a + str(x))



a=10
print(type(a),a)
def check_year(year):
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        return "leap year"
    else:
        return "not leap year"

year = int(input())
print(check_year(year))

# --- slicing.py ---
a = "ravindra"
print(a[2:4])
print(a[::2])
print(a[0:7:3])
print(a[-1:-4:-1])

# --- hallogram.py ---
rows =int(input())
for i in range(rows):
    for j in range(2*i-1):
        if j<=i:
            print('*')
        else:
            print=(' ')
    print()
