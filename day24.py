#PRACTICE FILE -12-12-2025 -ARPAN SHANDILYA

# def calculate(func):
#     def inner(*z,**k):
#         a,o,b=func(*z,**k)
#         r=0
#         if o=="+":
#             r=a+b
#         elif o=="-":
#              r=a-b
#         elif o=="*":
#              r=a*b
#         elif o=="/" and b!=0:
#              r=a/b
#         elif o=="^":
#              r=a**b
#         elif o=="%":
#              r=r%b
#         else:
#             print("error")
#         print(f"{a} {o} {b} = {r}")
#         print("THANK YOU")
#     return inner
#
# @calculate
# def collect():
#     a=input("Enter a number :")
#     o=input("Enter operator (+,-,/,*,%,^) :")
#     b=input("Enter another number :")
#     return a,o,b
#
# collect()
# collect()
#
# class Calculator:
#     def __init__(self,a,b):
#         self.a = a
#         self.b = b
#     def wel(self):
#         print("Welcome to Calculator")
#
#
#
#
# class Add(Calculator):
#     def __init__(self,a,b):
#         Calculator.__init__(self,a,b)
#         self.result =0
#
#     def add(self):
#         super().wel()
#         result=self.a+self.b
#         return result
#
# class Multiply(Calculator):
#     def __init__(self,a,b):
#         super().__init__(a,b)
#
#
#
#     def mul(self):
#         super().wel()
#         result=self.a*self.b
#         return result
#
# class Substraction(Calculator):
#     def __init__(self,a,b):
#         super().__init__(a,b)
#
#
#
#     def sub(self):
#         super().wel()
#         result=self.a-self.b
#         return result
#
# class Division(Calculator):
#     def __init__(self,a,b):
#         super().__init__(a,b)
#
#
#
#     def div(self):
#         super().wel()  #calling method from parent class
#         result=self.a/self.b
#         return result
#
#
# c1=Multiply(12,12)
# print(c1.mul())
# c2=Substraction(122,12)
# print(c2.sub())
# c3=Add(12,12)
# print(c3.add())
# c4=Division(48,12)
# print(c4.div())

# class Instagram:
#     def __init__(self,version):
#         self.version = version
#     def detail3(self):
#         print("Instagram Version:",self.version)
#
#
# class Facebook:
#     def __init__(self,release):
#         self.release = release
#     def detail2(self):
#         print("Facebook Release:",self.release)
#
# class Twitter:
#     def __init__(self,model):
#         self.model =model
#     def detail1(self):
#         print("Twitter model:",self.model)
#
# class SocialMedia(Twitter,Facebook,Instagram):
#       def all(self):
#           print("Social Media")
#
# sm=SocialMedia("Magnum")
# sm.all()
# sm.detail1()
# sm.detail2()
# sm.detail3()
#
#
#SINGLE INHERITANCE
# class Parent:
#     def display(self):
#         print("This is display METHOD from Parent")
#
# class Child(Parent):
#     def show(self):
#         print("This is show METHOD from Child")
#
# c = Child()
# c.display()
# c.show()

# class Parent:
#     x = 10
#
# class Child(Parent):
#     def change(self):
#         print("Parent x:", Parent.x)
#         print("Child x:", self.x*2)
#
# c =Child()
# c.change()
# print("Parent x after change:", Parent.x)

# class Employee:
#     def employee_details(self,name,emp_id):
#         print("Employee Name:",name)
#         print("Employee ID:",emp_id)
#
# class Manager(Employee):
#     def manager_role(self,department):
#         print("Manager Department:",department)
#
# m = Manager()
# m.employee_details("ARPAN", 101)
# m.manager_role("QA Engineer")


# class Animal:
#     def eat(self):
#         print("Animal is eating")
#
# class Lion(Animal):
#     def roar(self):
#         print("Lion is roaring")
# class Cat(Animal):
#     def meow(self):
#         print("Cat is meowing")
#
# l=Lion()
# l.eat()
# l.roar()
# c=Cat()
# c.meow()
# c.eat()
#

# class Calculator:
#     def add(self, a, b):
#         return a + b
#
# class SciCalculator(Calculator):
#     def square(self, n):
#         return n * n
#
# s = SciCalculator()
# print("Addition:", s.add(5,7))
# print("Square:", s.square(9))

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def display_person(self):
#         print("Name:",self.name)
#         print("Age:",self.age)
#
# class Student(Person):
#     def __init__(self, name, age, roll_no):
#         super().__init__(name, age)
#         self.roll_no = roll_no
#
#     def display_student(self):
#         self.display_person()
#         print("Roll No:", self.roll_no)
#
# s =Student("Arpan Shandilya", 27, 1)
# s.display_student()

#   MULTILEVEL INHERITANCE

# class GrandParent:
#     def gparent(self):
#         print("This is GrandParent method")
#
# class Parent(GrandParent):
#     def parent(self):
#         print("This is Parent method")
#
# class Child(Parent):
#     def child(self):
#         print("This is Child method")
#
# c=Child()
# c.gparent()
# c.parent()
# c.child()
#

