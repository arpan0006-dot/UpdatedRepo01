#PRACTICE FILE -03-01-2026- ARPAN SHANDILYA

import csv

with open("Collection.csv","w",newline="") as c:
    w=csv.writer(c)
    w.writerow(["Product ID","Type","Product Name","Product Price","Origin"])
    w.writerows([[1001,"Toy","Superman",2400,"America"],
                [1002,"Toy","Hulk",2200,"America"]])

with open("Collection.csv","r") as f:
    r=csv.reader(f)
    for i in r:
        print(i)

    print("Using read")
    r2=f.read()
    print(r2)

def enter_value():
    a=input("Enter Product ID :")
    b1=input("Enter Product Type :")
    b=input("Enter Product Name :")
    c=input("Enter Product Price:")
    d=input("Enter Product Origin:")
    with open("Collection.csv","a",newline="") as f1:
        k=csv.writer(f1)
        k.writerow([a,b1,b,c,d])


enter_value()
with open("Collection.csv","r") as f:
        f4=csv.reader(f)
        for i in f4:
            print(i)



file1 = open("file_w.txt", "w")
file1.write("Line 1: hello World\n")
file1.write("Line 2: I am learning Python\n")
file1.write("Line 3: I am learning file handling\n")
file1.close()
f = open("file_w.txt", "r")
print(f.read())
f.close()

file_r = open("file_w.txt", "r")
print("First line:", file_r.readline().strip())
print("Second line:", file_r.readline().strip())
print("Third line:", file_r.readline().strip())
file_r.close()

print(" Reading all lines using readlines function")
file_r = open("file_w.txt", "r")
all_lines1= file_r.readlines()
file_r.close()

file_a = open("file_w.txt", "a")
file_a.write("Line 4: Appended Data\n")
file_a.write("Line 5: More Appended Content\n")
file_a.write("Line 6: More more Appended Content")
file_a.close()

f = open("file_w.txt", "r")
print(f.read())
f.close()

print("Creating new file with mode 'x'")
file_x = open("file_x.txt", "x")
file_x.write("This is created with 'x' mode\n")
file_x.write("File must not exist before 'x' mode\n")
file_x.write("Arpan, Kaushal, Vishnu\n")
file_x.close()

f = open("file_x.txt", "r")
print(f.read())
f.close()
#file_x = open("file_x.txt", "x")

file_wp = open("file_wp.txt", "w+")
file_wp.write("Data written with w+ mode\n")
file_wp.write("Can read and write in same mode\n")
file_wp.write("Noida, Bangalore - Cities\n")
print(file_wp.read())

file_wp.write("Appended line 4 using  w+ mode\n")
file_wp.close()

f = open("file_wp.txt", "r")
print(f.read())
f.close()

f = open("file_rp.txt", "w")
f.write("Line 1: The Q Spiders Head Office is in Banglore, Karnataka\n")
f.write("Line 2: The Q Spiders Noida Branch is in Sector 16 Noida ,UPn")
f.close()

file_rp = open("file_rp.txt", "r+")

print(file_rp.read())

file_rp.write("Line 3: added with r+ mode\n")
file_rp.write("Line 4: Python, Java, JavaScript,C++\n")
file_rp.close()
print()
f = open("file_rp.txt", "r")
print(f.read())
f.close()


print("Read + Append")

f = open("file_ap.txt", "w")
f.write("First Line 1\n")
f.write("Second Line 2\n")
f.close()

file_ap = open("file_ap.txt","a+")

print(file_ap.read())

file_ap.write("Appended Line 3")
file_ap.write("Rahul,Padnya - Names\n")
file_ap.write("Arpan from Noida works with Python\n")
file_ap.close()

print("Appeneded :")
f = open("file_ap.txt", "r")
print(f.read())
f.close()

line1 = f.readline()
print("After reading 1st line, position:", f.tell())
print("line content:",line1.strip())

line2 = f.readline()

with open("Arpan.txt","w") as a:
    a.write("Line 1: Hello Arpan Shandilya ")
    print(a.read())
    a.write("Line 2: Welcome Arpan Shandilya ")
    b=a.readlines()
    print(b)

f = open("noida.txt", "r")
f.write("Line1 : Python")
f.write("Line2 : Java")
f.write("Line3 : Python")
f.write("Line4 : C++")
new= f.readlines()
f.close()