# Assignment 1: Simple Car Class Create a class named Car.
# • It should have three attributes: make, model, and year.
# • It should have a method display_info() that prints out the car's make, model,
# and year in a readable format (e.g., "2020 Honda Civic").
# • Create two different Car objects, assign them values for their attributes, and
# call the display_info() method for each.
#import math


# class Car:
#     def __init__(self, make, model, year):
#         self.make = make
#         self.model =model
#         self.year=year
#
#     def display_info(self):
#          print(self.make, self.model, self.year)
#
#car1=Car("Ford", "Mustang", "2015")
#car2=Car("Ford", "Freestyle", "2016")
#car3=Car("Hyundai", "Tuscon", "2017")
#car1.display_info()
#car2.display_info()
#car3.display_info()

# Assignment 2: Book Details Create a class named Book.
# • Attributes: title, author, pages.
# • Method: get_summary() that returns a string formatted as: "Title: [title],
# Author: [author], Pages: [pages]".
# • Create an instance of Book and print its summary.

# class Book:
#     def __init__(self, title, author, pages):
#         self.title = title
#         self.author = author
#         self.pages = pages
#
#     def get_summary(self):
#         print(f"Title : {self.title} , Author: {self.author} , Pages: {self.pages}")
#
# book1 = Book("Seven Wonders","HV Harlow",112)
# book1.get_summary()

# Assignment 3: Rectangle Calculations Create a class named Rectangle.
# • Attributes: length, width.
# • Methods:
# ○ calculate_area() which returns the area (length * width).
# ○ calculate_perimeter() which returns the perimeter (2 * (length +
# width)).
# • Create a Rectangle object, calculate, and print its area and perimeter.

# class Rectangle:
#     def __init__(self, width,length):
#         self.width = width
#         self.length = length
#
#     def calculate_area(self):
#         return self.width * self.length
#
#     def calculate_perimeter(self):
#         return 2*(self.width +self.length)
#
# rect1=Rectangle(10,20)
# rect2=Rectangle(25,55)
# print(rect1.calculate_area())
# print(rect1.calculate_perimeter())
# print(rect2.calculate_area())
# print(rect2.calculate_perimeter())

# Assignment 4: Simple BankAccount Create a class BankAccount.
# • Attributes: account_holder_name, balance (initialize to 0 by default if not
# provided).
# • Methods:
# ○ deposit(amount): Adds the amount to the balance. Print a confirmation.
# ○ withdraw(amount): Subtracts the amount from the balance. Ensure the
# balance does not go below zero. If it would, print an "Insufficient funds"
# message and do not change the balance. Otherwise, print a
# confirmation.
# ○ display_balance(): Prints the current balance.
# • Create an account, perform some deposits and withdrawals, and display the
# balance.
# class BankAccount:
#     def __init__(self, account_holder_name,balance=0):
#         self.account_holder_name = account_holder_name
#         self.balance = balance
#
#     def deposit(self,amount):
#         self.balance += amount
#
#     def withdraw(self,amount):
#         if self.balance <amount:
#             print("Insufficient funds")
#         else:
#             self.balance -= amount
#             print(f"{amount} withdrawn successfully")
#
#     def display_balance(self):
#         print(f"Balance {self.balance}")
#
# ac1=BankAccount(account_holder_name="Arpan",balance=1000)
# ac2=BankAccount(account_holder_name="Manish",balance=1000)
# ac1.display_balance()
# ac2.display_balance()
# ac1.deposit(5000)
# ac1.display_balance()
# ac2.withdraw(1500)
# ac2.display_balance()
# ac2.withdraw(250)
# ac2.display_balance()


# Assignment 5: Student Grades Create a class Student.
# • Attributes: name, grades (this should be a list of numbers, e.g., [85, 90, 78]).
# • Method: calculate_average_grade() that returns the average of the grades in
# the list. If there are no grades, it should return 0.
# • Create a Student object and print their average grade.

# class Student:
#     def __init__(self, name,grades):
#         self.name=name
#         self.grades=grades
#
#     def calculate_average_grade(self):
#         sum=0
#         l=len(self.grades)
#         for i in self.grades:
#             sum+=i
#         if l>0:
#            return sum/l
#         else:
#             return 0
#
# stu1=Student(name="Arpan",grades=[89,99,95,98,89])
# print(f" Average Grade of {stu1.name} is {stu1.calculate_average_grade()}")

# Assignment 6: Enhanced Car Class Modify the Car class from Assignment 1:
# • Use an __init__ method to initialize the make, model, and year attributes
# when an object is created.
# • Implement an __str__ method that returns a string representation of the car,
# for example, "2020 Honda Civic".
# • When you print a Car object, it should now use your __str__ method. Create
# a Car object and print it.
# class Car:
#    def __init__(self, make, model, year):
#         self.make = make
#         self.model =model
#         self.year=year
#
#    def __str__(self):
#          print(self.make, self.model, self.year)
#
# car1=Car("Ford", "Mustang", "2015")
# car2=Car("Ford", "Freestyle", "2016")
# car3=Car("Hyundai", "Tuscon", "2017")
# car1.__str__()
# car2.__str__()
# car3.__str__()

# Assignment 7: Point in 2D Space Create a class Point.
# • It should be initialized with x and y coordinates using __init__.
# • Implement __str__ to return a string like "(x, y)".
# • Add a method distance_from_origin() that calculates and returns its
# Euclidean distance from the origin (0,0). The formula is x2+y2
# . (You can use math.sqrt from the math module).
# • Create a Point object, print it, and print its distance from the origin.

# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#
#     def distance_from_origin(self):
#         return math.sqrt(self.x**2 + self.y**2)
#
#     def __str__(self):
#         return f'({self.x}, {self.y})'
#
# p1=Point(1,4)
# p2=Point(-7,-8)
# print(p1.distance_from_origin())
# print(p1.__str__())
# print(p2.distance_from_origin())
# print(p2.__str__())

# Assignment 8: Enhanced BankAccount with __init__ and __str__ Modify the
# BankAccount class from Assignment 4:
# • Use __init__ to initialize account_holder_name and an initial balance (which
# should default to 0 if no initial balance is provided).
# • Add an __str__ method that returns a string like "Account Holder: [name],
# Balance: $[balance]".
# • Create an account and print the account object to see the __str__ output

# class BankAccount:
#     def __init__(self, account_holder_name,balance=0):
#         self.account_holder_name = account_holder_name
#         self.balance = balance
#
#     def deposit(self,amount):
#         self.balance += amount
#
#     def withdraw(self,amount):
#         if self.balance <amount:
#             print("Insufficient funds")
#         else:
#             self.balance -= amount
#             print(f"{amount} withdrawn successfully")
#
#     def __str__(self):
#         print(f"Account Holder :{self.account_holder_name} ,Balance :${self.balance}")
#
# account1=BankAccount("Arpan",90000000000000)
# account2=BankAccount("ArpanShandilya",22300000000000000)
# account1.withdraw(20000000)
# account2.withdraw(195000)
# account1.deposit(10050002)
# account1.__str__()
# account2.__str__()



