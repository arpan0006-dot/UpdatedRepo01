#PRACTICE FILE -11-12-2025 -ARPAN SHANDILYA
#3
# class Student:
#     school="Noida International"
#     max1=100
#     def __init__(self,name,age,*marks):
#         self.name=name
#         self.age=age
#         self.marks=marks
#
#
#
#     def percentage(self):
#             l=len(str(self.marks))
#             mt=Student.max1*l
#             tot=Student.calculate(self)
#             per=(tot/mt)*100
#             return per
#
#
#     def calculate(self):
#         sum1 = 0
#         for mark in self.marks:
#             sum1 += mark
#         return sum1
#
#     def display(self):
#         print(f" Student Name={self.name} \n Age={self.age} \n Marks={self.marks} \n Sum of Marks ={Student.calculate(self)},\n Percentage= {Student.percentage(self)}")
#
# stud1=Student("Arpan Shandilya",27,98,99,89,96,88)
# stud1.display()
#
#4
# import time
# class Timer:
#     def __init__(self):
#         self.start_time=None
#         self.end_time=None
#
#     def start(self):
#         self.start_time=time.time()
#
#     def stop(self):
#         self.end_time=time.time()
#
#     def get_time(self):
#         if self.start_time is None or self.end_time is None:
#             return 0
#         else:
#             return self.end_time-self.start_time
#     def diff_time(self):
#             Timer.start(self)
#             Timer.add(1,2,9,8,77,88,99)
#             Timer.stop(self)
#             return Timer.get_time(self)
#
#
#     def add(*a):
#         s=0
#         for i in a:
#             s+=i
#         return s

#5
# class Car:
#     def __init__(self, brand):
#         self.brand = brand
#         self.current_speed = 0
#         self.is_started = False
#
#     def start(self):
#         if not self.is_started:
#             self.is_started = True
#             print(f"{self.brand} car started.")
#         else:
#             print(f"{self.brand} car is already STARTED.")
#
#     def stop(self):
#         if self.is_started:
#             self.is_started = False
#             self.current_speed = 0
#             print(f"{self.brand} car STOPPED.")
#         else:
#             print(f"{self.brand} car has already STOPPED.")
#
#     def accelerate(self,amount):
#         if self.is_started:
#             self.current_speed += amount
#         else:
#             print("Start the car before accelerating.")
#
#     def display_speed(self):
#         print(f"Current speed of {self.brand} car is {self.current_speed} km/h.")
#
#
# c1=Car("Maruti")
# c1.start()
# c1.accelerate(40)
# c1.display_speed()
# c1.accelerate(120)
# c1.display_speed()
# c1.stop()
# c1.display_speed()

#6
# class Item:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
#
# class ShoppingCart(Item):
#     iteml=[]
#     def __init__(self, name, price):
#         super().__init__(name, price)
#         print(f"Added Product {self.name} with price:Rs {self.price}")
#
#
#     def removeItem(self,item):
#         if item in self.iteml:
#             self.iteml.remove(item)
#             print(f"{item} removed from shopping cart.")
#         else:
#             print(f"Item {item} not in shopping cart")
#
#     def totalprice():
#         totalprice=0
#         for i in ShoppingCart.iteml:
#             totalprice=totalprice+i
#         print(f"Total Price: {totalprice}")
#
#

#
# p1=ShoppingCart("Bread",100)
# p2=ShoppingCart("Milk",200)
# p1.removeItem("Bread")
# ShoppingCart.totalprice()
#

#9
# class CounterClass:
#     count=0
#
#     def __init__(self):
#         CounterClass.count += 1
#
#     @classmethod
#     def get_object_count(cls):
#         return cls.count
#
# a1=CounterClass()
# b1=CounterClass()
# c1=CounterClass()
# a2=CounterClass()
# b2=CounterClass()
# c2=CounterClass()
#
# print(f"Number of CounterClass objects created: {CounterClass.get_object_count()}")
# a3=CounterClass()
# b3=CounterClass()
# c3=CounterClass()
# print(f"Number of CounterClass objects created: {CounterClass.get_object_count()}")

#10
# class Computer:
#     def __init__(self,cpu,ram,disk):
#         self.cpu = cpu
#         self.ram = ram
#         self.disk = disk
#
#     def display(self):
#         print(f"CPU: {self.cpu}, RAM: {self.ram}, Disk: {self.disk}")
#
#     def cpu(self,c):
#         self.cpu=c
#         return "CPU Updated"
#     def ram(self,r):
#         self.ram=r
#         return "RAM Updated"
#     def disk(self,d):
#         self.disk=d
#         return "Disk Updated"
#
#
# c1=Computer("AMD-RYZEN7","8GB","IHDD")
# c1.display()
# c1.cpu("AMD-RYZEN8")
# c1.display()

# class Shape:
#     def __init__(self,figure):
#         self.figure=figure
#
# class Square(Shape):
#     def __init__(self,side,figure):
#         super().__init__(figure)
#
# def perideco(func):
#     def wrapper(*args,**kwargs):
#         return func(*args,**kwargs)
#     return wrapper
#
# @perideco
# def perimeter(self):
#     return self.side*4
# def area(self):
#     return self.side**2
# def display():
#     print(f"Shape is {Square.figure} \n Area is {Square.area()}\n Perimeter is {Square.perimeter()}")
def min(func):
    def inner(*args,**kwargs):
        print("Welcome to decorator function")
        a=func(*args,**kwargs)
        print(sum(a))
        print("Thank you")
    return inner
@min
def magnum(a,b):
    print("Welcome to Magnum Method")
    return a,b
   # print( max(a,b,c))
magnum(1,2)















