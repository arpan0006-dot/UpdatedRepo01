#Practice File -ARPAN SHANDILYA -07-12-2025
# def as1(func):
#   def as2(*args,**kwargs):
#
#      func(*args,**kwargs)
#      print("Thank you for using ascii inside decorator")
#   return as2
#
# @as1
# def ascii(a):
#      for c in a:
#           print(f" Ascii Value of {c} is {ord(c)}")
#
# ascii("My name")
# def ascii_value(func):
#     def wrapper(*args,**kwargs):
#         print("This is the ascii value given input")
#         var=func(*args,**kwargs)
#         for char in var:
#             print(f" ASCII Value of {char} is : {ord(char)}")
#         print("Thank You for using ASCII Function")
#     return wrapper
#
# @ascii_value
# def data(detail):
#     return detail
#
# print(data(input("Enter a string: ")))
#10. Print each character in a string.
def decochar(func):
    def wrap(*args,**kwargs):
        print("This is decorator function")
        var=func(*args,**kwargs)
        l = len(z)
        for k in z:
            print(k)
        print("This is after Decorator Function")
    return wrap


@decochar
def printchar(z):
    return z


printchar("Noida")

#11. Print all elements of a list.
def printl(func):
    def wrap(*args,**kwargs):
        g=func(*args,**kwargs)
        for e in g:
            print(f"Elements in list :{e}")
    return wrap
@printl
def printlist(*g):
    return g

printlist("Hello",2,44,568,"J")

#12. Count the number of digits in a number.
def digitdeco(func):
    def deco(*args,**kwargs):
        num=digitc(*args,**kwargs)
        count = 0
        for digit in num:
            count += 1
            print(f"Number of digits: {count}")
@digitdeco
def digitc(num):
    return str(num)

digitc(123456789)

#13. Print all items in a dictionary.

def decodict(func):
    def deco(*args,**kwargs):
        print("This is decorator function dictionary")
        dic=func(*args,**kwargs)
        for m in dic:
            print(f"{m} : {dic[m]}")
        print("Thank You for Using decorator function dictionary")
        return deco

@decodict
def printdic(dic):
    return dic

printdic({"Hi":"Hello","Pincode":201301})

#14. Print all elements in a tuple.
def tupprint(func):
    def wrap(*args,**kwargs):
        t=func(*args,**kwargs)
        for m in t:
            print(f"Element in tuple :{m}")
    return wrap

@tupprint
def printtup(t):
    return t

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
def evendeco(func):
    def wrap(*args,**kwargs):
        h=func(*args,**kwargs)
        for i in range(0, len(h)):
            if i % 2 == 0:
                print(h[i])
    return wrap

@evendeco
def evenindex(h):
    return h


evenindex("BANGALORE")

#DECORATORS

def newd(func):
    def newe(*args,**kwargs):
        print("This is skip vowels with decorator")
        a=func(*args,**kwargs)
        for i in a:
            if i.lower() in "aeiou":
                continue
            else:
                print(i)
        print("THIS IS SKIP VOWELS WITH DECORATOR")
    return newe

@newd
def skipvowels(a):
    return a

skipvowels("HELLO Python")

def enhance(func):
    def enh(*args,**kwargs):
        print("This is enhance function")
        m =0
        a,b,c=func(*args,**kwargs)
        if (a >= b and a <= c) or (a >= c and a <= b):
            m = a
        elif (b >= a and b <= c) or (b >= c and b <= a):
            m = b
        else:
            m = c
        print(f"Second largest number is {m}")
        print("Thank You for using enhance Function")
    return enh

@enhance
def seclargest(a,b,c):
    return a,b,c



seclargest(55,11,2)
seclargest(55,88,2)
seclargest(55,88,66)



#32. Convert all characters of a string to uppercase using for.
def deco1(func):
    def deco2(*args,**kwargs):
        print(f"After converting to Uppercase ")
        a=func(*args,**kwargs)
        u = ""
        for i in a:
            u+=i.upper()
        print(f"Before converting to Uppercase {u}")
    return deco2

