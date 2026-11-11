# === Day 03 (2026-11-11) - Strings & Leap Year ===

# --- strings.py ---
str = '''ravi is taller  
       tham ram '''
print(str)

str = 'ramu is good "boy" '
print(str)
str = 'my name is "ravi" and i studied in "kodnest"'
print(str)  

str = "my name is \"ravi\" and i recently compledrd my degree"
print(str)

#concatination
a = " ravi"
b = " kumar"
c = a + b 
print(c)
name = "ravi"
age = 24
#print(f" my name is {name}")
#print("my age is "+str(age) )

s1=" "
res=bool(s1)
print(res)

a = [1,2,3]
b = a
c = [1,2,3]
print(a is b)
print(a is c)
print(a==c)


s1 = "python"
s2 =  "python"
print(s1,id(s1))
print(s2,id(s2))
print(s1 is s2)
print(s1==s2)



s1 = " hello"
print(s1,id(s1))
s1= s1 + "world"
print(s1,id(s1))



s = "ravindra kumar"
print(s.upper())
print(s.lower())
print(s.title())
print(s.capitalize())
print(s.swapcase())
print(s.find("kumar"))
print(s.count("a"))
print(s.startswith("ravi"))
print(s.endswith("kumar"))
print(s.replace("kumar","arjun"))

words = s.split()
print(words)
print("-".join(words))

print(s.strip())

# --- year.py ---
def checkyear(year):
    if year % 400 == 0:
        return "Leap Year"
    elif year % 100 == 0:
        return "Not Leap Year"
    elif year % 4 == 0:
        return "Leap Year"
    else:
        return "Not Leap Year"

year = int(input())
print(checkyear(year))
