#PRACTICE ARPAN SHANDILYA 30-11-2025
'''
#SETS
#1. Create a set and add elements
s1={1,2,3,4,5,6,7,8,9,10}
s2={2,4,6,8,10,12,14,16,18,20}
print(s1)
s1.add(11)
print(s1)
#2. Remove an element from a set
s1.remove(11)
print(s1)
#3. Check membership of an element in set
print("Check membership of elements in set")

a=1
if a in s1:
    print(f"'{a}' is in the set :{s1}")
else:
    print(f"'{a}' is not in the set :{s1}")
#4. Find union of two sets
print("Union")
print(s1|s2)
print("Union")
print(s1.union(s2))
#5. Find intersection of two sets
print("Intersection")
print(s1&s2)
print("Intersection")
print(s1.intersection(s2))

#6. Find difference between two sets
print("diffrence")
print(s1.difference(s2))
print("difference")
print(s2.difference(s1))
print("Difference")
print(s1-s2)
print("Difference")
print(s2-s1)
#7. Find symmetric difference between sets
print("Symmetric Difference when s2 in bracket")
print(s1.symmetric_difference(s2))
print("Symmetric Difference when s1 in bracket")
print(s2.symmetric_difference(s1))


#8. Convert list to set to remove duplicates
lst1=['a','b','c','d','d','a','e']
print(lst1)
se1=set(lst1)
print(f"Duplicates removed {list(se1)}")

#9. Check if one set is subset of another
s3={1,2,3,4,5}
print(f"Check {s3} is subset of {s1} :{s3.issubset(s1)}")
print(f"Check {s1} is subset of {s3} :{s1.issubset(s3)}")
#10. Check if one set is superset of another
print(f"Check {s3} is superset of {s1} :{s3.issuperset(s1)}")
print(f"Check {s1} is superset of {s3} :{s1.issuperset(s3)}")

#11. Copy a set
s4=s3.copy()
print(f"Copied set :{s4}")
#12. Clear all elements from a set
s4.clear()
print(f"Cleared set :{s4}")
#13. Create a frozen set
#14. Iterate through a set
#15. Find maximum and minimum in a set
print(f"Max of {s3} is :{max(s3)}")
print(f"Min of {s3} is :{min(s3)}")
#16. Create a set from string characters
#17. Check if two sets are disjoint
print(f"Check if {s1} and {s2} are disjoint :{s1.isdisjoint(s2)}")
print(f"Check whether {s3} and {s1} are disjoint :{s3.isdisjoint(s1)}")
#18. Use set comprehension to filter values
#19. Count unique elements in a list using set
#20. Get length of a set
print(f"Length of set {s3} is :{len(s3)}")
#21. Perform multiple set operations
print(f"Addition of {s3} and {s1} is :{s3|s1}")
print(f"Difference of {s3} and {s1} is :{s1-s3}")
print(f"Intersection of {s3} and {s1} is :{s1.intersection(s3)}")
#22. Add elements from another set
s5=[91,92,93,94,95]
s3.update(s5)
print(s3)
#23. Remove random element using pop()
print(f"Deleting this :{s5.pop()} from {s5} ")
print(s5)
#24. Difference update of a set
print("Difference Update")
print(s1.difference_update(s2))
print(s3.difference_update(s1))
print(s2.difference_update(s1))

#25. Symmetric difference update
print("Symmeteric Difference Update")
print(s1.symmetric_difference_update(s2))
print(s3.symmetric_difference_update(s1))
print(s2.symmetric_difference_update(s1))
#26. Find common elements in list using set
l1=[1,1,2,3,4,5,6]
l2=[3,3,4,5,6,7,8]
com1=set(l1)&set(l2)

print(f"List One: {l1}")
print(f"List Two: {l2}")
print(f"Common elements of {l1} and {l2}: {com1}")

#27. Find duplicates using sets
#28. Convert tuple to set
tp1=("Hello","hi","Namaste","Hey")
st1=set(tp1)
print(st1)

#29. Split set into two based on condition
st2={1,2,3,4,5,6,7,8,9,10}
st3=set()
st4=set()
for x in st2: #Sorted using for loop
    if x%2==0:
        st3.add(x)
    else:
        st4.add(x)

print(f"Original set :{st2}")
print(f"Even set :{st3}")
print(f"Odd set :{st4}")

#30. Check immutability of frozenset
#set5=frozenset([10,11,12,13,14,15,16,17,18,19,20])
#set5.add(21)
#print(set5)

#LISTS

#1. Create a list and print all elements
lsta=["Mohan","Sohan","Dheeraj","Shambhu","Jacob"]
print(lsta)
#2. Append an element to the list
lsta.append("Mason")
print(lsta)
#3. Insert an element at a specific index
lsta.insert(1,"Ramu")
print(lsta)
#4. Remove a specific element from a list
lsta.remove("Ramu")
print(lsta)
#5. Remove an element by index
lsta.pop(0)
print(lsta)
#6. Find the length of a list
lstb=[1,2,3,4,5,6,7,8,9,10]
print(f"Length of {lstb} is :{len(lstb)}")

#7. Sort a list in ascending order
lstc=lstb.sort()
print(f"Ascending :{lstc}")

#8. Sort a list in descending order
lstd=lstb.sort(reverse=True)
print(f"Descending :{lstb}")
#9. Find the maximum and minimum values in a list
print(f"Max of {lstb} is :{max(lstb)}")
print(f"Min of {lstb} is :{min(lstb)}")
#10. Sum all the elements in a list
lst4=[11,4,55,102,101,6,7]
print(f"Sum of elements {lst4} is :{sum(lst4)}")
tot1=0
for n in lst4:
    tot1+=n
print(f"Sum using loop of {lst4} is: {tot1}")

#11. Check if an element exists in a list
print("Check element in list")
print(lst4)
el1=input("Enter element to be checked from above list:")
if el1 in lst4:
    print("Element is present in list")
else:
    print("Element is not present in list")

#12. Reverse a list
lstn=['A','B','C','D','E','F']
print(lstn)
lstr=lstn[::-1]
print(f"Reversed list {lstr}")
#13. Count occurrences of an element in a list
lst6=[1,1,1,2,2,5,5,5,5,5,4,4,4,3,3,3,3,3,3,3,0]
print(lst6)
c1=0
ser1=int(input("Enter element to be counted from above list:"))
for n in lst6:
  if n==ser1:
      c1 += 1
print(f"Total count of element {ser1} is :{c1}")
if c1==0:
    print("Element is not present in list")


#14. Merge two lists
lst8=["sofa","TV","Microwave","AC","Duplex"]
lst9=["Flat","Apartment","Villa","Duplex","TV"]
print(lst9)
print(lst8)
lst10=lst8+lst9
print(lst10)
lst11=lst8.extend(lst9)
print(lst11)

#15. Find common elements in two lists
print(f"Common elments in{lst8} and {lst9}:")
st7=set(lst8).intersection(set(lst9))
print(list(st7))

#16. Find the difference between two lists
lst22=[7,14,21,28,35,42]
lst23=[5,10,15,20,25,30,35,40]
lst24=set(lst23)-set(lst22)
print(f"Difference :{list(lst24)}")

#17. Convert a list to a string
lst25=["Hello ","To ","Python "]
print(lst25)
lst26="".join(lst25)
print(f"Converted to string : {lst26}")

#18. Convert a string to a list
lst25a=" Hello To Python"
lst25b=lst25a.split()
lst27=list(lst26)
print(f"Converted to list by using LIST : {lst27}")
print(f"Converted to list by using split(): {lst25b}")

#19. Remove duplicates from a list
lst29=[2,2,2,4,4,6,6,8,8,8,10,10,10]
lst30=list(set(lst29))
print(f"Removed duplicates from {lst29} and result :{lst30}")
#20. Copy a list using slicing
lst31=lst29[::1]
print(lst31)
lst31[0]=("Arpan")
print(f"Copied list with changes : {lst31}")
print(f"Original list :{lst29}")

#21. List comprehension to create a list of squares
#22. Filter even numbers from a list
lst32=[1,2,3,4,5,6,7,8,9,10,11,12]
even1=[]
for n in lst32:
    if n%2==0:
        even1.append(n)

print(f"Original list : {lst32}")
print(f"Filtered list using for loop: {even1}")


#23. Flatten a nested list

#24. Find index of an element
lst34=["Apple","Orange","Grapes","Plum","Avocado","Kiwi"]
print(lst34)
lst35=input("Enter element to search index :")
print(f"index of {lst35} is :{lst34.index(lst35)}") #using index metghod


#25. Replace an element in a list
print(f"Original List: {lst34}")
lst36=int(input("Enter element index to replace :"))
lst37=input("Enter new element to replace:")
lst34.pop(lst36) #Required to delete old value
lst34.insert(lst36,lst37) #Insert method inserts value at index
print(f"Updated List: {lst34}")
#26. Iterate through a list using for loop

lst38=["apple","banana","orange","watermelon","melon","coconut"]
print(lst38)
for f in lst38:
    print(f)
#27. Create a list of 100 elements using range()
lst39=list(range(1,101))
print(lst39)
lst40=list(range(2,101,2)) #List with even numbers
print(lst40)
#28. Check if a list is empty
lst40.clear()
if len(lst40)==0:
    print("Empty List")
#29. Multiply all elements in a list
lst41=[2,2,3,3,4,4]
print(lst41)
mul1=1
for j in lst41:
    mul1=mul1*j
print(f"Product of elements in List: {mul1}")

#30. Split a list into chunks

#OPERTORS USING MATH
import math
# 1. Area of circle = πr²
inp1=float(input("Enter radius to calculate area of circle:"))
ar1=math.pi*inp1**2
print(f"Area of circle: {ar1}")
# 2. Hypotenuse = √(a² + b²)
inta=float(input("Enter side 1 to calculate hypotenuse:"))
intb=float(input("Enter side 2 to calculate hypotenuse:"))
hypo1=math.sqrt(inta**2+intb**2)
print(f"Hypotenuse: {hypo1}") # 5.0
# 3. Remainder
int3=float(input("Enter Dividend :"))
int4=float(input("Enter Divisor:"))
if int3<int4:
    print("Dividend should be greater than divisor")
else:
    print(f"Remainder is :{int3%int4}")
    print(f"Quotient is :{int3/int4}")
    print(f"Whole part of Quotient is :{int3//int4}")

# 4.Calculate Exponential Power of a number
int5=int(input("Enter a number to know exponential power:"))
int6=int(input("Enter the exponent/power:"))
print(f"Result of {int5}^{int6} is :{int5**int6}")

# 5. Square root of number
int7=int(input("Enter a number to know squareroot:"))
import math
sqr1=math.sqrt(int7)
print(f"Square Root of {int7} is: {sqr1}")

#OPERATORS
print((2+3*4)) #  (multiplication happens first)
print((2 + 3) * 4) #  (parentheses take precedence)
print(2 + 3 * 4) #  (parentheses take precedence)
print(2 + (3 * 4)) #  (parentheses take precedence)
print(2 ** 3 * 2) # (exponentiation first, then multiplication)
print(2 * 3 ** 2) #(exponentiation first, then multiplication)
print(15 / 3 + 2 * 2) # (division and multiplication first


#CONDITIONAL STATEMENTS

#1.	Write a program to check whether a number is even or odd.
con2=int(input("Enter a number to check Even or Odd:"))
if con2==0:
    print("Number is Neutral")
elif con2%2==0:
    print("Number is Even")
else:
    print("Number is Odd")
#2.	Ask the user for a number and determine whether it is positive, negative, or zero.
con1=int(input("Enter number to check positive,negative or zero:"))
if con1==0:
    print("Number is Zero")
elif con1>0:
    print("Number is Positive")
else:
    print("Number is Negative")
##3.	Input two numbers and print the largest of the two.
con3=int(input("Enter number One:"))
con4=int(input("Enter number Two:"))
if con3==con4:
    print("Both Number are Equal")
else:
    print(f"Largest number in {con3} and {con4} is :{max(con3,con4)}")
##4.	Check whether a person is eligible to vote (age ≥ 18).
con5=int(input("Enter Age of Person:"))
if con5>17:
    print("Eligible to Vote")
else:
    print("Not Eligible to Vote")
#5.	Input a year and determine if it is a leap year.
con6=int(input("Enter Year to check:"))
if con6%4==0:
    print("This Year is Leap Year")
else:
    print("This Year is NOT Leap Year")
#6.	Input a character and check whether it is a vowel or consonant.
alp1=input("Enter a Single Character to Check Consonant and Vowel:")
if alp1 in "aeiouAEIOU":
    print("Character is Vowel")
elif alp1.isalpha():
    print("Character is Consonant")
else:
    print("Character is Not Alphabet")

#7.	Input a number and check whether it is divisible by 5 and 11.
con7=int(input("Enter a Number to check Divisible by 5 and 11:"))
if con7%5==0 and con7%11==0:
    print(f"{con7} is Divisible by 5 and 11:")
elif con7%5==0:
    print(f"{con7} is Divisible by 5")
elif con7%11==0:
    print(f"{con7} is Divisible by 11")
else:
    print(f"{con7} is Not Divisible by 5 or 11")
#8.	Input a number and determine if it is a multiple of 3 or 7.

con8=int(input("Enter a Number to check Divisible by 3 and 7:"))
if con8%3==0 and con8%7==0:
    print(f"{con8} is Divisible by 3 and 7:")
elif con8%3==0:
    print(f"{con8} is Divisible by 3")
elif con8%7==0:
    print(f"{con8} is Divisible by 7")
else:
    print(f"{con8} is Not Divisible by 3 or 7")

#9.	Write a program to check whether a number is three-digit or not.
con9=int(input("Enter a Number to check Three Digit or Not:"))
if con9>99 and con9<1000:
    print(f"{con9} is Three Digit Number")
else:
    print(f"{con9} is Not Three Digit Number")

#10.	Ask the user for marks and print whether they pass or fail (pass ≥ 40).
con10=int(input("Enter Marks in a Subject:"))
if con10>39 and con10<101:
    print("Congratulations You Passed")
elif con10<40:
    print("Sorry You Failed")
else:
    print("Marks not Valid")
#11.	Input three numbers and print the largest.
num1=int(input("Enter Number One:"))
num2=int(input("Enter Number Two:"))
num3=int(input("Enter Number Three:"))
print(f"Max Number from above three is :{max(num1,num2,num3)}")
#12.	Input three sides and check if they form a valid triangle.
side1=int(input("Enter Side 1:"))
side2=int(input("Enter Side 2:"))
side3=int(input("Enter Side 3:"))
if side1+side2>side3 and side2+side3>side1 and side1+side3>side2:
    print("They form a Valid Triangle")
else:
    print("They do not form a Valid Triangle")
#13.	Check whether a character is uppercase or lowercase.
alp4=input("Enter a Single Character to check Uppercase or Lowercase:")
if alp4.isalpha():
    if alp4.isupper():
        print("Uppercase")
    else:
        print("Lowercase")
else:
    print("You Entered Wrong Character")
#14.	Input a temperature and display whether it is hot, warm, or cold.
t1=int(input("Enter Temprature in Celcius to Check:"))
if t1>30:
    print("Temprature is HOT")
elif t1<31 and t1>20:
    print("Temprature is WARM")
else:
    print("Temprature is COLD")
#15.	Input a number and check whether it is prime (using conditional logic only).

prime1= int(input("Enter a number to check: "))
prime2=True
if prime1<= 1:
    prime2=False
elif prime1== 2:
    prime2= True
elif prime1% 22==0: #2 is the only even prime
    prime2= False
elif prime1%3==0 and prime1>3: #all multiple of 3 are not prime
    prime2=False
elif prime1%5==0 and prime1> 5: #all multiple of 5 are not prime
    prime2= False
elif prime1%7==0 and prime1> 7: #all multiple of 7 are not prime
    prime2= False

if prime2== True:
    print(f"{prime1} is Prime")
else:
    print(f"{prime1} is Not Prime")


#16.Check whether a given year is a century year (divisible by 100).
year2=int(input("Enter Year to Check Century Year:"))
if year2%100==0:
    print("Year is Century Year")
else:
    print("Year is Not Century Year")
#17.	Input a number and determine whether it is an Armstrong number.
arm1=int(input("Enter a number to check Armstrong Number : ")) #these are numbers in which sum of individual digits raised to the power of no. of digits in number is equal to number
arm2=arm1
p=0
l1=len(str(arm1)) #len can only work with string
while arm1>0:
    l2=arm1%10 #to extract single digit
    p=p+l2**l1
    arm1//=10

if p==arm1:
    print(f"{arm2} is an Armstrong number")
else:
    print(f"{arm2} is not an Armstrong number")
#18.	Display a message depending on time (24-hour format):
#•	Morning (5–11), Afternoon (12–16), Evening (17–20), Night (21–24).
tm1=int(input("Enter Hour to Check 0-24:"))
if tm1 in range(5,12):
    print("This is Morning")
elif tm1 in range(12,17):
    print("This is Afternoon")
elif tm1 in range(17,21):
    print("This is Evening")
elif tm1 in range(21,25):
    print("This is Night")
else:
    print("Hour out of range")

#19.	Input month number (1–12) and print the number of days in that month.
con8=int(input("Enter the month number to know no. of days :"))
if con8==2:
    con9=int(input("Enter the Year to know actual days:"))
    if con9%4==0:
        print("Month Has 29 Days")
    else:
        print("Month Has 28 Days")
elif con8 in [1,3,5,7,8,10,12]:
    print("Month Has 31 Days")
elif con8 in [4,6,9,11]:
    print("Month Has 30 Days")
else:
    print("Month out of Range")
#20.	Input a student’s score and print grade:
#90–100: A
#80–89: B
#70–79: C
#60–69: D
#<60: F
scor=int(input("Score to Check Grade:"))
if scor in range(90,101):
    print("Grade is A")
elif scor in range(80,90):
    print("Grade is B")
elif scor in range(70,80):
    print("Grade is C")
elif scor in range(60,70):
    print("Grade is D")
elif scor in range(0,61):
    print("Grade is F")
else:
    print("Invalid Score Entered")
#21.	Write a simple calculator using conditional statements (+, -, *, /).
cal1=float(input("Enter Number One:"))
cal2=float(input("Enter Number Two:"))
cal3=input("Enter Sign of Operation to Perform +,-,*,/: ")
if cal3=="+":
    print(f"{cal1} + {cal2} = {cal1+cal2}")
elif cal3=="-":
    print(f"{cal1} - {cal2} = {cal1-cal2}")
elif cal3=="*":
    print(f"{cal1} * {cal2} = {cal1*cal2}")
elif cal3=="/":
    print(f"{cal1} / {cal2} = {cal1/cal2}")
else:
    print("Invalid Operation")
#22.	Input electricity units and calculate bill using:
#0–100 → ₹5/unit
#101–300 → ₹7/unit
#>300 → ₹10/unit
elec1=int(input("Enter Total Units:"))
if elec1 in range(0,101):
    print(f"Total Bill is :{elec1*5}")
elif elec1 in range(101,301):
    print(f"Total Bill is :{(elec1-100)*7+500}")
elif elec1>300:
    print(f"Total Bill is :{(elec1-300)*10+1900}")
else:
    print("Please Enter Valid Units")

#23.	Check eligibility for loan approval based on salary, age, and credit score.
sal3=int(input("Enter Total Salary :"))
age3=int(input("Enter Age :"))
cre3=int(input("Enter Credit Score:"))
lon3=True
if age3 not in range(18,66):
    lon3=False
elif sal3<25000:
    lon3=False
elif cre3<600:
    lon3=False

if lon3:
    print("Congrats You are Eligible for a Loan")
else:
    print("You are Not Eligible for a Loan")


#24.	Input a password and validate:

#•	At least 8 characters
#•	Contains a digit
#•	Contains uppercase and lowercase
#•	Contains a special character

pass1=input("Enter Password :")
pass2=True
dig=any(a.isdigit() for a in pass1)
let=any(a.isupper for a in pass1)
let2=any(a.islower() for a in pass1)
chr1="!@#$%^&*()_?"
chr2=any(c in chr1 for c in pass1) #any checks that any character matches or not
if len(pass1)<9:
    print("Password is too short")
    pass2=False
elif dig==False:
    print("Password does not contain digit")
    pass2=False
elif let==False:
    print("Password does not contain Uppercase letter")
    pass2=False
elif let2==False:
    print("Password does not contain Lowercase letter")
    pass2=False
elif chr2==False:
    print("Password does not contain special character")
    pass2=False

if pass2==True:
    print("Password is Eligible")
else:
    print("Password is Not Eligible")

#25.	Input the day number (1–7) and print whether it is a weekday or weekend.
day1=int(input("Enter Day Number 1-7 where 1 is Monday:"))
if day1 in range(1,6):
    print("Weekday")
elif day1 in range(6,8):
    print("Weekend")
else:
    print("Day out of range")


#26.	Input income and calculate tax:
#< 5 lakh: No tax
#5–10 lakh: 20%
#> 10 lakh: 30%

inc=int(input("Enter Your Income:"))
t1=0
if inc in range(500000,1000000):
    t1=(inc-500000)*0.20
elif inc>1000000:
    t1=(inc-1000000)*0.30+100000
else:
    print("Income Not in Range ")

print(f"Tax is :{t1}")

#27.	Determine the type of triangle (equilateral, isosceles, scalene) using three sides.
print("Know the Type of Triangle")
d1=int(input("Enter Side 1:"))
d2=int(input("Enter Side 2:"))
d3=int(input("Enter Side 3:"))
if d1+d2<d3 or d1+d3<d2 or d2+d3<d3:
    print("Invalid Triangle")
elif d1==d2==d3:
    print("Equilateral Triangle")
elif d1==d2 or d2==d3 or d3==d1:
    print("Icoceles Triangle")
else:
    print("Scalene Triangle")

#28.	Input a number and determine whether it is perfect, abundant, or deficient.
numm=int(input("Enter a number: "))
sd= 0

for cou in range(1,numm): #range is used to check for values in range where last point is not included
    if numm%cou==0: #Extract all the factors of the numbers excluding the number itself
        sd=sd+cou
if sd==numm:
    print(f"{numm} is a Perfect number") #sum of factors is equal to the number
elif sd>numm:
    print(f"{numm} is an Abundant number") #sum of factors is greater than the number
else:
    print(f"{numm} is a Deficient number" )#sum of factors is less than the number

#29.	Check if a given string is palindrome or not.
pal1=input("Enter a string to check Palindrome:")
pal2=pal1.lower()
pal3=pal1[::-1]
if pal2==pal3:
    print("Entered String is Palindrome")
else:
    print("Entered String is not Palindrome")
'''

#30.	Validate a username:
#•	Must start with an alphabet
#•	Must contain no spaces
#•	Must be 5 to 15 characters long
user1=input("Enter username to Validate: ")
cou= True
if len(user1) not in range (5,16): # check length
    print("Length is NOT Valid")
    cou=False
 #Check for first aplphabet
if user1[0].isalpha()==False:
    print("Does Not start with an alphabet") #used to check first character
    cou=False

if ' ' in user1: #Checking for space
    print("Should not have Space")
    cou=False

if cou is True:
    print("Username is VALID !")
else:
    print("Username is NOT VALID!")





