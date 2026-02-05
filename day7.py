#PRACTICE ARPAN SHANDILYA 24-11-2025
import math

var_q='Calm "noooooo" down'
print(var_q.replace('o','',5))
var_r='Make "python" scream'
print(var_r.replace('python','PYTHON!!!'))
var="blah blah blah"
vara=var.replace("blah","LOL")
varb=vara.replace("blah","LOL")
print(varb)
print(var.replace("blah","LOL",2))
print(var_q[0:4].upper())
print(f"{var_r[5:12].upper()}!!!")
print(var_q.replace('o','',5).replace('Calm','').replace('down',''))
new="Do you want to create a new file"
new_c=new.upper()
print(new_c)
new_l=new_c.lower()
print(new_l)
print(new_l.removesuffix("file"))
print(new_l.removeprefix("Do"))
print(new_l.replace("Do","Hello"))
new1="POLLUTION LEVELS are high in NOIDA"
print(new1)
print(new1.swapcase())
new2="DELHI is a really crowded city delhi"
print(new2.strip('DELHI'))
print(new2.rstrip('delhi'))
print(new2.lstrip('DELHI'))
print(new1.rjust(50,"9"))
print(new1.ljust(50,"="))
print(new1.center(50,"0"))
print(new_l.title()) #First letter of all words turns uppercase
print(new_l.capitalize()) #First letter of first word turns uppercase


new3=['Greater' ,'Kailash' ,'colony', 'is','situated' ,'in', 'Delhi']
new3j=' '.join(new3)
print(new3j)
new3c=new3j.upper()
print(new3c)
print(new3c.count('in'))
print(new3c.count('s')) #returns zero if not found
print(new3c.find('Kailash')) #returns -1 if word not found
print(new3j.count('Kailash'))
print(new3j.count('G'))
print(new3j.find('Greater'))
new4=new3c.replace('Delhi','Mumbai')
print(new4)
print(new3c)
print(new4.find('Mumbai'))
print(new4.split())
print(new4[::-1]) #reversed string using slicing
print(reversed(new4)) #prints memory location of reversed string
new4r=reversed(new4) #returns memory location to new4r
print(new4r) #prints memory location of reversed string
new4c=" ".join(reversed(new4))
print(new4c)
new4c="".join(reversed(new4))
new5="".join(reversed(new4c))
print(new4c)
print(new5)
print(new5.startswith('Greater'))
print(new5.startswith('greater')) #case sensitive
print(new5.startswith('',8,19))
print(new5.startswith('Greater'))
print(new5.endswith('Mumbai'))
print(new5.endswith('Kailash',0,15)) #search from beginning to index point 13
print(new5.endswith('Kailash',0,14)) #if even 1 character does not match result is FALSE
new6=new5 #this gives reference to string
new7=str(new5) #this  duplicates string

print(new6)
print(new5)
new5=new5.lower()
print(new5)
print(new6)
print(new7)
if(new7==new5):
    print("new7=new5")
if(new6==new5):
    print("new6=new5")
if(new7==new6):
    print("new7=new6")

a=6
b=10
c=8
semi_t=(a+b+c)/2  # Semi-perimeter formula
area=math.sqrt(semi_t*(semi_t-a) * (semi_t-b) * (semi_t-c))
print(f"The area of triangle with sides{a},{b},{c} is :{area}")
print(f"Sum of {a} and {b} is {a+b}")
print(f"Product of {a} and {b} is {a*b}")
print(f"Division of {a} and {b} is {a/b}")
print(f"Modulo of {a} and {b} is {a%b}")
print(f"Area of rectange with side {a} and {b} is {a*b}")
print(f'"Perimeter" of rectangle of \n side {a} and {b} is {2*(a+b)}')

