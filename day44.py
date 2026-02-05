#PRACTICE FILE-06-01-2025 -ARPAN SHANDILYA


# def distribution():
#     input_a=int(input("Enter the amount:"))
#     org_a=[]
#     org_b=[]
#     org_c=[]
#
#     if input_a>10000:
#         org_c.append(input_a)
#     elif 1000<=input_a<=10000:
#         org_b.append(input_a)
#     elif 0<=input_a<=1000:
#         org_a.append(input_a)
#     else:
#         print("Invalid Input")
#     print(f" Org A={org_a} \n Org B={org_b} \n Org C={org_c}")
#
# distribution()
#
#

# d1={"Krishna":[34,67,67],"Arjun":[55,78,45],"Malika":[56,87,45]}
# inp1=input("Enter the name :")
# inp2=d1.get(inp1)
# c=0
# for i in inp2:
#     c+=i
#
# print(f"Average for {inp1} is :",(c/3))

# list1=[4,2,4,5,2,1,5]
# def duplicate(a):
#     print (list(dict.fromkeys(a)))
#
# duplicate(list1)

# input1=[12,126,"236",12,"world"]
# output=[12,12]
# new=[item for item in input1 if item in range (1,13)]
# print(new)

# import re
# def pass(p):
#     x=(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&*].{8,20}))")
#     return re.match(x,p)
#
# pass("Noida@13612#")

# def gen(n):
#     for i in range(0,n):
#         yield i


# var1="Hello my name is Hello ,this is the end"
# w=var1.lower().split()
# c={}
# for i in w:
#     c[i]=c.get(i,0)+1
#
# print (c)

# l=[101,102,103,110,111,200,201,202,203]
# l2=[]
# for i in l:
#     for (i+1) in l:
#         l2.append((i,i+1))
#
#     print(l2)

# inp1=input("Enter the string :")
# l=len(inp1)
# k=inp1[::-1]
# print(k)
#
# j=""
# for i in inp1:
#     j+=i
# print(j)
#

# items=["A",1,"C",2,"B",3]
# new={}
# for i in range(0,len(items),2):
#     if i+1<len(items):
#         new[items[i]]=items[i+1]
#
# print(new)


# def deco(func):
#     def wrapper(*args,**kwargs):
#         a,b=func(*args,**kwargs)
#         print (f"Sum of {a} and {b} is :",a+b)
#     return wrapper
#
# @deco
# def add():
#     inta=int(input("Enter number: "))
#     intb=int(input("Enter another number: "))
#     return inta,intb
#
# add()

# a=10
# b=20
# c=22
#
# max=a
# if b>max:
#     max=b
# if c>max:
#     max=c
#
# print(f"Maximum is: {max}")

set1={}