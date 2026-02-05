#PRACTICE FILE -17-12-2025- ARPAN SHANDILYA

#ABSTRACTION
#10
# from abc import ABC, abstractmethod
#
# class Animal(ABC):
#     @abstractmethod
#     def sound(self):
#         pass
#
# class Dog(Animal):
#     def sound(self):
#         return "Booo"
#
# d = Dog()
# print(d.sound())
# a= Animal()

#-----------------------

#11
# from abc import ABC, abstractmethod
#
#
# class Length(ABC):
#     @abstractmethod
#     def __len__(self):
#         pass
#
#
# class MyList(Length):
#     def __init__(self):
#         self.items = [1, 2, 3]
#
#     def __len__(self):
#         return len(self.items)
#
#
# m = MyList()
# print(len(m))


#-------------------------

#12
# from abc import ABC, abstractmethod
#
#
# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
#
#     @abstractmethod
#     def perimeter(self):
#         pass
#
# class Circle(Shape):
#     def area(self):
#         return 3.14
#
#
# class Square(Shape):
#     def area(self):
#         return 4
#
#     def perimeter(self):
#         return 16
#
#
# s = Square()
# print(f"Area={s.area()}")
# c = Circle()

#----------------------------

#13
# from abc import ABC, abstractmethod
#
#
# class Fly(ABC):
#     @abstractmethod
#     def fly(self):
#         pass
#
#
# class Swim(ABC):
#     @abstractmethod
#     def swim(self):
#         pass
#
#
# class Duck(Fly, Swim):
#     def fly(self):
#         return "Flying"
#
#     def swim(self):
#         return "Swimming"
#
#
# d=Duck()
# print(d.fly())
# print(d.swim())


#------------------------------

#14
# from abc import ABC, abstractmethod
#
# class Payment(ABC):
#     @abstractmethod
#     def process(self):
#         pass
#
# class UPI(Payment):
#     def process(self):
#         return "UPI Payment Done"
#
# class Card(Payment):
#     def process(self):
#         return "Card Payment Done"
#
# class Cash(Payment):
#     def process(self):
#         return "Cash Payment Done"
#
# upi = UPI()
# card = Card()
# cash = Cash()
#
# print(upi.process())
# print(card.process())
# print(cash.process())
#


#-------------------------

#15
# from abc import ABC, abstractmethod
#
#
# class Person(ABC):
#     def __init__(self, name):
#         self.name = name
#
#     @abstractmethod
#     def __str__(self):
#         pass
#
#
# class Employee(Person):
#     def __str__(self):
#         return f"Employee: {self.name}"
#
#
# class Student(Person):
#     def __str__(self):
#         return f"Student: {self.name}"
#
#
# e= Employee("Abhay")
# s= Student("Arpan")
#
# print(e)
# print(s)


#------------------------

#16
# from abc import ABC, abstractmethod
#
#
# class Vehicle(ABC):
#     @abstractmethod
#     def start(self):
#         pass
#
#
# class Car(Vehicle):
#     @abstractmethod
#     def open_trunk(self):
#         pass
#
#
# class Tesla(Car):
#     def start(self):
#         return "Engine started"
#
#     def open_trunk(self):
#         return "Trunk opened"
#
#
# t = Tesla()
# print(t.start())
# print(t.open_trunk())

#------------------------------

#17
# from abc import ABC, abstractmethod
#
# class Base(ABC):
#     def method(self):
#         return "Concrete method"
#
# a = Base()
# class Concrete(Base):
#     pass
#
# c = Concrete()
# print(c.method())


#=------------------------

#18
# from abc import ABC, abstractmethod
#
# class Processor(ABC):
#     @abstractmethod
#     def process(self,data):
#         return data.upper()
#
# class TextProcessor(Processor):
#     def process(self, data):
#         result = super().process(data)
#         return f"Result: {result}"
#
# t = TextProcessor()
# print(t.process("hello arpan"))
#

