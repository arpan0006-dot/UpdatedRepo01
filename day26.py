# PRACTICE FILE -15-12-2025- ARPAN SHANDILYA

# class Temperature:
#     def __init__(self, celsius):
#         self._celsius = celsius
#
#     @property
#     def celsius(self):
#         return self._celsius
#
#     @celsius.setter
#     def celsius(self, value):
#         self._celsius = value
#
#
# class ExtendedTemperature(Temperature):
#     @property
#     def celsius(self):
#         return f"{self._celsius}°C"
#
# temp1 = Temperature(25)
# print(f"Celsius: {temp1.celsius}")
#
# temp2 = ExtendedTemperature(25)
# print(f"Celsius (extended): {temp2.celsius}")
#
# temp1.celsius = 30
# print(f"Updated Celsius: {temp1.celsius}")
#
#

# ------------------------------------------------------------------------

#1
# class Student:
#     def __init__(self, name, age,mark):
#         self.__name = name
#         self.__age = age
#         self.__mark = mark
#
#     def get_name(self):
#         return self.__name
#
#     def get_age(self):
#         return self.__age
#
#     def get_mark(self):
#         return self.__mark
#
#     def set_name(self, name):
#             self.__name = name
#
#
#     def set_age(self, age):
#             self.__age = age
#
#     def set_mark(self,mark):
#             self.__mark= mark
#
#
# student=Student("Arpan Shandilya", 27, 95)
# print(f"Name: {student.get_name()}")
# print(f"Age: {student.get_age()}")
# print(f"Mark: {student.get_mark()}")
# student.set_mark(99)
# print(f"Updated mark: {student.get_mark()}")
# student.set_name("Manish")
# print(f"Updated name: {student.get_name()}")
# student.set_age(22)
# print(f"Updated age: {student.get_age()}")

#----------------------------------------------------------------

#2
# class BankAccount:
#     def __init__(self, account_number, balance):
#         self.__account_number = account_number
#         self.__balance = balance
#
#     def display_balance(self):
#         return f"Account {self.__account_number}: Balance = Rs{self.__balance}"
#
#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance=self.__balance+amount
#             return f"Deposited Rs{amount}. New balance: Rs{self.__balance}"
#         return "Invalid amount"
#
#     def withdraw(self, amount):
#         if 0 <amount <= self.__balance:
#             self.__balance-=amount
#             return f"Withdrew Rs{amount}. New balance: Rupees{self.__balance}"
#         else:
#             return "Invalid amount"
#
# account=BankAccount("ARPA6600225781", 5000000000)
# print(account.display_balance())
# print(account.deposit(1000))
# print(account.withdraw(50000))

# print(account.__balance)  # Cannot access directly

#------------------------------------------------------------------------

#3

# class Vehicle:
#     def __init__(self, make, model, year):
#         self.__make = make
#         self.__model = model
#         self.__year=year
#
#     def make(self):
#         return self.__make
#
#     def model(self):
#         return self.__model
#
#     def year(self):
#         return self.__year
#
#
#     def set_make(self,make):
#         self.__make = make
#
#     def set_model(self,model):
#         self.__model = model
#
#     def set_year(self,year):
#         self.__year = year
#
#     def getVehicle(self):
#         return(f"Make={self.__make}, Model={self.__model}, Year={self.__year}")
#
# car=Vehicle("Ford", "Mustang", "2015")
# print(car.getVehicle())
# car.set_make("Maruti")
# print(car.getVehicle())
#

#
#--------------------------------------------------------------

#4
# import math
#
#
# class Circle:
#     def __init__(self, radius):
#         self.__radius = radius
#
#     @property
#     def radius(self):
#         return self.__radius
#
#     @radius.setter
#     def radius(self, value):
#             self.__radius = value
#
#
#     @property
#     def area(self):
#         return math.pi * self.__radius ** 2
#
#     @property
#     def circum(self):
#         return 2*math.pi *self.__radius
#
#
# circle=Circle(5)
# print(f"Radius: {circle.radius}")
# print(f"Area: {circle.area:.2f}")
# print(f"Circumference : {circle.circum:.2f}")
#
# circle.radius = 7
# print(f"Updated Area: {circle.area:.2f}")
#
# circle.area = 100  # error


#----------------------------------------------------


#5
# class BankAccount:
#     def __init__(self, account_no, account_name, account_balance):
#         self.account_no = account_no
#         self.account_name = account_name
#         self.__account_balance = account_balance
#
#     def __init__(self, account_no, account_name, account_balance):
#         self.account_no = account_no
#         self.account_name = account_name
#         self.__account_balance = account_balance
#
#     def deposit(self, amount):
#         self.__account_balance+=amount
#
#
#
#     def get_name(self):
#         return self.account_name
#
#     def get_balance(self):
#         return self.__account_balance
#
#     def __get_account_no(self):
#         return self.account_no
#
#
#     def withdraw(self,amount):
#         self.__account_balance-=amount
#
#     def __str__(self):
#         print(f"Account Name:{self.account_name} \n Account No:{self.account_no} \n Account Balance:{self.__account_balance}" )
#
# account=BankAccount(account_no="60000000014225", account_name="Arpan Shandilya", account_balance=1000000000000000000)
# account.__str__()
# account.deposit(99000009)
# print(account.get_balance())
# print(account.get_name())
# print(account.get_balance())


#---------------------------------------------------------------------

