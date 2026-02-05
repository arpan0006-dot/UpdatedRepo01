#PRACTICE -29-11-2025 ARPAN SHANDILYA

# 1. Create a tuple with multiple data types
'''mixed=(1, "Python", 3.14, True, [5, 6])
print(f"Mixed tuple: {mixed}")

# 2. Access elements in a tuple
print(f"Second element is : {mixed[1]}")

# 3. Slice a tuple

print(f" Sliced tuple: {mixed[1:3]}")

# 4. Check if an element exists in a tuple
if "Python" in mixed:
     print(f"'Python' Exists" )

# 5. Find the length of a tuple
print(f" Length of tuple: {len(mixed)}")




# 6. Count occurrences of a value in a tuple
num= (1, 2, 3, 2, 4, 2, 5,6,2,22,2,11)
cr= 0
for ele in num:
     if ele==2:
        cr+=1
print(f"Count of 2s is: {cr}")


# 7. Find the index of a value in a tuple
# Finds the first occurrence of the value 4
val1= 4
fou= -1
for i in range(len(num)): #(using for loop)
    if num[i] ==val1:
        fou= i
        break
print(f"Index of {val1} using loop is :{fou}")
fou1=num.index(val1)
print(f"Index using index method :{fou1}")


# 8. Convert a list to a tuple
lst1= ['a', 'b', 'c']
tpp1= tuple(lst1)
print(f"8. List to Tuple: {tpp1}")

# 9. Convert a tuple to a list
tpp2=(9,2,3,66,9,88,"Arpan")
lst2=list(tpp2)
print(f"List to Tuple: {lst2}")


# 10. Unpack a tuple into variables
# 11. Concatenate two tuples (using for loop)
tup_a=(1,2,"ARPAN")
tup_b=(3,4,"NOIDA",2025)
tup_3=()
tup_4=tup_a+tup_b
for i in tup_a:
    tup_3+= (i,)
for i in tup_b:
    tup_3+=(i,)
print(f"Concatenated using loops: {tup_3}")
print(f"Contatenated using + :{tup_4}")

# 12. Repeat a tuple (using while)
rep1=()
rc1= 0
while rc1< 3:
    for a in tup_a:
        rep1+=(a,)
    rc1+=1
print(f"Repeated using loops : {rep1}")

# 13. Nest tuples
nested = ((1, 2), (3, 4), (5, 6))
print(f"13. Nested tuple: {nested}")

# 14. Use tuple in a loop
print("Looping through tuple:")
for item in tup_a:   #can use a word instead of i
    print(f"Item: {item}")

# 15. Create a single element tuple
stup= (50,)
print(f"Single element tuple type: {type(stup)}")

# 16. Find maximum and minimum in a tuple
vals=(10, 5, 100, 2)  #(using for loop)
max1=vals[0]
min1=vals[0]
for v in vals:
    if v> max1:
        max1=v
    if v< min1:
        min1=v
print(f"Max: {max1}, Min: {min1}")
print(f"Using Max method {max(vals)} is maximum")
print(f"Using Min method {min(vals)} is minimum")

# 17. Use tuple as dictionary key
loc1= {(40.71, -74.00): "New York",(34.05, -118.24): "Los Angeles"}
print(f"Dictionary value from tuple key: {loc1[(40.71, -74.00)]}")

# 18. Swap two variables using tuple unpacking


# 19. Tuple comprehension using generator expression

# 20. Check if all elements in tuple are the same
tup4=(7,7,7,7)
chk=True
for b in tup4: #(using for loop)
    if b!=tup4[0]: #compares to the element at index 0
        chk= False
        break #break statement
print(f"All elements same?: {chk}")

i=0
l=len(tup4)
while i in range(l):
    if tup4[i]==tup4[0]:
     i+=1
if i==len(tup4):
    print("All elements same")
# 21. Merge tuple of tuples into one

tot=((1, 2), (3, 4), (5, 6))
tot1=()
for s in tot:
    for i in s:
        tot1=tot1+(i,) #we use , to make it as a tuple
print(f"Merged tuple is : {tot}")
# 22. Replace element in tuple (via conversion)
# 23. Filter elements from a tuple
tup5=(1,2,3,4,5,6,7,8,9,10)
print(tup5)
tup6=()
for x in tup5:
    if x%2==0:
        tup6+=(x,)

print(f"Filtered Tuple of even numbers is {tup6}")

# 24. Sort a tuple (via conversion)
# 25. Remove duplicates from tuple
tup7=(11,11,22,22,44,44,55,666,666,88,97)
print(tup7)
tup8=set(tup7)
print(f"Removed duplicates from tuple {tuple(tup8)}")
# 26. Reverse a tuple
tup9=reversed(tup7)
print(f"Reversed tuple is :{tuple(tup9)}")

# 27. Count distinct elements in a tuple
print("Distinct elements in a tuple")
tup10=set(tup7)
print(f"Length of tuple is {len(tup10)}")

# 28. Create tuple of squares

# 29. Group elements into pairs using zip and tuple

# 30. Check immutability of tuple

tup11=("Hello",21,22,23,"Tuple")
# tup11[0]="Hi" Gives error
# tup11.append(24) Gives error
# tup11.insert(1,"Hi") Gives error
# tup11.remove(0) Gives Error
print(tup11)


#DICTIONARY

#1. Create a dictionary and print all key-value pairs
d1={"Name":"Arpan","City":"Noida","Institute":"Qspiders","Job":"Tekpyramid"}
print(d1.items)
print(d1)itute":"Qspiders","Job":"Tekpyramid"}

#2. Add a new key-value pair

d1.update({"Country":"India","State":"Uttar Pradesh"})
print(d1)
#3. Update the value of an existing key
d1["City"]="Delhi"
print(d1)

#4. Remove a key-value pair
d1.pop("City")
#5. Access a value by key
print(d1.get("Name"))
#6. Check if a key exists in dictionary
d2={"Name":"Arpan","City":"Noida","Institute":"Qspiders","Job":"Tekpyramid","Age":"27","Salary":"700000"}
ky2=d2.keys()
print(ky2)
ky1=input("Enter a key from above list:")
for x in d2:
    if x!=ky1:
        a=0
    else:
        a=1
    if a==1:
        print("Key exists in dictionary")

'''
from os import mkdir, makedirs