#-----------------------
#19
# from abc import ABC, abstractmethod
#
# class Factory(ABC):
#     @classmethod
#     @abstractmethod
#     def create(cls):
#         pass
#     @staticmethod
#     @abstractmethod
#     def delete():
#         pass
#
# class CFactory(Factory):
#     @classmethod
#     def create(cls):
#         return "This is class method"
#
#     @staticmethod
#     def delete():
#         return "This is static method"
#
# f=CFactory()
# print(f.create())
# print(f.delete())
#

#------------------------

#20
# from abc import ABC, abstractmethod
#
#
# class Base(ABC):
#     @abstractmethod
#     def method1(self):
#         pass
#
#     @abstractmethod
#     def method2(self):
#         pass
#
# class Incomplete(Base):
#     def method1(self):
#         return "Method 1"
#
# class Intermediate(Base):
#     def method1(self):
#         return "Method 1"
#
# class Complete(Intermediate):
#     def method2(self):
#         return "Method 2"
#
#
# c= Complete()
# print(c.method1())
# print(c.method2())
# i=Incomplete()
# a=Intermediate()

#------------------------

#21
# from abc import ABC, abstractmethod
#
# class Calculator(ABC):
#     @abstractmethod
#     def calculate(self, a, b):
#         pass
#
# class Advanced(Calculator):
#     def calculate(self,a,b,c=0):
#         return a + b + c
#
# adv = Advanced()
# print(adv.calculate(5, 3))
# print(adv.calculate(5, 3, 2))
#
#----------------------------

#22
# from abc import ABC, abstractmethod
#
# class Abstract(ABC):
#     @abstractmethod
#     def __private_method(self):
#         pass
#
#     def public(self):
#         return self.__private_method()
#
#
# class Concrete(Abstract):
#     def __private_method(self):
#         return "Private"
#
# class Abstract2(ABC):
#     @abstractmethod
#     def _protected_method(self):
#         pass
#
# class Concrete2(Abstract2):
#     def _protected_method(self):
#         return "Protected"
#
# c1=Concrete()
# print(c1.public())
# print(c1.__private_method())
# c2= Concrete2()
# print(c2._protected_method())

#-------------------------------------

#23
# from abc import ABC, abstractmethod
#
# class Base(ABC):
#     @abstractmethod
#     def method(self):
#         pass
#
# class Intermediate(Base):
#
#     def method(self):
#         return "Intermediate Class"
#
# class Concrete(Intermediate):
#     def method(self):
#         return "Concrete Class"
#
# c=Concrete()
# print(c.method())
# i=Intermediate()
# print(i.method())

#----------------------------

#24
# from abc import ABC, abstractmethod
# class Base(ABC):
#     @abstractmethod
#     def method(self):
#         pass
#
#     def __new__(cls,*args,**kwargs):
#         cls.__name__
#         return f"Instance Created {cls.__name__}"
#
# class Concrete(Base):
#     def method(self):
#         return "Method"
#
#
# c = Concrete()
# print(c.method())
# print(c.__new__(Base))
#
# ========-------------------

#25

#---------------------------

#26
# from abc import ABC, abstractmethod
#
# class Flyer(ABC):
#     @abstractmethod
#     def move(self):
#         pass
#
# class Swimmer(ABC):
#     @abstractmethod
#     def move(self):
#         pass
#
# class Duck(Flyer, Swimmer):
#     def move(self):
#         return "Moving (flying/swimming)"
#
# class IncompleteDuck(Flyer, Swimmer):
#     pass
#
# d=Duck()
# print(d.move())

#------------------------
#27

# from abc import ABC, abstractmethod
#
# class Level1(ABC):
#     @abstractmethod
#     def method1(self):
#         pass
#
#     @abstractmethod
#     def method2(self):
#         pass
#
# class Level2(Level1):
#     def method1(self):
#         return "Method 1"
#
# class Level3(Level2):
#     def method2(self):
#         return "Method 2"
#
# l3 = Level3()
# print(l3.method1())
# print(l3.method2())
#
# print(f"Level1: {Level1.__abstractmethods__}")
# print(f"Level2 : {Level2.__abstractmethods__}")
# print(f"Level3 : {Level3.__abstractmethods__}")

#-------------------------------------------