#6
# class Vehicle:
#     def __init__(self, brand,model, year):
#         self._brand = brand
#         self._model = model
#         self._year = year
#
#     def _display_info(self):
#         return f"{self._brand} {self._model} ({self._year})"
#
#     def get_info(self):
#         return self._display_info()
#
#
# class Car(Vehicle):
#     def __init__(self, brand, model, year, doors):
#         super().__init__(brand, model, year)
#         self._doors = doors
#
#     def display_full_info(self):
#         return f"{self._display_info()} - {self._doors} doors"
#
#     def get_brand(self):
#         return self._brand
#
# class ElectricCar(Car):
#     def __init__(self, brand, model, year, doors, battery_capacity):
#         super().__init__(brand, model, year, doors)
#         self.__battery_capacity = battery_capacity
#
#     def display_electric_info(self):
#         return f"{self._display_info()} \n {self._doors} doors \n Battery: {self.__battery_capacity}kWh"
#     def get_battery_capacity(self):
#         return self.__battery_capacity
#
# car = Car("Toyota", "Camry", 2023, 4)
# print(car.display_full_info())
# print(f"Brand: {car.get_brand()}")
#
# car1=ElectricCar("Tesla", "Model 3", 2024, 4, 110)
# print(car1.display_electric_info())
# print(f"Electric car brand : {car1._brand}")
#
# print(car1.__battery_capacity) #Cannot  be accesesed directly
# print(car1.get_battery_capacity())


#--------------------------------------------------

#7
# class Company:
#     __total_employees=0
#     __company_name ="Q Spiders Bangalore"
#
#     def __init__(self, employee_name, salary):
#         self.employee_name = employee_name
#         self.salary = salary
#         Company.__total_employees += 1
#
#     @classmethod
#     def get_total_employees(cls):
#         return cls.__total_employees
#
#     @classmethod
#     def get_company_name(cls):
#         return cls.__company_name
#
#     @classmethod
#     def set_company_name(cls, name):
#         cls.__company_name = name
#
#
#     def display_info(self):
#         return f"{self.employee_name} >>> Salary: Rs{self.salary} >>> Company : {Company.get_company_name()}"
#
#
# emp1=Company("Arpan Shandilya", 750000)
# emp2 = Company("Saloni", 650000)
# emp3 = Company("Vishnu",9510000)
# print(f"Total Employees: {Company.get_total_employees()}")
# print(f"Company Name: {Company.get_company_name()}")
# print(emp1.display_info())
# print(emp2.display_info())
# print(emp3.display_info())
#
# Company.set_company_name("Tek Pyramid Noida")
# print(f"Updated Company Name: {Company.get_company_name()}")
# print(emp1.display_info())
# print(emp2.display_info())
# print(emp3.display_info())
# print(Company.__total_employees) #cannot access directly

#------------------------------------------------------------------------------

#8
# class BankAccount:
#     def __init__(self, account_number, balance):
#         self.__account_number = account_number
#         self.__balance = balance
#
#     def display_info(self):
#         print(f"Account: {self.__account_number}, Balance: ${self.__balance}")
#
# account=BankAccount("ACC123456800001", 5000000)
# account.display_info()
# print("Accessing via name mangling:")
# print(f"Account Number: {account._BankAccount__account_number}")
# print(f"Balance: {account._BankAccount__balance}")
#

#-------------------------------------------

#9

# class User:
#     def __init__(self, name, age, email):
#         self.__name = name
#         self.__age = age
#         self.__email = email
#
#     @property
#     def name(self):
#         return self.__name
#
#     @name.setter
#     def name(self, value):
#         if isinstance(value, str) and len(value)>0:
#             self.__name = value
#         else:
#             self.__name="Name must be a non-empty string"
#
#     @property
#     def age(self):
#         return self.__age
#
#     @age.setter
#     def age(self, value):
#         if isinstance(value, int) and 0 < value < 120:
#             self.__age = value
#         else:
#             self.__age= "Age must be between 1 and 119"
#
#     @property
#     def email(self):
#         return self.__email
#
#     @email.setter
#     def email(self, value):
#         if "@" in value and "." in value:
#             self.__email = value
#         else:
#             self.__email="Email must be a valid email address"
#
#     def display(self):
#             print(f"Name: {self.__name}, Age: {self.__age}, Email: {self.__email}")
#
# user=User("JOhn Abraham", 55, "john@bollywood.com")
# user.display()
#
# user.age =30
# print(f"Updated age: {user.age}")
# user.email="john@bollywood"
# print(f"Updated email: {user.email}")
# user.age=150
# print(f"Updated age: {user.age}")
#
#
#=================================================================

#10
# class Product:
#     def __init__(self,product_id,price):
#         self.__product_id = product_id
#         self.__price = price
#
#     @property
#     def product_id(self):
#         return self.__product_id
#
#     @property
#     def price(self):
#         return self.__price
#
#     @price.setter
#     def price(self, value):
#             self.__price = value
#
#
# product=Product("PR00001", 26.89)
# product1=Product("PR00002", 06.11)
# print(f"Product ID: {product.product_id}")
# print(f"Price :Rs{product.price}")
# product.price = 79.90
# print(f"Updated Price: Rs{product.price}")
# print(f"Product ID: {product1.product_id}")
# print(f"Price :Rs{product1.price}")
# product1.price = 10.90
# print(f"Updated Price: Rs{product1.price}")


#--------------------------------------------------------------

#11
