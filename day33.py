#PRACTICE FILE -23-12-2025 -ARPAN SHANDILYA

# def hello():
#     print("Today's date is 23-12-2025")
#
#
# hello()
#
#
# class Vehicle:
#     def __init__(self, make, model):
#         self.make = make
#         self.model = model
#
#     def speed(self):
#         print("Speed of Vehicle Class")
#
#     def show(self):
#         print(f"Make={self.make} \n  Model={self.model}")
#
#
# class Bike(Vehicle):
#     def speed(self):
#         print("Speed of Bike Class")
#
#
# class Truck(Vehicle):
#     def speed(self):
#         print("Speed of Truck Class")

# class Car(Vehicle):
#     def speed(self):
#         print("Speed of car class")
#
#
# c = Car("Maruti","DZIRE")
# c.speed()
# t = Truck("Eicher","CLS")
# t.speed()
# v = Vehicle("Vehicle","Vehicle")
# v.speed()
# t.show()
# v.show()

#--------------------------

# Design a Student Management System with: Student class (id, name, marks) Functions to: Add student Display all students Find topper

# class Student:
#
#     def __init__(self, studid, name, marks):
#         self.studid = studid
#         self.marks = marks
#         self.name = name
#
#
# class Child(Student):
#     def __init__(self):
#         student_data = []
#
#     def add_student(self, studid, name, marks):
#         stud = Student(studid, name, marks)
#         student_data.append(stud)
#
#     def display_all(self):
#         for i in student_data:
#             print(f"Student Details : Name={i.name} \n ID={i.studid} \n Marks={i.marks}")
#
#     def topper(self):
#         topper = self.student_data[0]
#         for i in student_data:
#             if i.marks > topper.marks:
#                 topper = i.marks
#         print(f"Marks of topper {self.marks}")
#
#
# stu1 = Student("001", "Arpan", "495")
# stu2 = Child()
# stu2.display_all()
# stu2.topper()
# stu2.add_student("002", "Vishnu", "499")


#-------------------------------------

# class BankAccount:
#     def __init__(self, account_no, account_name, account_balance):
#         self.account_no = account_no
#         self.account_name = account_name
#         self.account_balance = account_balance
#
#     def deposit(self, amount):
#         self.account_balance += amount
#         print(f"{self.account_name}'s balance is :{self.account_balance} after depositing : {amount}")
#
#     def withdraw(self, amount):
#         if amount > self.account_balance:
#             print(f"Balance is insufficient by :{amount- self.account_balance}")
#         else:
#             self.account_balance -= amount
#             print(f"{self.account_name}'s balance is :{self.account_balance} after withdrawing : {amount}")
#
#     def show_details(self):
#         print(f"Account Number={self.account_no} \n Account Name :{self.account_name} \n Balance :{self.account_balance}")
#
# class Bank(BankAccount):
#     def __init__(self,account_no,account_name,account_balance):
#         super().__init__(account_no,account_balance,account_name)
#         self.accounts=[]
#
#     def list_all(self):
#         for i in self.accounts:
#             BankAccount.show_details(self)
# /
#     def add_account(self,account_no,account_name,account_balance):
#         self.accounts.append(BankAccount(account_no,account_name,account_balance))
#
# c1=Bank("100004","Pradnya",6500000)
# c2=Bank("100005","Rahul",500000)
# c3=Bank("100006","Saloni",900000)
# c1.add_account(account_no="100001",account_name="Arpan Shandilya",account_balance=10000000)
# c2.add_account("100002","Vishnu",260000)
# c3.add_account(account_no="100003",account_name="Kaushal",account_balance=2000000)
# c1.show_details()
# c1.deposit(amount=1000010)
# c1.withdraw(amount=99996)
# c4=Bank("100007","Gladish",200000)
# c4.show_details()
# c4.deposit(amount=100001)
# c4.withdraw(amount=9000)
# Bank.list_all()