# class Vehicle:
#     def vehicle_type(self):
#         print("Type: Vehicle")
#
# class Car(Vehicle):
#     def car_type(self):
#         print("Type: Car")
#
# class ElectricCar(Car):
#     def ev_type(self):
#         print("Type: ElectricCar")
#
# ec1=ElectricCar()
# ec1.vehicle_type()
# ec1.car_type()
# ec1.ev_type()

# class A:
#     def show(self):
#         print("Letter: A for Apple")
#
# class B(A):
#     def show(self):
#         super().show()
#         print("Letter: B for Ball")
#
# class C(B):
#     def show(self):
#         super().show()
#         print("Letter: C for Cat")
#
#
# c=C()
# c.show()


# class Electronics:
#     category = "Electronics"
#
#
# class Computer(Electronics):
#     category = "Computer"
#
#
# class Laptop(Computer):
#     category = "Laptop"
#
#     def display_cate(self):
#         print("Laptop category:", self.category)
#         print("Computer category:", Computer.category)
#         print("Electronics category:", Electronics.category)
#
#
# Using Laptop object
# l=Laptop()
# l.display_cate()

# class A:
#     x = 5
#
# class B(A):
#     x = 10
#
# class C(B):
#     def display(self):
#         print("C class from B:", self.x)
#         print("B class :", B.x)
#         print("A class :", A.x)
#
# c=C()
# c.display()
# a=A()
# print(a.x)

#MULTIPLE INHERITANCE QUESTIONS

# class YouTube:
#     def youtube_features(self):
#         print("YouTube Features: Streaming,Music,Subscriptions")
#
# class Netflix:
#     def netflix_features(self):
#         print("Netflix Features: Series,Movies,Originals")
#
# class OttUser(YouTube, Netflix):
#     def user_info(self):
#         print("This is an OTT User")
#
#
# user=OttUser()
# user.user_info()
# user.youtube_features()
# user.netflix_features()
#
#


# class A:
#     def info(self):
#         print("This is A's info()")
#
# class B:
#     def info(self):
#         print("This is B's info()")
#
# class C(A, B):
#     print("This is class C")
#
#
# print("mro:", C.__mro__)
# print()
#
#
# c=C()
# c.info()
# b=B()
# b.info()




# class DebitCard:
#     def debit_card_method(self):
#         print("Payment via Debit Card")
#
# class UPI:
#     def upi_method(self):
#         print("Payment via UPI")
#
# class Payment(DebitCard, UPI):
#     def payment_info(self):
#         print("Hello your Payment Processing")
#
#
# p=Payment()
# p.payment_info()
# p.debit_card_method()
# p.upi_method()
#



# class Camera:
#     def camera_features(self):
#         print("Camera: 12MP, 4K recording,Night Mode")
#
# class Phone:
#     def phone_features(self):
#         print("Phone: Calling,SMS,5G connectivity")
#
# class SmartPhone(Camera, Phone):
#     def smart_features(self):
#         print("SmartPhone: AI processing,Face recognition")
#
#
# sp1=SmartPhone()
# sp1.smart_features()
# sp1.camera_features()
# sp1.phone_features()






# class Parent1:
#     def greet(self):
#         print("Greetings from Parent1 Class")
#
# class Parent2:
#     def greet(self):
#         print("Greetings from Parent2 Class")
#
# class Child1(Parent1,Parent2):
#     def greet(self):
#         print("Greetings from Child")
#         Parent1.greet(self)
#         Parent2.greet(self)
#
# c6=Child1()
# c6.greet()


# class ParentA:
#     def __init__(self, name):
#         self.name=name
#         print(f"ParentA name: {self.name}")
#
#
# class ParentB:
#     def __init__(self, age):
#         self.age=age
#         print(f"ParentB  age: {self.age}")
#
#
# class Child(ParentA,ParentB):
#     def __init__(self,name,age,city):
#         ParentA.__init__(self,name)
#         ParentB.__init__(self,age)
#         self.city=city
#         print(f"Child city: {self.city}")
#
#
#     def display_info(self):
#         print(f"Name: {self.name}, Age: {self.age}, City: {self.city}")
#
#
#
# c = Child("ARPAN SHANDILYA", 27, "OSLO")
# c.display_info()


# class Parent11:
#     def __init__(self,name):
#         self.name=name
#         print(f"Parent1: {self.name}")
#
#
# class Parent12:
#     def __init__(self,age):
#         self.age=age
#         print(f"Parent2: {self.age}")
#
#
# class Children(Parent11,Parent12):
#     def __init__(self,name,age,city):
#         super().__init__(name)
#         self.age=age
#         self.city=city
#         print(f"Child : {self.city}")
#
#     def display_info(self):
#          print(f"Name: {self.name}, Age : {self.age}, City: {self.city}")
#
#
# c9 =Children("AMARENDRA Bahubali", 35, "Kunthal")
# c9.display_info()
# print("MRO>>", Children.__mro__)


#HIERARCHICAL INHERITANCE

