#PYTHON PRACTICE FILE -13-12-2025 -ARPAN SHANDILYA

# class SocialMedia:
#     def __init__(self):
#         print("Social Media Constructor")
#
# class Whatsapp(SocialMedia):
#     def __init__(self):
#         super().__init__()
#         print("Whatsapp Constructor")
#
# class Chats(Whatsapp):
#     def __init__(self):
#         super().__init__()
#         print("Chats Constructor")
#
#
# chat1=Chats()

#-------------------------------------------------------------------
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

#-----------------------------------------------------------------------------------------------

# class India:
#     value = 10
#
#     def show_value(self):
#         print("Inside India method:", self.value)
#
#
# class Noida(India):
#     value = 20
#
#
# noi=Noida()
# print("Direct access:", noi.value)
# noi.show_value()

#--------------------------------------------------------------------
# class Vehicle:
#     def start(self):
#         print("Vehicle: Started")
#
#     def engine_type(self):
#         print("Vehicle Engine Type")
#
#
# class Electric(Vehicle):
#     def start(self):
#         print("Electric: Battey OK")
#         super().start()
#
#     def engine_type(self):
#         print("Electric: Motor")
#         super().engine_type()
#
#
# class Petrol(Vehicle):
#     def start(self):
#         print("Petrol")
#         super().start()
#
#     def engine_type(self):
#         print("Petrol Engine")
#         super().engine_type()
#
#
# class Hybrid(Electric, Petrol):
#     def start(self):
#         print("Hybrid Getting started")
#         super().start()
#         print("Hybrid System Start")
#
#     def engine_type(self):
#         print("Hybrid:Dual Power")
#         super().engine_type()
#
# print(f"MRO: {Hybrid.mro()}")
#
# h1=Hybrid()
# h1.start()
# h1.engine_type()
#
#----------------------------------------------------------
#
# class A:
#     def show(self):
#         print("Show from A")
#
# class B:
#     def show(self):
#         print("Show from B")
#
# class C(A,B):
#     pass
#
# ob1=C()
#
# ob1.show()
#
# print("\nMethod Resolution Order (MRO):")
# print(C.mro())
#
#
#=----------------------------------------------------------

#HYBRID INHERITANCE

# class A:
#     def msg(self):
#         print("A.msg executed")
#
# class B(A):
#     def msg(self):
#         print("B.msg executed")
#         super().msg()
#
# class C(A):
#     def msg(self):
#         print("C.msg executed")
#         super().msg()
#
# class D(B,C):
#     def msg(self):
#         print("D.msg executed")
#         super().msg()
#
# d1=D()
# d1.msg()
# print(f"MRO Order:={D.mro()}")

#------------------------------------------------------------------------

# class Animal:
#     def speak(self):
#         print("Animal sound")
#
# class Dog(Animal):
#     def bark(self):
#         print("Dog barks")
#
# class Bird(Animal):
#     def chirp(self):
#         print("Bird chirps")
#
# class Pet(Dog,Bird):
#     def perform(self):
#         print("Pet performing")
#         self.bark()
#         self.chirp()
#         self.speak()
#
# mypet=Pet()
# mypet.perform()
#
# ===========================================================

# class RootA:
#     def method(self):
#         print("Root A method")
#
# class B(RootA):
#     def method(self):
#         print("B method")
#         super().method()
#
# class C(B):
#     def method(self):
#         print("C method")
#         super().method()
#
# class D(RootA):
#     def method(self):
#         print("D method")
#         super().method()
#
# class E(D):
#     def method(self):
#         print("E method")
#         super().method()
#
# class Child(C, E):
#     def method(self):
#         print("Child method")
#         super().method()
#
# cc=Child()
# cc.method()
# print(f"MRO: {Child.mro()}")
#
# --------------------------------------------------------------------


# class Login:
#     def __init__(self):
#         print("Login")
#
#
# class Admin(Login):
#     def __init__(self):
#         print("Administrator")
#         super().__init__()
#
# class Customer(Login):
#     def __init__(self):
#         print("Customer")
#         super().__init__()
#
# class Portal(Admin, Customer):
#     def __init__(self):
#         print("Portal")
#         super().__init__()
#
# por=Portal()
# print(f"Constructor Order MRO: {Portal.mro()}")

#----------------------------------------------------------

