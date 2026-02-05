#PRACTICE 02-12-2025 ARPAN SHANDILYA
'''
lst1=[1,2,3,4,5,6,7,8,9,10]
lst2=[1,2,3,4,5,6,7,8,9,10]
for i in lst1:
    print("==================")
    for j in lst2:
           print(f"{i} X {j} = {i*j}")
for i in range(1, 11):
    for j in range(1, 11):
           print(f"{i} X {j} = {i*j}")
'''
'''
nest_list = [1,"hello",[1,2,3],[4,5,6],[7,8,9]]
flatten_list = []
for item in nest_list:
    print(f"This is item: {item}")
    if type(item) == list:
        for i in item:
            flatten_list.append(i)
    else:
        flatten_list.append(item)
print(flatten_list)


#Flatten a nested list:

newlist=[1,"hello",[1,2,3],[4,5,[3,5],6],[7,8,[12,17],9]]
new2=[]
for a in newlist:    #for three nested lists three for loops and three if
    if type(a)==list:
        for b in a:
            if type(b)==list:
                for c in b:
                    if type(c)==list:
                        new2.append(c)
            else:
                new2.append(b)
    else:
        new2.append(a)

print(new2)

num1=int(input("Enter a number to check: "))
num2=str(num1)
l=len(num2)
s1=0
for d in num2:
    s1=int(s1**l)
if s1==num1:
    print("Number is Armstrong")
else:
    print("Number is not Armstrong")
'''
'''
str1=input("Enter a string: ")
str2=""
for c in str1:
    str2=c+str2
print(f"Reversed :{str2}")

#Flatten this dictionary
some = {"a":12,"d":{"c":24},"b":25}
d={}


#Find the Second Largest Number
a=int(input("Enter number 1: "))
b=int(input("Enter number 2: "))
c=int(input("Enter number 3: "))
if (a<=b<=c) or (a>=b>=c):
    print(b)
elif (b<=c<=a) or (b>=c>=a):
    print(c)
else:
    print(a)


#FUNCTIONS
#1.	Write a program to check whether a number is even or odd.
def evenodd():
    n = int(input("Enter a number To Check ODD or EVEN: "))
    if n % 2 == 0:
       d1="Even"
    else:
       d1="Odd"
    print(f"{n} is {d1}")

evenodd()
#2.	Ask the user for a number and determine whether it is positive, negative, or zero.
def Pos1():
    n2= int(input("Enter a number to Check Postive Negative or Zero: "))
    if n2 > 0:
        d2= "Positive"
    elif n2 < 0:
        d2= "Negative"
    else:
        d2= "Zero"
    print(f"The number is {d2}")

Pos1()
#3.	Input two numbers and print the largest of the two.
def max1(n1,n2):
        r= max(n1, n2)
        return r

print(max1(11,12))

#4.	Check whether a person is eligible to vote (age ≥ 18).
def vote():
    age=int(input("Enter your age: "))
    if age>=18:
       e1="Eligible"
    else:
       e1="Not Eligible"
    print(f"You are {e1} to vote")

#5.	Input a year and determine if it is a leap year.
def leap(year):
    if year%4==0:
        print("Year is Leap")
    else:
        print("Year is Not Leap")

year(2024)
#6.	Input a character and check whether it is a vowel or consonant.
def vow_con():
    ch=input("Enter the character: ")
    if ch in "aeiouAEIOU":
        print(f"{ch} is vowel")
    elif ch.isalpha():
        print(f"{ch} is consonant")
    else:
        print(f"{ch} is neither vowel nor consonant")

vow_con()

#7.	Input a number and check whether it is divisible by 5 and 7.
def five_seven(a):
    if a%5==0 and a%7==0:
        return "Yes"
    else:
        return "No"

print(five_seven(35))

#8.	Input a number and determine if it is a multiple of 3 or 7.
def three_seven(a):
    if a%3==0 and a%7==0:
        return "Yes"
    else:
        return "No"

print(three_seven(35))
#9.	Write a program to check whether a number is three-digit or not.
def three_d(a):
    if a>99 and a<1000:
        return "Yes Three Digit"
    else:
        return "Not Three Digit"

print(three_d(123))
#10.	Ask the user for marks and print whether they pass or fail (pass ≥ 40).
def pass_fail():
    marks=int(input("Enter your marks: "))
    if marks >=40:
        res="Pass"  
    else:
        res="Fail"
    print(f"Result: {res}")

pass_fail()
#11.	Input three numbers and print the largest.
def maxnum(n1,n2,n3):
    if n1==n2==n3:
        print("All are Equal")
    else:
        m1=max(n1, n2, n3)
        print(f"Largest: {m1}")

maxnum(123,145,691)
maxnum(123,145,145)
maxnum(123,123,123)
#12.	Input three sides and check if they form a valid triangle.
def tri_check():
    s1 = int(input("Enter first side: "))
    s2 = int(input("Enter second side: "))
    s3 = int(input("Enter third side: "))
    if (s1 + s2 > s3) and (s2 + s3 > s1) and (s1 + s3 > s2):
        print("Valid Triangle")
    else:
        print("Invalid Triangle")

tri_check()

#13.	Check whether a character is uppercase or lowercase.
def uplow():
    a=input("Enter a character: ")
    if a.isalpha() and len(a)==1:
       if a.islower():
           print(f"{a} is Lowercase")
       else:
           print(f"{a} is Uppercase")
    else:
        print("Invalid Input")

i=0
c="y"
while i<10 and c!="n":
    uplow()           #Using function in loop
    c=input("Enter 'n' to stop execution or 'y' to continue :")

#14.	Input a temperature and display whether it is hot, warm, or cold.
def tempc():
    temp=int(input("Enter temperature (°C): "))
    if temp > 30:
        res= "Hot"
    elif temp >= 20:
        res="Warm"
    else:
         res= "Cold"
    print(f"It is {res}")

tempc()

#15.	Input a number and check whether it is prime (using conditional logic only).

def isprime(numd):
    is_prime = True
    if numd <= 1:
        is_prime = False
    elif numd == 2:
        is_prime = True
    elif numd % 2 == 0:
        is_prime = False
    elif numd % 3 == 0 and numd >3:
        is_prime = False
    elif numd % 5 == 0 and numd >5:
        is_prime = False
    elif numd % 7 == 0 and numd >7:
        is_prime = False
    return is_prime


print(isprime(2))
print(isprime(3))
print(isprime(4))
print(isprime(5))
print(isprime(6))
print(isprime(7))
print(isprime(8))

#checking all  numbers from 1 to 50 for prime:
for i in range(1,50):
    print(f"Whether {i} is Prime: {isprime(i)}")

#16.	Check whether a given year is a century year (divisible by 100).
def century():
    year=int(input("Enter a year: "))
    if year % 100 == 0:
        res="Century Year"
    else:
        res="Not a Century Year"
    print(res)

century()
#17.	Input a number and determine whether it is an Armstrong number.
def armstrong():
    """Armstrong number Check Function"""
    nume = int(input(
        "Enter a number: "))  # these are numbers in which sum of individual digits raised to the power of no. of digits in number is equal to number
    on=nume
    sp =0
    d1 = len(str(nume))

    while nume > 0:
        d2 =nume % 10  # to extract single digit
        sp =sp + d2 ** d1
        nume //= 10

    if sp == on:
        print(f"{on} is an Armstrong number")
    else:
        print(f"{on} is not an Armstrong number")

armstrong()
print(armstrong.__doc__)

#18.	Display a message depending on time (24-hour format):
#•	Morning (5–11), Afternoon (12–16), Evening (17–20), Night (21–24).
def time(t):
    if t in range (5,12):
        print("MORNING")
    elif t in range (12,17):
        print("AFTERNOON")
    elif t in range (17,21):
        print("EVENING")
    elif t in range (21,25):
        print("NIGHT")
    else:
        print("Invalid Input")

i=0
while i<5:
    inp=int(input("Enter a time between 5-24: ")) #using loop for user inputs
    time(inp)
    i+=1

#19.	Input month number (1–12) and print the number of days in that month.
def days(mon):
    if mon == 2:
        print(f"Month no. {mon} has 28 or 29 Days ")
    elif mon in [1,3,5,7,8,10,12]:
        print(f"Month no. {mon} has 31 Days ")
    elif mon in [4,6,9,11]:
        print(f"Month no. {mon} has 30 Days ")
    else:
        print(f"Month no. {mon} is not in range of 1-12 ")


for m in range(1,15):
    days(m)                #using loop to pass arguments



#20.	Input a student’s score and print grade:
#90–100: A
#80–89: B
#70–79: C
#60–69: D
#<60: F
def score():
    mar1=int(input("Enter your score: "))
    if 90 <= mar1 <= 100:
        print("Grade: A")
    elif 80 <= mar1 < 90:
        print("Grade: B")
    elif 70 <= mar1 < 80:
        print("Grade: C")
    elif 60 <= mar1 < 70:
        print("Grade: D")
    elif mar1 < 60:
        print("Grade: F")
    else:
        print("Invalid score")

ch="c"
while ch=="c":
    score()
    ch=input("To Continue Execution press enter 'c' else any other character: ")
'''
#21.	Write a simple calculator using conditional statements (+, -, *, /).
def calculator():
    num1= float(input("Enter first number: "))
    op= input("Enter operator (+, -, *, /): ")
    num2=float(input("Enter second number: "))
    res3=0
    if op == '+':
        res3 = num1+ num2
    elif op == '-':
        res3 = num1 - num2
    elif op == '*':
        res3 = num1 * num2
    elif op == '/':
        if num2!= 0:
            res3 =num1/num2
        else:
            print("Error: Division by zero")
    else:
        print("Invalid operator")
    print(f"{num1} {op} {num2} = {res3}")

calculator()
calculator()

#22.	Input electricity units and calculate bill using:
#0–100 → ₹5/unit
#101–300 → ₹7/unit
#>300 → ₹10/unit
#23.	Check eligibility for loan approval based on salary, age, and credit score.
#24.	Input a password and validate:
#•	At least 8 characters
#•	Contains a digit
#•	Contains uppercase and lowercase
#•	Contains a special character
#25.	Input the day number (1–7) and print whether it is a weekday or weekend.
#26.	Input income and calculate tax:
#< 5 lakh: No tax
#5–10 lakh: 20%
#> 10 lakh: 30%
#27.	Determine the type of triangle (equilateral, isosceles, scalene) using three sides.
#28.	Input a number and determine whether it is perfect, abundant, or deficient.
#29.	Check if a given string is palindrome or not.
#30.	Validate a username:
#•	Must start with an alphabet
#•	Must contain no spaces
#•	Must be 5 to 15 characters long










