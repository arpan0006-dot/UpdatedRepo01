#Practice File -16-12-2025 -ARPAN SHANDILYA

#11
# class Student:
#     def __init__(self, name,marks):
#         self.__name = name
#         self.__marks= marks
#
#     @property
#     def name(self):
#         return self.__name
#
#     def set_marks(self,marks):
#         if 0 <= marks <= 500:
#             self.__marks= marks
#         else:
#             self.marks="Marks must be between 0 and 500"
#
#     def get_marks(self, subject):
#         return self.__marks
#
#
#     def display_report(self):
#         print(f"Student: {self.__name}")
#         print(f"Marks: {self.__marks}")
#
#
# student1= Student("Arpan Shandilya", 490)
# print(student1.display_report())
# student1.set_marks(890)
# print(student1.display_report())
#
#------------------------------------------

#12
# class Car:
#     def __init__(self,brand,model,max_speed=200):
#         self.__brand = brand
#         self.__model = model
#         self._speed =0
#         self.__max_speed = max_speed
#
#     @property
#     def speed(self):
#         return self._speed
#
#     def accelerate(self, increment):
#         if increment <=0:
#             print("Acceleration must be positive")
#         new_speed= self._speed+increment
#         if new_speed > self.__max_speed:
#             self._speed = self.__max_speed
#             print(f"Reached maximum speed: {self.__max_speed} km/h")
#         else:
#             self._speed=new_speed
#         print(f"{self.__brand} {self.__model} accelerated to {self._speed} km/h")
#
#     def brake(self,brake):
#         if brake<=0:
#             print("Braking must be positive")
#         self._speed=max(0, self._speed-brake)
#         print(f"Speed After Braking : {self._speed} km/h")
#
#     def display_status(self):
#         print(f"Car: {self.__brand} {self.__model}")
#         print(f"Current Speed: {self._speed} km/h")
#         print(f"Max Speed : {self.__max_speed} km/h")
#
#
# car1= Car("Ferrari", "X7", 220)
# car1.display_status()
# car1.accelerate(50)
# car1.accelerate(80)
# car1.accelerate(100)
# car1.accelerate(240)
# car1.brake(60)
# car1.brake(120)
# car1.brake(40)
#
# ================================================
# from abc import ABC, abstractmethod
# 1
# class Animal(ABC):
#     @abstractmethod
#     def sound(self):
#         pass
#
# class Dog(Animal):
#     def sound(self):
#         return "Bow"
#
# class Cat(Animal):
#     def sound(self):
#         return "Meow"
#
# dog = Dog()
# print(dog.sound())
#
# cat = Cat()
# print(cat.sound())

#-------------------------------------------===
#ABSTRACTION
#---------------------------------------------

#2
# from abc import ABC, abstractmethod
#
#
# class Vehicle(ABC):
#     @abstractmethod
#     def start(self):
#         pass
#
#     def fuel_type(self):  # Concrete method
#         return "Petrol"
#
#
# class Car(Vehicle):
#     def start(self):
#         return "Car engine started"
#
#
# class Bike(Vehicle):
#     def start(self):
#         return "Bike engine started"
#
#
# car = Car()
# print(car.start())
# print(car.fuel_type())
#
# bike = Bike()
# print(bike.start())
# print(bike.fuel_type())


#--------------------------------------

#3
# from abc import ABC, abstractmethod
#
#
# class Payment(ABC):
#     @abstractmethod
#     def process_payment(self):
#         pass
#
#     @abstractmethod
#     def generate_receipt(self):
#         pass
#
#
# class CreditCard(Payment):
#     def process_payment(self):
#         return "Processing credit card payment..."
#
#     def generate_receipt(self):
#         return "Credit card receipt generated"
#
#
# class UPI(Payment):
#     def process_payment(self):
#         return "Processing UPI payment..."
#
#     def generate_receipt(self):
#         return "UPI receipt generated"
#
# cc = CreditCard()
# print(cc.process_payment())
# print(cc.generate_receipt())
#
# upi = UPI()
# print(upi.process_payment())
# print(upi.generate_receipt())

#-------------------------------------

#4
# from abc import ABC, abstractmethod
#
#
# class Person(ABC):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     @abstractmethod
#     def display_info(self):
#         pass
#
#
# class Student(Person):
#     def __init__(self, name, age, roll_no):
#         super().__init__(name, age)
#         self.roll_no = roll_no
#
#     def display_info(self):
#         return f"Name: {self.name}, Age: {self.age}, Roll No: {self.roll_no}"
#
#
# class Teacher(Person):
#     def __init__(self, name, age, emp_id):
#         super().__init__(name, age)
#         self.emp_id = emp_id
#
#     def display_info(self):
#         return f"Name: {self.name}, Age: {self.age}, Employee ID: {self.emp_id}"
#
#
# student = Student("Arpan Shandilya", 27, 1001)
# print(student.display_info())  # Output: Name: Raj, Age: 20, Roll No: 101
#
# teacher = Teacher("Ms. Meera Sharma", 35, 5010)
# print(teacher.display_info())

#--------------------------------------------------------

