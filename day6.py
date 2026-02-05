#PRACTICE ARPAN SHANDILYA 23-11-2025
new="This is a new file for python practice"
new_c=new.upper()
print(new_c)
new_l=new_c.lower()
print(new_l)
print(new_l.removesuffix("practice"))
print(new_l.removeprefix("this"))
print(new_l.replace("this","that"))
new1="LETS TRY swapcase"
print(new1)
print(new1.swapcase())
print(new1.rjust(50,"-"))
print(new1.ljust(50,"-"))
print(new1.center(50,"*"))
print(new_l.title()) #First letter of all words turns uppercase
print(new_l.capitalize()) #First letter of first word turns uppercase
new2="HELLO how are you HELLO"
print(new2.strip('HELLO'))
print(new2.rstrip('HELLO'))
print(new2.lstrip('HELLO'))

new3=['Mount' ,'everest' ,'is', 'the','highest' ,'peak', 'in' ,'the', 'world']
new3j=' '.join(new3)
print(new3j)
new3c=new3j.upper()
print(new3c)
print(new3c.count('everest'))
print(new3c.count('s')) #returns zero if not found
print(new3c.find('everest')) #returns -1 if word not found
print(new3j.count('everest'))
print(new3j.count('s'))
print(new3j.find('everest'))
new4=new3c.replace('EVEREST','everest')
print(new4)
print(new3c)
print(new4.find('everest'))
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
print(new5.startswith('MOUNT'))
print(new5.startswith('everest',6,19))
print(new5.startswith('everest'))
print(new5.endswith('WORLD'))
print(new5.endswith('everest',0,13)) #search from beginning to index point 13
print(new5.endswith('everest',0,12)) #if even 1 character does not match result is FALSE
new6=new5 #this gives reference to string
new7=str(new5) #this  duplicates string

print(new6)
print(new5)
new5=new5.lower()
print(new5)
print(new6)
print(new7)
if(new7==new5):
    print("yes")
if(new6==new5):
    print("Ohno")
if(new7==new6):
    print("oh yes")

a=24
b=6
print(f"Sum of {a} and {b} is {a+b}")
print(f"Product of {a} and {b} is {a*b}")
print(f"Division of {a} and {b} is {a/b}")
print(f"Modulo of {a} and {b} is {a%b}")
print(f"Area of rectange with side {a} and {b} is {a*b}")
print(f'"Perimeter" of rectangle of \n side {a} and {b} is {2*(a+b)}')