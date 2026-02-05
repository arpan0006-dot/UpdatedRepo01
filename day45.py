#PRACTICE FILE -07-01-2026- ARPAN SHANDILYA
import csv
import re

# file=open("practice1.csv","w")
# w1=csv.writer(file)
# w1.writerow(["Product Name","Product ID","Product Price","Tax Rate","Total Price"])
# file.close()
# with open("practice1.csv","a+",newline="") as f:
#     a1=csv.writer(f)
#     a2=f.read()
#     for i in range(1,5):
#         a=input("Enter Product Name: ")
#         try:
#             b=int(input("Enter Product ID: "))
#             if b in a2:
#                 raise "Product ID exists"
#             if b <=0:
#                 raise "Product ID cannot be negative or Zero"
#         except ValueError as e:
#             print("Product Id Not Saved :",e)
#
#         c=int(input("Enter Product Price: "))
#         d=int(input("Enter Tax Rate: "))
#         e=c+(c*(d/100))
#         a1.writerow([a,b,c,d,e])
#
# with open("practice1.csv","r",newline="") as p:
#     r1=csv.reader(p)
#     for row in r1:
#         print(row)
#
#
#
# import csv
#
# with open("practice1.csv", "a+", newline="") as q:
#     q.seek(0)   #Used to read file from the beginning
#     data=q.read()
#
#     writer=csv.writer(q)
#     for i in range(1, 5):
#         name = input("Enter Product Name: ")
#
#         try:
#             product_id=int(input("Enter Product ID: "))
#
#             if str(product_id) in data:
#                 raise ValueError("Product ID already exists")
#
#             if product_id <= 0:
#                 raise ValueError("Product ID must be positive")
#
#             price=int(input("Enter Product Price: "))
#             tax=int(input("Enter Tax Rate: "))
#             total=price+(price * tax / 100)
#             writer.writerow([name,product_id,price,tax,total])
#             print("Product saved successfully")
#
#         except ValueError as e:
#             print("Product not saved:",e)
#


print(re.search("Ball",r"D:\Python\PythonSelenium\PythonPractice\practice1.csv"))
print(re.match("Apple",r"D:\Python\PythonSelenium\PythonPractice\practice1.csv"))

with open("practice1.csv","r") as z:
    g=z.read()
    print(re.search("Ball",g))
    print(re.match("Apple",g))
    print(re.search("Apple",g))
    print(re.findall("Ball",g))
    print(re.finditer("Apple",g))
    print(list(re.findall("Apple",g)))