#5
# from abc import ABC, abstractmethod
#
#
# class Bank(ABC):
#     def __init__(self, name):
#         self.name = name
#
#     @abstractmethod
#     def get_interest_rate(self):
#         pass
#
#     def display_bank_name(self):
#         return f"Bank Name: {self.name}"
#
#     def get_customer_service(self):
#         return "Customer service available 24/7"
#
#
# class ICICI(Bank):
#     def get_interest_rate(self):
#         return "7.5% per annum"
#
#
# class HDFC(Bank):
#     def get_interest_rate(self):
#         return "7.2% per annum"
#
#
# icici= ICICI("ICICI Bank")
# print(icici.display_bank_name())
# print(icici.get_interest_rate())
# print(icici.get_customer_service())
#
# hdfc= HDFC("HDFC Bank")
# print(hdfc.display_bank_name())
# print(hdfc.get_interest_rate())


#-------------------------------------------------
#6

# from abc import ABC, abstractmethod
#
#
# class ATM(ABC):
#     def __init__(self, balance):
#         self.balance = balance
#
#     @abstractmethod
#     def withdraw(self, amount):
#         pass
#
#     @abstractmethod
#     def check_balance(self):
#         pass
#
#
# class MyATM(ATM):
#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             return f"Withdrawn: ₹{amount}. Remaining balance: ₹{self.balance}"
#         else:
#             return "Insufficient balance"
#
#     def check_balance(self):
#         return f"Your current balance is: ₹{self.balance}"
#
#
# atm= MyATM(50000)
# print(atm.check_balance())
# print(atm.withdraw(10000))
# print(atm.check_balance())
# print(atm.withdraw(50000))


#=================================

#7
# from abc import ABC, abstractmethod
# import math
#
#
# class Shape(ABC):
#     @abstractmethod
#     def calculate_area(self):
#         pass
#
#
# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius
#
#     def calculate_area(self):
#         return math.pi * self.radius ** 2
#
#
# class Rectangle(Shape):
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width
#
#     def calculate_area(self):
#         return self.length * self.width
#
#
# class Triangle(Shape):
#     def __init__(self, base, height):
#         self.base = base
#         self.height = height
#
#     def calculate_area(self):
#         return 0.5 * self.base * self.height
#
# circle= Circle(6)
# print(f"Circle area: {circle.calculate_area():.2f}")
#
# rectangle= Rectangle(10, 50)
# print(f"Rectangle area: {rectangle.calculate_area()}")
#
# triangle= Triangle(10, 8)
# print(f"Triangle area: {triangle.calculate_area()}")


#===========================================

#8
# from abc import ABC, abstractmethod
#
#
# class Employee(ABC):
#     def __init__(self,name,base_salary):
#         self.name = name
#         self.base_salary = base_salary
#
#     @abstractmethod
#     def calculate_salary(self):
#         pass
#
#
# class Manager(Employee):
#     def __init__(self, name, base_salary,bonus_percentage):
#         super().__init__(name, base_salary)
#         self.bonus_percentage = bonus_percentage
#
#     def calculate_salary(self):
#         bonus = self.base_salary * (self.bonus_percentage / 100)
#         return self.base_salary + bonus
#
#
# class Developer(Employee):
#     def __init__(self, name, base_salary,overtime_hours):
#         super().__init__(name, base_salary)
#         self.overtime_hours = overtime_hours
#
#     def calculate_salary(self):
#         overtime_pay=self.overtime_hours * 500
#         return self.base_salary + overtime_pay
#
#
# class Intern(Employee):
#     def calculate_salary(self):
#         return self.base_salary
#
#
# manager=Manager("Arpan Shandilya", 10000000, 20)
# print(f"{manager.name}'s salary: ₹{manager.calculate_salary()}")
# developer = Developer("Rahul", 800000, 10)
# print(f"{developer.name}'s salary: ₹{developer.calculate_salary()}")
# intern = Intern("Kaushal", 200000)
# print(f"{intern.name}'s salary: ₹{intern.calculate_salary()}")

#---------------------------------------------

#9
# from abc import ABC, abstractmethod
#
#
# class LibraryMember(ABC):
#     def __init__(self, member_id, name):
#         self.member_id = member_id
#         self.name = name
#         self.books_borrowed =[]
#
#     @abstractmethod
#     def calculate_fine(self, days_late):
#         pass
#
#     def borrow_book(self, book_name):
#         self.books_borrowed.append(book_name)
#         return f"{self.name} borrowed '{book_name}'"
#
#     def return_book(self, book_name):
#         if book_name in self.books_borrowed:
#             self.books_borrowed.remove(book_name)
#             return f"{self.name} returned '{book_name}'"
#         else:
#             return f"{self.name} not borrowed '{book_name}'"
#
#     def display_member_info(self):
#         return f"Member ID: {self.member_id}, Name: {self.name}, Books Borrowed: {len(self.books_borrowed)}"
#
#
# class Student(LibraryMember):
#     def calculate_fine(self, days_late):
#         return days_late*5
#
#
# class Faculty(LibraryMember):
#     def calculate_fine(self, days_late):
#         return days_late*2
#
# student=Student(6001, "Vishnu")
# print(student.borrow_book("Python Selenium"))
# print(student.display_member_info())
# print(f"Fine for 5 days late: ₹{student.calculate_fine(5)}")
# faculty= Faculty(501012, "Nisarga Mam")
# print(faculty.borrow_book("Advanced Python Programming"))
# print(f"Fine for 5 days late: ₹{faculty.calculate_fine(5)}")


#--------------------------------------------------------