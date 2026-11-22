# === Day 08 (2026-11-22) - Set Methods & Dictionaries ===

# --- setmethods.py ---
#union  
fruits ={"apple","mango","guvva"}
fruits2 ={"cherry","banana","kiwi"}
print(fruits.union(fruits2))

#intersection
fruits ={"apple","jamu","kiwi"}
fruits2={"cherry","jamu","apple"}
print(fruits.intersection(fruits2))  # commom elements

#difference a-b
a = {1,3,4,6,2}
b = {2,4,1,6,9,}    #it will be  print remove the common elemnts and print remianig elmetings in a
print(a.difference(b))

#symetric difference
a= {2,4,5,6,7,8}
b= {4,6,7,8,10,11,12}
print(a.symmetric_difference(b))

#update
a = {"maruthi","honda","suzuki"}
b = {"bmw","audi","benz"}
a.update(b)
print(a)

#discard
a={1,2,3,45,66,6,7}
a.discard(3)
print(a)

#remove 
b = {1,2,4,5,6,43,9}
b.remove(4)
print(b)


#difference update 
a = {1,2,4,5,6,7}
b = {1 ,23,4,6,7,8}
a.difference_update(b)
print(a)

#intersection_update
a={1,2,3,45,5,5,66,5}
b={23,4,4,56,67,6}
a.intersection_update(b)
print(a)

# --- dictinory.py ---
#dictinonaries - {key:value }
#key is immutable and value can be changing
#values can be anyhing - allow duplicates

dict1={"name":"ravi","age":23,"place":"kadapa"}
print(dict1,type(dict1),dict1.keys(),dict1.values(),dict1.items())

dict1["name"]="ramu"
print(dict1)

#constructor
stud_inf0 = dict(name="ravi",age =30,place="kadapa")
stud_info["salary"] = 50000;
