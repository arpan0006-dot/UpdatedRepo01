#PRACTICE FILE -19-12-2025 -ARPAN SHANDILYA

#ENCAPSULATION

#18
# class Yonex:
#     def __init__(self,sport,year):
#         self.sport = sport
#         self.__year=year
#
#     def get_year(self):
#         return self.__year
#
#     def get_sport(self):
#         return self.sport
#
# obj=Yonex("Badminton",2025)
# print(obj.get_year())
# print(obj.get_sport())

#--------------------------
#19

# class Flight:
#     def __init__(self,ticket_price):
#         self.__ticket_price = ticket_price
#
#     def discount_ticket_price(self):
#         if self.__ticket_price in range(1,10001):
#             self.__ticket_price =self.__ticket_price*0.95
#         if self.__ticket_price in range(10000,15001):
#             self.__ticket_price =self.__ticket_price*0.90
#         elif self.__ticket_price in range(15000,25001):
#             self.__ticket_price =self.__ticket_price*0.85
#         elif self.__ticket_price in range(25000,45001):
#             self.__ticket_price =self.__ticket_price*0.80
#         else:
#             self.__ticket_price =self.__ticket_price*0.75
#
#         return self.__ticket_price
#
# flg1=Flight(90000)
# print(flg1.discount_ticket_price())
# flg2=Flight(10000)
# print(flg2.discount_ticket_price())

#--------------------
#LIST COMPREHENSION
#=--------====-----------------

#1
# n=[x for x in range(5) if x > 2]
# print(n)

#2
# m=[x for x in range(5) if x > 2]
# print(m)

#3
# p=[x*y for x in range(3) for y in range(2)]
# print(p)

#4
# m1=[[x for x in range(3)] for y in range(2)]
# print(m1)

#5
# q=[x for x in range(5) if x % 2 == 0 if x % 3 == 0]
# print(q)

#6
# a=[x for x in range(5) if x % 2 == 0]
# b=[x if x % 2 == 0 else 0 for x in range(5)]
# print("a",a)
# print("b",b)

#7
# z=[x for x in []]
# print(z)

#8
# y=[x+y for x in [1,2] for y in [3,4]]
# print(y)

#9
# t=[x*x for x in range(10) if x % 3 == 0]
# print(t)
# t1=[]
# for i in range(10):
#     if i % 3 == 0:
#        t1.append(i*i)
# print(t1)

#10

#x1=[x for x in range(5) if else x] their should be expression after if

#11
# c=[(x, y) for x in range(2) for y in range(x)]
# print(c)

#12
# r=[x for x in [y for y in range(5)]]
# print(r)


#13
# r1=[[i*j for j in range(1,4)] for i in range(1,4)]
# print(r1)

#14
# a1=[x for x in range(5) for y in range(2)]
# b1=[y for x in range(5) for y in range(2)]
# print(a1)
# print(b1)

#15
# f=[x for x in range(10) if x < 5 if x % 2 == 0]
# print(f)

#16
# lst = [i for i in range(3)]
# print(i)

#17
# mb=[x for x in range(1000000) if x in large_list]
# print(mb)

#18
# x = "outer"
# res=[x for x in range(5)]
# print(x)

#19
#res1=[x + [5] for x in some_list] correct

#20
# new= [int(x) for x in ['1', 'a', '3'] if x.isdigit()]
# print(new)

#21
#When the code to implement is not too complex or the code in comprehension exceeds one single line

#22
#Because they are executed in one single line.

#23
#it gives error ,no list is created

#24
#We can convert them to simple for loop to remove complexity.

#25
# m=[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# print([n for r in m for n in r])

#26
# list_1 = ["apple","banana", "cherry", "Mango"]
# list_2= [word[0] for word in list_1 if word]
# print(list_2)


#27
# arpan= [[1, 0, 3], [0, 5, 0], [7, 8, 9]]
# new= [e for r in arpan for e in r if e != 0]
# print(new)

#28
# lista=[{"name":"Arpan"}
#        ,{"name":"Kaushal"}
#        ,{"python":"Saloni"}
#        ,{"name":"Vishnu"}]
# listb=[a["name"] for a in lista if "name" in a]
# print(listb)
#
#
#29
# pair=[(i,j) for i in range(5) for j in range(i + 1, 5)]
# print(pair)

#30
# listc=[-5, 3, -2, 0, 4, -1, 7,-8,20]
# listd=[x**2 if x > 0 else 0 for x in listc]
# print(listd)



# list3=["arpan","Noida","Python","Java"]
# list4=["Apple","Orange","Mango","Pear"]
# l5={k:v for k,v in zip(list4,list3)}
# print(l5)

# list4=[i for i in list3]
# print(list4)
# print(list3)
# list5=[i for i in range (1,101) if i%5==0]
# print(list5)
# print([i for i in list5 if i%10==0])
#
# t1=[(x,y,z) for x in range(5) for y in range(5) for z in range(5) if x+y+z==5]
# print(t1)
# ----------------------------------------
# SET Comprehension
# -------------------------------------
#
# list1=[11,11,99,55,55,44,33,22,88]
# list2={i for i in list1}
# print({i for i in list1})
# print(list2)