# class Teacher:
#     def __init__(self, name):
#         self.name = name
#
#     def teach(self):
#         print(f"{self.name} is teaching")
#
#
# class MathTeacher(Teacher):
#     def teach_math(self):
#         print(f"{self.name} is teaching Mathematics")
#
#
# class ScienceTeacher(Teacher):
#     def teach_science(self):
#         print(f"{self.name} is teaching Science")
#
#
#
# print("My Maths Teacher")
# math=MathTeacher("BhallalDev")
# math.teach()
# math.teach_math()
#
# print("My Science Teacher")
# sci1=ScienceTeacher("Katappa")
# sci1.teach()
# sci1.teach_science()
#


# class School:
#     def __init__(self, school_name):
#         self.school_name = school_name
#
#     def school_info(self):
#         print(f"School Name: {self.school_name}")
#
#
# class Teacher(School):
#     def __init__(self, school_name, teacher_name):
#         super().__init__(school_name)
#         self.teacher_name = teacher_name
#
#     def teach(self):
#         self.school_info()
#         print(f"Teacher: {self.teacher_name} is teaching")
#
#
# class Student(School):
#     def __init__(self, school_name, student_name):
#         School.__init__(school_name)
#         self.student_name=student_name
#
#     def study(self):
#         self.school_info()
#         print(f"Student: {self.student_name} is studying")
#
#
# teacher1=Teacher("Noida Public School","Moses Sir")
# teacher1.teach()
#
# student1=Student("Delhi Public School", "Arjun Rampal")
# student1.study()
#


# class BankAccount:
#     def __init__(self,account_number,balance):
#         self.account_number = account_number
#         self.balance=balance
#
#     def deposit(self,amount):
#         self.balance+= amount
#         print(f"Deposited: Rs{amount}. New balance: Rs{self.balance}")
#
#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             print(f"Withdrawn: Rs{amount}. New balance: Rs{self.balance}")
#         else:
#             print("Insufficient funds")
#
#
# class SavingsAccount(BankAccount):
#     def __init__(self,account_no,balance,rate):
#         super().__init__(account_no,balance)
#         self.interest_rate=rate
#
#     def add_interest(self):
#         interest=self.balance*(self.interest_rate/100)
#         self.balance+=interest
#         print(f"Interest added: Rs {interest}. New balance: Rs{self.balance}")
#
#
# class CurrentAccount(BankAccount):
#     def __init__(self,account_no,balance):
#         super().__init__(account_no,balance)
#
#     def withdraw(self, amount):
#         if amount<=(self.balance):
#             self.balance-=amount
#             print(f"Withdrawn: Rs {amount}. New balance: RS{self.balance}")
#         else:
#             print("Insufficient funds in Account")
#
#
#
# savings=SavingsAccount("24500010", 5000000000, 10)
# savings.deposit(200001)
# savings.withdraw(100000)
# savings.add_interest()
#
# current=CurrentAccount("24500001", 10000000000)
# current.withdraw(12000)
# current.withdraw(8000)
# current.withdraw(500000)
#
#
#


# class Vehicle:
#     def __init__(self, brand, model):
#         self.brand=brand
#         self.model=model
#
#     def start(self):
#           print(f"{self.brand} {self.model} is starting")
#     def stop(self):
#           print(f"{self.brand} {self.model} has stopped")
#
#
# class Car(Vehicle):
#     def __init__(self, brand, model, doors):
#         super().__init__(brand, model)
#         self.doors=doors
#
#     def start(self):
#         super().start()
#         print(f"Car doors: {self.doors}")
#         print("Car engine is ready to accelerate")
#     def stop(self)
#          super().stop()
#          print("car has Stopped")
#
# class Bike(Vehicle):
#     def __init__(self, brand, model, bike_type):
#         super().__init__(brand, model)
#         self.bike_type = bike_type
#
#     def start(self):
#         super().start()
#         print(f"Bike type: {self.bike_type}")
#         print("Bike engine is revving")
    # def stop(self)
      #     super().stop()
      #     print("Bike has been stopped")
#
# car1=Car("Rolls Royce","Ghost",5)
# car1.start()
# car2=Car("BMW","X7",4)
# car2.start()
#
# bk=Bike("Harley-Davidson", "Street 750", "Cruiser")
# bk.start()
# bk.stop()


#HYBRID INHERITANCE

# class A:
#     def methoda(self):
#         print("This is A")
#
# class B(A):
#     def methodb(self):
#         print("This is B")
#         super().methoda()
# class C(B):
#     def methodc(self):
#         print("This is C")
#         super().methoda()
# class D(A):
#     def methodd(self):
#         print("This is D")
#         super().methoda()
# class E(D):
#     def methode(self):
#         print("This is E")
#         super().methodd()
#
# e=E()
# e.methode()
# e.methoda()
# b=B()
# b.methoda()

# class A:
#     def show(self):
#         print("This is method show of class A")
#
# class B:
#     def show(self):
#         print("This is method show of class B")
# class C(A,B):
#     pass
#
# cc=C()
# cc.show()

