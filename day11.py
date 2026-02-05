#Python List, Tuple, Dictionary, Set
#List - 30 Questions
#1. Create a list and print all elements
'''lst=["Uttar Pradesh","Madhya Pradesh","Himachal Pradesh"]
print(lst)
#2. Append an element to the list
lst.append("Andhra Pradesh")
print(lst)
#3. Insert an element at a specific index
lst.insert(1,"Arunachal Pradesh")
print(lst)

#4. Remove a specific element from a list
lst.remove("Arunachal Pradesh")
print(lst)
#5. Remove an element by index
lst.pop(1)
print(lst)
#6. Find the length of a list
print(len(lst))

#7. Sort a list in ascending order
lst1=[11,22,77,99,00,33,33,55,66,99]
lst1.sort()
print(lst1)
#8. Sort a list in descending order
lst1.sort(reverse=True)
print(lst1)
#9. Find the maximum and minimum values in a list
print(max(lst1))
print(min(lst1))
#10. Sum all the elements in a list
print(sum(lst1))

#11. Check if an element exists in a list
if lst1.count(11) >=1:
    print(f"This element 11 exists in the list :{lst1}")
#12. Reverse a list
lst1.reverse()
print(lst1)
#13. Count occurrences of an element in a list
print(lst1.count(99))
#14. Merge two lists
lst2=[1,2,3,4,5,11,22]
lst3=lst1+lst2
print(lst3)
#15. Find common elements in two lists
com=set(lst1).intersection(lst2)
print(list(com))

#16. Find the difference between two lists
dif=set(lst1).difference(lst2)
print(list(dif))
dif1=set(lst2).difference(lst1)
print(list(dif1))
#17. Convert a list to a string
lst4=str(lst1)
print(lst4)
#18. Convert a string to a list
s1="Hello this is my house"
s1.replace(" ","")
s2=list(s1)
print(s2)
#19. Remove duplicates from a list
print(lst3)
lst5=set(lst3)
print(lst5)
#20. Copy a list using slicing
lst9=[2,4,6,8,10,12,14,16,18,20]
len1=len(lst9)
print(len1)
print(lst9)

lst6=[]
if i<=len1:
  lst6[i]=lst9[i]
  i=i+1
else:
  print(lst6)
lst6=lst9[:]
print(lst9)
lst7=lst9.copy()
print(lst7)'''










#21. List comprehension to create a list of squares
#22. Filter even numbers from a list
#23. Flatten a nested list
#24. Find index of an element
#25. Replace an element in a list
#26. Iterate through a list using for loop
#27. Create a list of 100 elements using range()
#28. Check if a list is empty
#29. Multiply all elements in a list
#30. Split a list into chunks

#ACTIVITY 28-11-2025
#Input three sides and check if they form a valid triangle.
'''print("Check whether Valid Triangle")
tri1=float(input("Enter Side 1 : "))
tri2=float(input("Enter Side 2 : "))
tri3=float(input("Enter Side 3 : "))
if tri1+tri2>tri3 and tri2+tri3>tri1 and tri1+tri3>tri2 :
    print("Triangle is valid")
else:
    print("Triangle is invalid")'''

#Input a character and check whether it is a vowel or consonant.
'''print("\nCheck whether a vowel or consonant")
char1=input("Input a single Character :")
l=len(char1)
if l==1 and char1 in "aeiouAEIOU":
    print(f"{char1} is a vowel")
elif char1.isalpha():
    print(f"{char1} is a consonant")

else:
    print("Invalid Input")'''

#26.	Input income and calculate tax:
#< 5 lakh: No tax
#5–10 lakh: 20%
#> 10 lakh: 30%
'''print("Check for income tax")
inc=int(input("Enter your income :"))
tax=0
if inc<=500000:
    tax=0
elif inc>500000 and inc<=1000000:
    tax=(inc-500000)*0.20
else:
    tax=(inc-500000)*0.20+(inc-1000000)*0.30

print(f"Total Tax is : {tax} Rupees")'''

#Check if a triangle is iscoceles,scalene,or equilateral
'''print("Check Triangle Type")
side1=float(input("Enter Side 1 : "))
side2=float(input("Enter Side 2 : "))
side3=float(input("Enter Side 3 : "))
if side1+side2<=side3 or side2+side3<=side1 or side3+side1<=side2:
    print("Triangle is Invalid")
elif side1==side2==side3:
    print("Triangle is Equilateral")
elif side1==side2 or side2==side3 or side3==side1: 
    print("Triangle is Icoceles")
else:
    print("Triangle is Scalene")'''
#Validate a username:
#•	Must start with an alphabet
#•	Must contain no spaces
#•	Must be 5 to 15 characters long
'''print("Check the validity of username")
user1=input("Enter your username :")
if user1[0].isalpha() and user1 not in ' ' and 5<=len(user1)<=15:
    print("Username is valid")
else:
    print("Username is invalid")'''
#Input month number (1–12) and print the number of days in that month.
'''print("Check the number of days in a month")
day1=int(input("Enter your number of the month from 1-12 :"))
if day1 in [1,2,3,4,5,6,7,8,9,10,11,12]:
    print("Month is valid")
if day1== 2:
    print("Days are 28 or 29 in leap year")
elif day1 in [4,6,9,11]:
        print("Days are 30")
elif day1 in [1,3,5,7,8,10,12]:
       print("Days are 31")
else:
    print("Month is invalid")'''
#Input a temperature and display whether it is hot, warm, or cold.
'''print("Check the temprature")
temp=int(input("Enter your temperature in Celcius:"))
if temp>30:
    print("Temperature is HOT")
elif 20<temp<=30:
    print("Temperature is WARM")
else:
    print("Temperature is COLD")'''

#Display a message depending on time (24-hour format):
#•	Morning (5–11), Afternoon (12–16), Evening (17–20), Night (21–4)
'''print("Check the time of the day")
tm=int(input("Enter your time in Hours (0-24):"))
if 5<=tm<=11:
    print("Time is MORNING")
elif 12>=tm>=16:
    print("Time is AFTERNOON")
elif 17<=tm<=20:
    print("Time is EVENING")
elif 21<=tm<=24:
    print("Time is NIGHT")
else:
    print("Invalid Time Entered")'''

#20.	Input a student’s score and print grade:
#90–100: A
#80–89: B
#70–79: C
#60–69: D
#<60: F

'''print("=======Check GRADE of student=====")
mar1=int(input("Enter your marks:"))
if 90<=mar1<=100:
    print("Grade is A")
elif 80<=mar1<90:
    print("Grade is B")
elif 70<=mar1<80:
    print("Grade is C")
elif 60<=mar1<70:
    print("Grade is D")
elif mar1<60:
    print("Grade is F \n TRY HARDER ")
else:
    print("Invalid marks entered")'''

#Ask the user for a number and determine whether it is positive, negative, or zero.
'''print("Check whether a number is positive negative or Zero")
num=int(input("Enter a number:"))
if num==0:
    print("Number is Zero")
elif num>0:
    print("Number is Positive")
elif num<0:
    print("Number is Negative")'''