#28
# from abc import ABC, abstractmethod
# class A(ABC):
#     @abstractmethod
#     def m1(self):
#         pass
#
#
# class B(ABC):
#     @abstractmethod
#     def m2(self):
#         pass
#
# class C(A, B):
#     pass
#
# class D(A, B):
#     def m1(self):
#         return "m1"
#
#
# class E(A, B):
#     def m1(self):
#         return "m1"
#
#     def m2(self):
#         return "m2"
#
# b=B()
# c=C()
# e= E()
# print(f"Concrete: {e.m1()}, {e.m2()}")
# print(f"MRO E: {E.__mro__}")

#-----------------------------------------------

#29
# from abc import ABC, abstractmethod
#
# class AbstractParent(ABC):
#     @abstractmethod
#     def process(self):
#         pass
#
# class ConcreteParent:
#     def process(self):
#         return "Concrete"
#
# class Child(AbstractParent, ConcreteParent):
#     pass
#
# class Child2(ConcreteParent, AbstractParent):
#     pass
#
# class AbstractParent2(ABC):
#     @abstractmethod
#     def process(self):
#         pass
#
# class ConcreteParent2:
#     def process(self):
#         return "Base2"
#
# class Child3(AbstractParent2, ConcreteParent2):
#     def process(self):
#         return super().process()
#
#
# c3 = Child3()
# print(c3.process())
# c2=Child2()
# print(c2.process())
# c = Child()
# print(c.process())
# print(f"MRO: {Child.__mro__}")

#------------------------------------

#30
# from abc import ABC, abstractmethod
#
# class A(ABC):
#     @abstractmethod
#     def show(self):
#         print("A")
#
# class B(A):
#     pass
#
# class C(B):
#     def show(self):
#         super().show()
#
# C() #Answer : no output ,no error

#-------------------------
#31
#from abc import ABC, abstractmethod

#------------------------
#32
# from abc import ABC, abstractmethod
#
# class Student(ABC):
#     def __init__(self, name, score):
#         self.name = name
#         self.score = score
#     @abstractmethod
#     def calculate_score(self):
#         pass
#
#
# class Report(Student):
#     def calculate_score(self):
#         if self.score >= 90:
#             return "A"
#         elif self.score >= 80:
#             return "B"
#         elif self.score >= 70:
#             return "C"
#         elif self.score >= 60:
#             return "D"
#         else:
#             return "F"
#
#     def showscore(self):
#         print(f"Name={self.name} \n Score= {self.score} \n Grade= {self.calculate_score()}")

# stud1=Report("Arpan Shandilya", 90)
# print(stud1.showscore())

#--------------------

#33
# from abc import ABC, abstractmethod
# class Vector(ABC):
#
#     @abstractmethod
#     def __add__(self, other):
#         pass
#
#     @abstractmethod
#     def __mul__(self, scalar):
#         pass
#
# class Vector2D(Vector):
#
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#
#     def __add__(self, other):
#             return Vector2D(self.x +other.x, self.y + other.y)
#
#     def __mul__(self,other2):
#         return Vector2D(self.x *other2, self.y *other2)
#
#     def __repr__(self):
#         return f"Vector2D({self.x}, {self.y})"
#
# v1 = Vector2D(1, 2)
# v2 = Vector2D(3, 4)
#
# print(f"v1 ={v1}")
# print(f"v2 ={v2}")
# print(f"v1 + v2 = {v1+v2}")
# print(f"v1 * 2 ={v1*2}")


#--------------------------------
#34

# from abc import ABC, abstractmethod
#
# class Data(ABC):
#
#     @abstractmethod
#     def get_value(self):
#         pass
#
# class Property(Data):
#
#     def __init__(self):
#         self._value =200
#
#     @property
#     def get_value(self):
#         return self._value
#
# class Method(Data):
#
#     def __init__(self):
#         self._value =100
#
#     def get_value(self):
#         return self._value
#
# prop1=Property()
# print(f"Property: get_value = {prop1.get_value}")
# met1=Method()
# print(f"Method: get_value() = {met1.get_value()}")

#----------------------------------------

#35

