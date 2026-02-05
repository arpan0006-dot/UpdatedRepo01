# PRACTICE FILE- 02-02-2026 -ARPAN SHANDILYA

'''
input = "This is String Manipulation"
#output = "Manipulation gnirtS si This"
new=input.split()
print(new)
new1=new[::-1]

print(new1)
w1=new1[1][::-1]
w2=new1[2][::-1]
new1[1]=w1
new1[2]=w2
new2=" ".join(new1)
print(new2)

input1=[1,2,0,3,0,4,0,5,0,6,0,0,2,4]
#output=[1, 2, 3, 4, 5, 6, 2, 4, 0, 0, 0, 0, 0,
input1.sort()
input1[-1:-8].reverse()
input1.reverse()

print(input1)


#convert a list of dictionaries into a single dictionary
input_a = [{'a':2,'d':4},{'this':'string','is':'in'},{'one':15}]
new_dict={}
for i in input_a:
       new_dict.update(i)

print(new_dict)

#In Key Product ID, The Values are in list. The output should be list without repeated values (without typecasting)
input_b = [{'orderid':101,'productid':[1,5,2,3,4]},{'orderid':102,'productid':[11,2,13,4]},{'orderid':103,'productid':[11,2,3,4]}]

result=[]
for i in input_b:
    for id in i['productid']:
        if id not in result:
            result.append(id)

print(result)

#Sort a list in ascending (without typecasting or inbuilt function)
input_p=[13,98,56,43,66,11,77,3,88]
input_c=input_p.copy()
for i in input_p:
    q=input_p.index(i)
    if input_p[q-1] <i:
        input_p[q-1]=i
print(input_p)
'''

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

#driver=webdriver.Chrome()
#driver.get("https://www.wikipedia.org/")
#driver.maximize_window()
#wait=WebDriverWait(driver,20)
#act=ActionChains(driver)

import openpyxl as o
#ele=wait.until(EC.visibility_of_element_located(("xpath","//source[@src='portal/wikipedia.org/assets/img/sneakpeek-dark-300x300.webm']")))
#print(ele.get_attribute("src"))

wb=o.load_workbook(r"C:\Users\ARPAN\Downloads\Book1.xlsx")
sh=wb.active
tr=sh.max_row
tc=sh.max_column

def print_data():
    for row in range(1,tr+1):
        for col in range(1,tc+1):
            print(sh.cell(row,col).value, end=" ")
        print()

print_data()

def add_data():
    for row in range(tr,tr+1):
        for col in range(1,tc+1):
            c=sh.cell(row,col)
            m=input(f"Enter Value to add in {sh.cell(1,col).value} :")
            c.value=m
        wb.save(r"C:\Users\ARPAN\Downloads\Book1.xlsx")
        break

while True:
    i = input("Want to add more data ?Y/N:")

    add_data()

    if i=="N":
        break


print_data()




























