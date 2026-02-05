#Practice File ARPAN SHANDILYA 03-12-2025
'''
def detail(**info):
    print(f"The info are {info}")

detail(name="arpan",age=28,place="Jhansi")


#Python For Loop Programming Questions
#-------------------------------------
#1. Print numbers from 1 to 10 using a for loop.
for i in range(1,11):
    print(i)
#2. Print even numbers from 1 to 100.
for i in range(0,101,2):
    print(i)

#3. Print odd numbers from 1 to 100.
for index in range(1,101,2):
    print(index)

#4. Calculate the sum of numbers from 1 to N.
def sumnum(n):
    sum=0
    for i in range(1,n+1):
        sum=sum+i
    return sum
print(sumnum(10))

#5. Print multiplication table of any number
def table(t):
    for i in range(1,11):
        print(f"{t} x {i} = {t*i}")

table(2)
table(3)
table(51)

#6. Print the first 10 square numbers.

for i in range(1,11):
    print(i**2)
#7. Print the first 10 cube numbers.
for i in range(1,11):
    print(i**3)
#8. Count vowels in a string.

def countvowels(s):
    vowels=['a','e','i','o','u','A','E','I','O','U']
    count=0
    for i in s:
        if i in vowels:
            count=count+1
    return count

print(countvowels('aeiouABCDEFG'))

#9. Reverse a string using a for loop.
def reversestring(d):
    s=""
    for i in d:
        s=i+s
    return s

print(reversestring('HI MY name is arpan'))

#10. Print each character in a string.
def printchar(z):
    l=len(z)
    for k in z:
            print(k)

printchar(" NOIDA")

#11. Print all elements of a list.
def printlist(*g):
    for e in g:
         print(f"Elements in list :{e}")

printlist("Hello",2,44,568,"J")
#12. Count the number of digits in a number.
def digitc(num):
     count=0
     for digit in str(num):
          count+=1
          print(f"Number of digits: {count}")

digitc(123456789)

#13. Print all items in a dictionary.

def printdic(dic):
    for m in dic:
        print(f"{m} : {dic[m]}")

printdic({"Hi":"Hello","Pincode":201301})

#14. Print all elements in a tuple.

def printtup(t):
    for m in t:
        print(f"Element in tuple :{m}")

printtup((1,2,3,4,5,6,9,991))

#15. Find the sum of all elements in a list

def listsum(a):
    sum=0
    for i in a:
        sum=sum+i
    return sum

print(listsum([1,2,3,4,5,6,9,800]))

#16. Count how many times an element appears in a list.
def elecount(a,b):
     count=0
     for item in a:
           if item ==b:
              count+=1
     print(f"'{b}' appears {count} times in list {a}")

elecount([1,2,3,3,3,4,5,6,4,1,2],1)

#17. Print numbers divisible by 3 and 5 between 1 and 100.
def div(a,c):
    for i in range(1,101):
        if i%a==0 and i%c==0:
            print(f"{i} is divisible by {a} anxd {c}")

div(5,3)
div(7,11)


#18. Find the factorial of a number.

def factorial(a):
    f=1
    for i in range(1,a+1):
        f=f*i
    return f

print(factorial(5))


##19. Print only even-index characters in a string.
def evenindex(h):
    for i in range(0,len(h)):
            if i%2==0:
             print(h[i])

evenindex("BANGALORE")

##20. Print the ASCII values of each character in a string.
def ascii(u):
    for c in u:
        print(f"ASCII of {c} : {ord(c)}") # ord is used to print ascii value of the character

ascii('ABCDEFGH')

#21. Print Fibonacci series up to N terms.
#22. Print numbers from N to 1 using for loop
def revnum(a):
    for n in range(1,a+1):
        print(a+1-n)

revnum(25)
revnum(10)

#23. Find the max element in a list using a for loop.

def maxele(j):
    max=0
    for i in j:
        if i>max:
            max=i
    return max
print(maxele([1,3,5,99,81,77]))
print(maxele([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]))


#24. Find the min element in a list using a for loop.
def minele(j):
    min=0
    for i in j:
        if i<min:
            min=i
    return min

print(minele([-1,-66,1,3,5,99,81,77]))
print(minele([1,2,3,4,5,6,7,8,9,-10,11,12,13,14,15]))

#25. Create a new list with squares of elements from an existing list.
#26. Check if a number is a prime using for loop.

def primecheck(n):
    prime=True
    for i in range(2,n):
        if n% i==0:
            prime=False
            break
    if prime and n> 1:
        print(f"{n} is prime")
    else:
        print(f"{n} is not prime")

for i in range(2,50):
    primecheck(i)

#27. Count uppercase letters in a string.
def uppercase(n):
    c=0
    for i in n:
        if i.isupper():
            c+=1

    return c

print(uppercase("HELLO Python"))

#28. Count lowercase letters in a string.
def lowercase(n):
    c=0
    for i in n:
        if i.islower():
            c+=1

    return c
print(lowercase("HELLO Python"))

##29. Print all characters in a string except vowels.
def skipvowels(a):
    for i in a:
        if i.lower() in "aeiou":
            continue
        else:
            print(i)

skipvowels("HELLO Python")

#30. Reverse a list using a for loop.
def reverselist(a):
    rev=[]
    for i in range(len(a),-1,-1):
        rev.append(a[i])

    return rev
print(reverselist([1,2,3,4,5,6,7,8,9,10]))
'''

##31. Create a new list of even numbers from an existing list.
def newlist():
    lst=[1,2,3,4,5,6,7,8,9,10]
    newlst=[]
    for i in lst:
        if i%2==0:
            newlst.append(i)
    print(newlst)
newlist()