#7. Get all keys from a dictionary
d3={"apple": "red","banana": "yellow","orange": "orange","grapes": "purple","mango": "yellow","watermelon": "green"}
d4={"cricket":11,
    "football":11,
    "basketball":5,
    "tennis":2,
    "hockey":11,
    "volleyball":6}
print(d3.keys())
#8. Get all values from a dictionary
print(d3.values())
#9. Loop through a dictionary
print("+++Looping in dictionary+++")
for key in d3:
    print(key, d3[key])

#Using .items() to get key-value pairs
for key, value in d3.items():
    print(f"{key} >>> {value}")

 # Using .keys()
for key in d3.keys():
    print(key)

# Using .values()
for value in d3.values():
    print(value)

#10. Merge two dictionaries
d5=d3.copy()
d5.update(d4)
print(d5)

# Method 2: Using ** operator
#print("Merged using **")
#d6= {**d3,**d4}
#print(d6)

# Method 3: Using | operator
#print("Merged using pipe| ")
#d7=d3|d4
#print(d7)


#11. Sort a dictionary by keys

#12. Sort a dictionary by values

#13. Get dictionary length
print(f"Length of dictionary d5 is {len(d5)}")
#14. Create a dictionary from two lists
lsta=[1,2,3,4,5,6,7,8]
lstb=["one","two","three","four","five","six","seven","eight"]
print(lsta)
print(lstb)
lstc=dict(zip(lsta,lstb)) #using zip merge index 0 and so on of both lists
print(lstc)
lstd=dict(zip(lstb,lsta))
print(lstd)
#15. Find max and min key/value
mak=max(lstc.keys())
print(f"Max Key :{mak}")
mik=min(lstc.keys())
print(f"Min Key :{mik}")
mav=max(lstc.values())
print(f"Max Value :{mav}")
miv=min(lstc.values())
print(f"Min Value :{miv}")
#16. Count frequency of characters in a string using dictionary

#17. Use get() method with default value
da={"h":"H","m":"M","n":"N","a":"","c":"C"}
da.setdefault("a","Not found")
val1=da.get('a','Not found')
print(da.get("a"))
print(val1)
val2=da.get('c','Not found')
print(val2)

#18. Dictionary comprehension to filter keys
#19. Nest dictionaries
#20. Flatten a nested dictionary
#21. Convert dictionary to list of tuples
print("Dictionary to list of tuples")
dl=list(da.items())

print(dl)
#22. Convert list of tuples to dictionary
print("Tuple to Dictionary")
dd=dict(dl)
print(dd)
#23. Clear a dictionary
print("Clear Dictionary")
dd.clear()
print(dd)
#24. Copy a dictionary
print("Copied Dictionary")
dc=da.copy()
print(dc)
#25. Remove duplicates from dictionary values

#26. Check if all keys are unique
if len(da)==len(da.keys()):
    print("Keys are Unique")
else:
    print("Keys are Not Unique")

#27. Create a dictionary with default values
print("List with default value")
dm=dict.fromkeys(["A","B","C","D","E","F","G"],"No Value")
print(dm)
#28. Reverse keys and values in dictionary
print(da)
q1=da.keys()
q2=da.values()
revd=dict(zip(q2,q1)) #Extract values and keys sperately and join using zip
print(f"Reversed dictionary :{revd}")
#29. Create an empty dictionary
print("Empty Dictionary")
empd={}
print(empd)
#30. Safe retrieval using setdefault()
da.setdefault("z","Not found") #Adds new key if key not found ,with default value
print(da.setdefault("z","Not found")) #Returns default value
print(da)
print(da.setdefault("h","Not found")) #Returns current value


