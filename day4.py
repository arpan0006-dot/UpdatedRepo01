state="adventure awaits only when you are ready!"
var1=state.split()
print(var1)
print(state.split("w"))
print(state.split("s"))
var2="hello python"
var3="YOU ARE EASY TO LEARN"

#Concatenation
print(var2+var3)
print(var2+" "+var3)

#Repetition
print(var2 *2)

#Escape Character
print("oslo is \n the capital city of \"norway\"")
print("oslo is the \tcapital city of norway\'s")
print("Hello\b World\r")

#Formatted strings

var_a=12
var_b=24
print("sum of ",var_a,"and",var_b,"is",var_a+var_b)
print(f"Sum of {var_a} and {var_b} is {var_a+var_b}")
var_s="Hello my age is {}"
print(var_s.format(var_a))

#String Methods

print(var2)
print(var2.upper())
print(var3)
print(var3.lower())
var_2=(var2.title)
print(var_2)
var4="**** Hi This is strip Function ****"
print(var4.strip("*"))
print(var_s.strip("H"))  #strip method

var_j=['I','am','from','QSPIDERS','Noida','branch'] #list
var_jn=''.join(var_j)
print(var_jn)
var_jb=' '.join(var_j) #join method
print(var_jb)
var_n="from"
print(var_jb.find(var_n))  #find method

print(var4.count('i')) #count method

print(var2.upper()) #upper method
print(var3.lower()) #lower Method

n1=var2.replace("hello","hi")  #Replace method
print(n1)

age=200
name=(f"Mr. Alexander Graham Bell ,His age is {age}") #String Formatiing
print(name)
print(name[0:3]) #Print initials