# class A:
#        def msg(self):
#            print("This is class A")
# class B(A):
#        def msg(self):
#            print("This is class B")
# class C(A):
#        def msg(self):
#            print("This is class C")
# class D(B,C):
#       def msg(self):
#           print("This is class  D")
#
# class E(D):
#     def msg(self):
#         print("This is class E")
#
# obj2=E()
# obj2.msg()
# print(E.mro())
#
# MRO/Constructor Chaining
#
# class A:
#     pass
# class B(A):
#     pass
# class C(A,B):
#     def __init__(self):
#         print("HI Arpan")

#----------------------------------------------
#
# class X:
#     val = 1
#
# class Y(X):
#     val = 2
#
# class Z(X):
#     val = 3
#
# class P(Y,Z):
#     pass
#
# print(f"MRO: {P.mro()}")
#
# print(f"P.val: {P.val}")
#
# print(f"P().val: {P().val}")
#
# print(f"super(P, P()).val: {super(P, P()).val}")

#-----------------------------------------------------

# class Root:
#     def method(self):
#         print("1. Root executed")
#
# class Middle(Root):
#     def method(self):
#         print("2. Middle executed")
#
#
# class Top(Middle):
#     def method(self):
#         print("3. Top executed")
#         super().method()
#
# t1=Top()
# t1.method()
#--------------------------------------------------

# class Father:
#     def __init__(self):
#         print("Father init called")
#
#
# class Mother:
#     def __init__(self):
#         print("Mother init called")
#
# class Child(Father, Mother):
#     def __init__(self):
#         print("Child init called")
#
#         super().__init__()
#
# ch=Child()
#--------------------------------------------------------

# class Base:
#     def info(self):
#         return "Base Class Information"
#
#
# class Derived(Base):
#     def info(self):
#         return "Derived Class Information "
#
#     def rev(self):
#         parent_info=super().info()
#         my_info=self.info()
#
#         print(f"Shadowed Parent: {parent_info}")
#         print(f"Current  Child:  {my_info}")
#
# dr=Derived()
# dr.rev()
#--------------------------------------------------------

#PRACTICAL QUESTIONS

# class User:
#     def login(self):
#         print("User logged in.")
#
# class AdminUser(User):
#     def delete_user(self):
#         print("User deleted by Admin.")
#
# print("--- 1. Single Inheritance ---")
# admin1=AdminUser()
# admin1.login()

#------------------------------------------------------------
# class Vehicle:
#     def move(self):
#         print("Vehicle moves.")
#
# class FourWheeler(Vehicle):
#     def check_wheels(self):
#         print("Checking 4 wheels.")
#
# class Car(FourWheeler):
#     def honk(self):
#         print("Car honks.")
#
# c5=Car()
# c5.move()
# c5.check_wheels()
# c5.honk()
#
#
#----------------------------------------------
# class WiFi:
#     def connect_wifi(self):
#         print("Wifi connected")
#
# class Bluetooth:
#     def connect_bt(self):
#         print("Bluetooth connected")
#
# class SmartDevice(WiFi,Bluetooth):
#     def start(self):
#         self.connect_wifi()
#         self.connect_bt()
#
# sd=SmartDevice()
# sd.start()
#
#
#--------------------------------------------
# class Recharge:
#     def add_balance(self):
#         print("Balance Recharged")
#
# class Subscription(Recharge):
#     def activate_plan(self):
#         print("Plan Activated")
#
# class SubscriberUser(Subscription):
#     def manage_account(self):
#         print("Managing User Account:")
#         self.add_balance()
#         self.activate_plan()
#
# u5= SubscriberUser()
# u5.manage_account()
#
#
#---------------------------------------------------------------------
# class BankAccount:
#       pass
# class SavingsAccount(BankAccount):
#       pass
# class PremiumSavingsAccount(SavingsAccount):
#       pass
#
#
# print(f"Inheritance Chain: {PremiumSavingsAccount.mro()}")
#
#
# ---------------------------------------------------------
# class Netflix:
#     def stream(self):
#         print("Streaming on Netflix")
#
# class YouTube:
#     def stream(self):
#         print("Streaming on YouTube")
#
# class OttUser(Netflix, YouTube):
#     pass
#
# ottu=OttUser()
# ottu.stream()
# print(f"MRO: {OttUser.mro()}")

#=------===-------------------------------------


