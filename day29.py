#PRACTICE FILE-18-12-2025-ARPAN SHANDILYA
#Method Overloading
# class Cloth:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
#     def get_price(self):
#         return self.price
#
#     def update_price(self, price):
#         self.price = price
#         print(f"Updated Price of Cloth: {self.price}")
#
#     def get_info(self):
#         return f"Cloth: {self.name}, Price: ₹{self.price}"
#
# class Shirt(Cloth):
#
#     def get_info(self):
#         return f"Shirt: {self.name}, Price: ₹{self.price}"
#
#     def update_price(self, price):
#         self.price = price
#         print(f"Updated Price of Shirt: {self.price}")
#
# class Saree(Cloth):
#
#     def get_info(self):
#         return f"Saree: {self.name}, Price: ₹{self.price}"
#
#     def update_price(self, price):
#         self.price = price
#         print(f"Updated Price of Saree: {self.price}")
#
# class Fabric(Cloth):
#
#     def get_info(self):
#          return f"Fabric: {self.name}, Price: ₹{self.price} per meter"
#
#     def update_price(self, price):
#         self.price = price
#         print(f"Updated Price of Fabric: {self.price}")
#
# cloth = Cloth("Rayon Cloths", 1000)
# print(cloth.get_info())
# print(cloth.get_price())
# shirt = Shirt("Cotton Shirt", 500)
# saree = Saree("Silk Saree", 3000)
# fabric = Fabric("Viscose Fabric", 200)
# print(shirt.get_info())
# shirt.update_price(869)
# print(saree.get_info())
# saree.update_price(9500)
# print(fabric.get_info())
# fabric.update_price(650)



#Function Polymorphism
# print(len("Hello World"))
# l=[1,2,3,4,2,6]
# print(len(l))
# q={"a","b","c"}
# print(type(q))


#Operator Overloading

# a=10
# b=20
# print(a+b)
# c="Hello"
# d="Arpan"
# print(c+d)
# e=[1,2,3,4,5,6]
# f=[5,6,7,8]
# print(e+f)


#ASSESSEMENT 3 -17-12-2025 -ARPAN SHANDILYA

#1
# list_1=[20,30,10,8,50]
# i=int(input("Enter a Number"))
# if i in list_1:
#     p=list_1.index(i)
#     list_1.insert(p+1,i)
# else:
#     list_1.insert(0,i)
# print(list_1)
#

#----------------------
#2
# inp="I LikE fRies"
# rev=""
# n=inp[2:12].split()
# for w in n:
#     rev+=w[::-1]
# for i in rev:
#     if i.isupper():
#         rev=rev+i.lower()
#     elif i.islower():
#         rev=rev+i.upper()
# print(rev)

#--------------------------------
#3
# def is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True
# prime_numbers = []
# for num in range(1, 101):
#     if is_prime(num):
#         prime_numbers.append(num)
#         print(num, end=" ")
# print(f"\n\nTotal number of primes from 1 to 100: {len(prime_numbers)}")
#
# -------------------------------
# 4
# num=int(input("Enter a number: "))
# new=0
# while num!=0:
#     num1=num%10
#     new=(new*10)+num1
#     num=num//10
# print(new)
#------------------------------------
#5
# s="aaabbcccc"
# string2=""
# con=1
# for i in range (1,len(s)):
#    if s[i]==s[i-1]:
#        con=con+1
#    else:
#        string2=string2+s[i]+str(con)
#        con=1
# print(string2)

#-------------------------
#6
# num1=int(input("Enter a number: "))
# num2=""
# num3=num1
# while num1>0:
#     bin=num1%2
#     num2=str(bin)+num2
#     num1=num1//2
#
# print(f"Binary of {num3} is : {num2}")
#
#-------------------
#7
# list_2=['a',1,'b',2,'c',3]
# dic1={}
# dic1=dict(list_2)
# print(dic1)

#------------------
#8
# def decorator(func):
#     counter=0
#     def wrap(*args, **kwargs):
#         if counter>=3:
#             print("Limit Exceeded")
#         else:
#             print(func(*args, **kwargs))
#             counter+=1
#     return wrap
# @decorator
# def sum(a,b):
#     return a+b
# sum(3,4)

#---------------------
#9
#-----------------------
#10
# class Shape:
#     def area(self):
#         print("Area Calculator")
#
# class Rectangle(Shape):
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#     def area(self):
#         return (self.width * self.height)
#
# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius
#
#     def area(self):
#         return 3.14 * (self.radius**2)
#
# class Square(Shape):
#     def __init__(self, side):
#         self.side = side
#
#     def area(self):
#         return self.side**2
#
# sq=Square(5)
# rec=Rectangle(10,20)
# cir=Circle(5)
# print(sq.area())
# print(rec.area())
# print(cir.area())
#
#
#----------------------------------
#11

# class BankAccount:
#     def __init__(self, account_no, account_name, account_balance):
#         self.account_no = account_no
#         self.account_name = account_name
#         self.account_balance = account_balance
#
#     def deposit(self,dep):
#         if dep<0:
#             print("You cannot deposit negative amount")
#         else:
#             self.account_balance+=dep
#             print(f"₹{dep} added .Your new account balance is ₹{self.account_balance}")
#
#     def withdraw(self,wit):
#         if wit<0:
#             print("Invalid amount")
#         elif wit>self.account_balance:
#             print("Insufficient Balance to withdraw")
#         else:
#             self.account_balance-=wit
#             print(f"Succesfully withdrawn ₹{wit} .New Balance is ₹{self.account_balance} ")
#
#     def displaydetails(self):
#         print(f"Account No: {self.account_no}")
#         print(f"Account Name: {self.account_name}")
#         print(f"Account Balance: {self.account_balance}")
#
# ba1=BankAccount("124465871250","Arpan Shandilya",100000000000000000000000)
# ba1.deposit(900000000)
# ba1.withdraw(5600000000000)
# ba1.displaydetails()
#

#--------------------------------
#12
# class Library:
#
#     def __init__(self,id,book_id):
#         self.id = id
#         self.book_id = book_id
#
#     def returnDate(self,date):
#         D=date+10
#         return D
#
#     def cal_Fine(self,issue_date,return_date):
#         s=Library.returnDate(issue_date)
#         if return_date<=s:
#             print(f"No Fine Book ID:{self.book_id}")
#         else:
#             print(f"Fine For Member ID:{self.id} = ₹ {new-s}*100")
#
#     def show(self):
#         print(f"Book Id: {self.book_id} \n Member ID: {self.id}")
#
# l1=Library(241,1001)
# l2=Library(242,1002)
# l2.cal_Fine("20.11.25","25.11.25")

#============================================================================================
#============================================================================================
#ENCAPSULATION:

