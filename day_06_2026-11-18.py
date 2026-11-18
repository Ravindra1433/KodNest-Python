# === Day 06 (2026-11-18) - Tuples & Sets ===

# --- tuple.py ---
#tuple ois ordered and immutable collection in python
name = (1,2,3,5,8)
print(name,type(name))

he=1,2,34,6
print(type(he))

stdent_info = ("ravi",True ,7.04,5)

print(stdent_info)
print(stdent_info[3])


name =("ravi",)
print(type(name))

##type constructor 
a = (1,4,5,6)
print(type(a))
b =list(a)
print(b,type(b))


a = (1,2,3)
(ravi,ramu,au) = a  # unpacking tuple
print(ravi)
print(ramu)
print(au)


hem = 1,3,5,6,7
a,*b=hem
print(a)
print(b)

# --- set.py ---
fruits = {"apple","banana","mango"}
print(fruits,type(fruits))

#set constructor 

stu_info = set(("ram",23,67.8))
print(stu_info,type(stu_info))

  #set methods
  #add()
fruits = {"apple","banana","mango"}
fruits2 ={"pineapple","jamu"}
fruits.update(fruits2)
print(fruits)

#remove 
fruits.remove("apple")
print(fruits)

#discard
fruits.discard("banana")
print(fruits)

#pop
fruits.pop()
print(fruits)

#clear 
fruits.clear()
print(fruits)

del fruits

fruits =["apple","banana","kiwi"]
for i in fruits:
    print(i)


#immutable frozenset   it is used to make immutable 
fruits = frozenset({"apple","banana","kiwi"})
print(fruits,type(fruits))
for i in fruits:
    print(i)