@deco1
def uppercase(a):
    return a

uppercase("hello Python")
uppercase("new world")

#33. Calculate average of numbers in a list.
def avg3(func):
    def avg2(*args,**kwargs):
        print("This is decorator for average")
        print(f"The memory id of {func}")
        a=func(*args,**kwargs)
        sum=0
        for i in a:
            sum += i
        print(f"Average is :{sum/len(a)}")

    return avg2
@avg3
def avg1(a):
    return a

avg1([11,11,12,16])
avg1([1,2,3,4,5,6,6,5,3,2,1,4])

#34. Check if a string is a palindrome.
def palindrome(func):
    def wrap(*args,**kwargs):
        k=func(*args,**kwargs)
        i=""
        for n in k:
            i=n+i
        print(k)
        print(i)
        if i==k:
            print("True")
        else:
            print("False")

def pal(k):
    return k

print(pal("LONDON"))
print(pal("LONNOL"))



#35. Print the sum of digits of a number.

def decosum(func):
    def wrapper(*args,**kwargs):
        s = 0
        a=func(*args,**kwargs)
        q=str(a)
        for i in q:
            s = s + int(i)
        print(s)
    return wrapper
@decosum
def sumdig(a):
    return a


sumdig(2345)


#36. Print common elements between two lists.
def decolist(func):
    def deco(*args,**kwargs):
        print("This is decorator for list")
        a,b=func(*args,*kwargs)
        c=[]
        for i in a:
            for j in b:
                if i == j:
                    c.append(i)
        print(f"Common lement between list are: {c}")
        print("Thank you for using decorator function")
        return deco
@decolist
def commonlist(a,b):
    return a,b

print(commonlist([1,2,3,4,5,6],[2,4,6,8,10]))

#37. Print pattern:
#*
#**
#***
#****
def star(a):
    for i in range(1,a):
        print("*" * i)

star(5)
#38. Print pattern:
#1
#12
#123
#1234
def star1(a):
    s=""
    for i in range(1,a):
        s+=str(i)
        print(s)

star1(5)

#39. Print multiplication tables from 1 to n.
def table1(func):
    def table2(*args,**kwargs):
        n=func(*args,**kwargs)
        for i in range(1,n+1):
            print(n, '*', i, '=', n * i)
        print("Thank you for using decorator function")
    return table2

@table1
def table3(n):
    return n
    # for i in range(1,n+1):
    #     for j in range(1,11):
    #          print(f"{i} x {j =} {i*j}")

table3(6)

#40. Count how many words in a sentence.
def decocount(func):
    def wrap(*args,**kwargs):
        s=func(*args,**kwargs).split()
        c = 0
        for i in s:
            c+=1
        print(f"Word count is {c}")
    return wrap
@decocount
def w_count(s):
    return s

w_count("Hello this is a Python Function")


#41. Print a pyramid pattern using for loops.
#42. Print all prime numbers between 1 and 100.
#43. Convert a list of strings to a list of their length
def dec(func):
    def decinner(*args,**kwargs):
        print("welcome to decorator of list")
        list2 = []
        st=func(*args,**kwargs)
        for s in st:
            list2.append(len(s))
        print(list2)
        print("This function returns length of each element")
    return decinner
@dec
def newlist(st):
    return st


newlist(["Hello","Jello","GOA","Puducherry"])
newlist(["Hello","CZECHOSLOVAKIA","GONDWANA","cherry"])
newlist(["Hello","KAILASH","GOA","America"])
newlist(["Hello","Finland","INdonesia","INdia"])
#44. Use nested for loop to print multiplication table grid (1-5).
def printmul(a):
    for i in range(1,a+1):
        print(f"Table of {i}")
        for j in range(1,11):
            print(f"{i} X {j}=={i*j}")

printmul(6)
printmul(2)
printmul(4)
