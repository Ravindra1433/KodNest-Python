# === Day 05 (2026-11-17) - Lists ===

# --- list.py ---
#list aare mutuable and ordered and can allow duplicate values
from os import O_APPEND
nums = [1,2,3,4]
print(nums)
print(nums[2],type(nums))

#counstructed list
num = list((1,2,3,4,5))
print(num[2])
type(num)

#methods in list
names=["ravi","vish","vamsi"]   # upadte the values
names[2] = "balu"
print(names)

names.append("somu")   # we can add one value at last f the list we use append
print(names)

names.insert(1,"geetha")  # we can add value at a particualr index 
print(names)

names.pop()
print(names)  # we can remove at last value

names.remove("vish")
print(names)

#del names          # to use to delete whole list 
print(names)

names.clear()   #to clear all elements
print(names)

names=["ravi","vish","vamsi"]
name=["ravi","vish","vamsi","yh"]   
res = names + name                     #alternative method for  add two list 
print(res)

n = [ 3,7,1 ,5, 9 ,2]
print(n)
n.sort()                       # for sorting 
print(n)
n.reverse()   # for reversing  
print(n)


names =["ravi","vashu","janu","mahesh"]
name = ["ashwin","arjun","ramu","hnj"]
list1=names.extend(name)
print(list1)

print(names.count("ravi"))
print(names.index("vashu"))
print(names.copy())
print(names.extend(name))


arr =[1,3,5]
newarr = arr.copy()
print(newarr)
print(arr)

colors = ["red","white","black","green","yellow"]
colors[1:2]=["violet","pink"]
print(colors)



a = [10,20,30,40,50 ,60]
print(a[5: -6:-2])
