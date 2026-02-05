#1.	Reverse the given string without using loops.

var1="today is saturday"
var2=''.join(reversed(var1))
print(var2)

#2.	Convert the first character of a string to uppercase.
varm="hello this is not an excuse"
print(varm.title())

#3.	Convert the entire string to lowercase.
var3="TOMORROW IS SUNDAY"
print(var3.lower())

#4.	Replace all spaces in the string with hyphens.
var4=var3.replace(" ","-")
print(var4)

#5.	Remove all spaces from the string.
var5=var3.replace(" ","")
print(var5)

#6.	Count how many times a given character appears in the string.

print(var3.count('M'))
print(var3.count('O'))

#7.	Extract the first 3 characters of a string.
var_s="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
print(var_s[0:3])

#8.	Extract the last 3 characters of a string.
print(var_s[-3::])

#9.	Remove the first character of the string.

print(var_s.strip('A'))

#10.	Remove the last character of the string.

print(var_s.strip('Z'))

#11.	Swap the case of all characters in the string.

var6="HELLO this IS arpan SHANDILYA"
var6s=var6.swapcase()
print(var6s)
varms=var3.swapcase()
print(varms)

#12.	Check whether the string contains only digits.

var7="abcd12345xyz"
var8="1234567890"
var8a="Hi i am 28 years old"
var7a="246000013522"
print(f"{var7} check for only digits {var7.isdigit()}")
print(f"{var8} check for only digits {var8.isdigit()}")
print(f"{var8a} check for only digits {var8a.isdigit()}")
print(f"{var7a} check for only digits {var7a.isdigit()}")

#13.	Replace only the first occurrence of a substring.

var9="hello i am a software engineer,i like working with the software"
var_f="i"
var_n="me"
var_na=var9.replace(var_f,var_n,1)
print(var_na)

#14.	Replace all vowels in the string with *.

var_v=var9.replace("a","*").replace("e","*").replace("i","*").replace("o","*").replace("u","*")
print(var_v)

#15.	Join a list of words into a single string.

var_l=["I","LIVE","IN","MEGACITY","MUMBAI""1100112"]
var_l2=' '.join(var_l)
print(var_l2)

#16.	Split a sentence into words.

var_l3=var9.split()
print(var_l3)

#17.	Remove a specific prefix from a string.

var_9a=var9.replace("hello "," ")
print(var_9a)
var9a=var9.removeprefix("hello") #Only removes if word is the first word
print(var9a)

#18.	Remove a specific suffix from a string.

var9b=var9.removesuffix("software") #Only removes if word is the last word.
print(var9b)

#19.	Duplicate the entire string two times.
var_9c="Hello to this amazing Class "
var_dup=str(var_9c)  #str is used to duplicate the string
print(var_dup)
var_dup1=str(var_dup)
print(var_dup1)

#20.	Count the number of vowels in a string without using loops.

var10="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
def cou(s):
    return sum(map(lambda var10: var10.lower() in 'aeiou', s))
print(cou(var10))
'''var_len=0
var_len=var_len+1
vow=0
while var_len<52:
      var_char=(var10[var_len])
if var_char==("a","e","i","o","u","A","E","I","O","U"):
    vow=vow+1


print(f"Variable length is {var_len}\n")'''

#21.	Extract characters from index 2 to 6.
print(var10[2:7])

#22.	Remove both the first and last character.

l=(len(var10))
print(var10[1:(l-1)])
print(var3[1:(l-1)])

#23.	Convert a string into a list of its characters.

var_sen="Do you know ?"
var_list=list(var_sen)
print(var_list)

#24.	Find the index of a given substring.
var_f="you"
print(var_sen.find(var_f))

#25.	Check if a string starts with a particular substring.
var11="know"
print(var_sen.find(var11)) #If index number is 0 it starts with particular substring.
var12="Do"
print(var_sen.find(var12)) #This

print(var11.startswith("know"))  #using startswith() method
var11d="How do you use a startswith method"
print(var11d.startswith("how",3,27))  #by giving start and end point

#26.	Check if a string ends with a particular substring.

var15="How do you cook a pizza"
print(var15.endswith("pizza"))
var16="how are you doing Today"
print(var16.endswith("today"))
var17="Are you serious about THIS?"
print(var17.endswith("about",0,21))


#27.	Center the string in a given width.
var13="INDONESIA"
print(var13.center(22," "))

print(var13.center(50,"@"))

#28.	Right-justify the string with spaces.


var_13=var13.rjust(50," ")
print(var_13)
var_13a=var13.rjust(30,"$")
print(var_13a)

#29.	Left-justify the string with spaces.

var14="Zurich"
var_14=var14.ljust(50," ")
print(var_14)
var_14a=var14.ljust(20,"&")
print(var_14a)

#30.	Replace all occurrences of a given character with another character.
var12="Superman Batman Antman Hulk Wonderwoman Ironman"
var_12=var12.replace("man","woman")
var_12a=var12.replace("woman","man")
print(var_12)
print(var_12a)

#Slicing
var20="Beggars cant be choosers"
var21=("12345")
print(var20[8::]) #To print from one index point to end of string
print(var20[1:8]) #to print from one index point to another index point
print(var20[::15])  #to print from the start of the string to another index point
print(var21[-3:-1])
print(var21[-1:-3]) #is not printing
print(var21[-3::])
#Indexing
print(var20[9])   #used to get character from the index number mentioned in []
print(var20[10])
print(var20[11])
print(var20[-1]) #negative indexing
print(var20[-2])

#Swapcase
print(var20.swapcase())



