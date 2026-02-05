#PRACTICE -ARPAN SHANDILYA -27-11-25

# 1. Create two sets: one with even numbers 0-10, one with multiples of 3 from 0-10
even={0,2,4,6,8,10}
three={3,6,9}
# 2. Find the union of the two sets
un=even.union(three)
print(f"This is union of {even} and {three} :{un}")  #this is union
con=(even|three)
print(f"This is union of {even} and {three} is: {con}")
# 3. Find the intersection of the two sets
print(even&three)
ins=even.intersection(three)
print(ins)

# 4. Find the elements that are in the first set but not in the second
s1={11,22,33,44,55,00}
s2={00,10,11,12,22}
print(s1.difference(s2))
#find elements that are in second set but not in first set
print(s2.difference(s1))
#find uncommon elements from both sets
s3={'Arpan','Noida','Billionaire','Ireland',2027,2025}
s4={'Arpan','Noida','Millionaire','Netherlands',2027,2025}
print(s3.symmetric_difference(s4))
print(s4.symmetric_difference(s3))
# 5. Check if a set of numbers is a subset of another set
s5={1,2,3,4,5,6,7,8,9,0}
s6={0,2,4,6,8}
print(s6.issubset(s5))
print(s5.issubset(s6))
#check if a set is superset of other
print(s6.issuperset(s5))
print(s6.issuperset(s6))
print(s5.issuperset(s6))
print(s5.issuperset(s5))

#max and min functions
s7={'Mumbai',"Ahmedabad",'Chennai','Puducherry','Goa','Puri','Jhansi'}
s8={'Mumbai',"Amdavad",'Trichy','Kanyakumari','Goa','Ooty','Jhansi'}
print(max(s5,s6))
print(min(s5,s6))
print(max(s1,s2))
print(min(s1,s2))
print(max(s1))
print(max(s7,s8))
print(min(s7,s8))
#print(max(s4)) Cannot be used with both string and integer
print(max(s7))
print(min(s7))
print(max(s1,s2,s5,s6))
print(min(s1,s2,s5,s6))

# 6. Remove duplicates from a list using a set

l1=[11,22,11,33,22,44,55,66,'Mumbai']
print(l1)
l2=list(set(l1))
print(l2)

#Dictionary
# 1. Create a dictionary with information about a person
var1={"fname":"Arpan","lname":"Shandilya","email":"xyz@gmail.com","city":"noida"}
print(var1)
print(var1.keys())
print(var1.values())
print(var1.items())

#2. Add a new key-value pair to the dictionary

var1["dob"]="06-11-1997"  # to add one key value
print(var1)
var1.update({"pincode":"284001","country":"India"}) # to add multiple values
print(var1)

# 3. Update an existing value
var1["lname"]="Sharma"
print(var1)
var1.update({"pincode":"10032","country":"Germany"})
print(var1)
# 4. Get a value using .get() with a default
var1["Phone"]="555555555"
print(var1)
var1.setdefault("Phone","000000000")
print(var1)
var1["Phone"]="123456789"
print(var1)
print(var1.get("Phone"))

# 5. Iterate through the keys and values
print("Person Information :")
for key,value in var1.items():
    print(key,":",value)

# 6. Check if akey exists in the dictionary
has_fname = "fname" in var1
has_phone = "Phone" in var1
has_roll="Roll" in var1
print(f"Has name: {has_fname}, Has phone: {has_phone}, Has Roll :{has_roll}") #returns true for false

'''Exercise 14: Dictionary Keys and
Comprehension'''
# 1. Create a dictionary using a tuple as a key
places={("Delhi",84001):"India",("New York",11005):"USA",("Tokyo",22001):"Japan"}
print(places)

# 2. Try to use a list as a key (it will fail)

#lst={["Delhi",28400]:"India",["Osaka",45001]:"Japan"}
#print(lst)

# 3. Create a dictionary of square numbers from 1 to 10 using dictionary comprehension
# 4. Create a dictionary of word lengths from a list of words using dictionary comprehension


#Practice
info={"name": "Veerappan",
    "age": 30,
    "email": "veerappan@example.com",
    "gym_training": True,
    "fitness_level": 8.5,
    "skills": ["Python", "Java", "SQL"]}
print(info)
print(info.popitem())
print(info)
v2=info.get("name") #gets the value of the key
print(v2)
info.update({"skills":["Python", "Java", "SQL"]})
v3=info.get("skills")
print(v3)
info.pop("age") #deletes key and value
print(info)
del info["gym_training"]
print(info)
info.clear()
print(info) #prints default value of empty dictionary

#Conditional Statements
varnum=int(input("Enter a number: "))
if varnum == 0:
     print(f"The Given Number {varnum} is Zero/Neutral number.")
elif varnum % 2 != 0:
     print(f"The Given Number {varnum} is an odd number.")
else:
     print(f"The Given Number {varnum} is even number.")


username = input("Enter your username: ")
if username == "TekPyramid":
    password = input("Enter your password: ")
    if password == "password":
        print("Hello, TekPyramid !")
    elif password == "Sameer":
        print("Hello, Sameer !")
    elif password == "Arpan":
        print("Hello, Arpan !")
    elif password == "Noida":
        print("Hello, Noida!")
    else:
        print("Invalid password")
elif username == "Practice":
    password = input("Enter your password: ")
    if password == "Practice":
        print("Hello, Python Practice !")
    else:
        print("Invalid password")
else:
    print("Invalid Username")

    ui= input("Enter some kind of data type: ")
    ev= eval(ui) # Check the type of the evaluated value


if type(ev) == int:
            print(f"The data type is: {type(ev)}")
            print(f"Value Integer: {ev}")
elif type(ev) == float:
            print(f"The data type is: {type(ev)}")
            print(f"Value Float: {ev}")
elif type(ev) == bool:
            print(f"The data type is: {type(ev)}")
            print(f"Value Boolean: {ev}")
elif type(ev) == str:
            print(f"The data type is: {type(ev)}")
            print(f"Value String: {ev}")
elif type(ev) == list:
            print(f"The data type is: {type(ev)}")
            print(f"Value List: {ev}")
elif type(ev) == dict:
            print(f"The data type is: {type(ev)}")
            print(f"Value Dictionary: {ev}")
else:
            print(f"The data type is: {type(ev)}")
            print(f"Value None: {ev}")
