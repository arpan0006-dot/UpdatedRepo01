#PRACTICE FILE  -15-01-2026  -ARPAN SHANDILYA

from selenium import webdriver
import time

driver1=webdriver.Chrome()
url1="https://the-internet.herokuapp.com/tables"
driver1.get(url1)
driver1.maximize_window()
time.sleep(3)

print(driver1.title)

t1=driver1.find_element("xpath","//table[@id='table1']/self::table")
print(t1.tag_name)

t2=driver1.find_element("xpath","//table[@id='table1']/parent::*")
print(t2.tag_name)

t3=driver1.find_elements("xpath","//table[@id='table1']/child::thead")
print(len(t3))

t4=driver1.find_elements("xpath","//table[@id='table1']/child::tbody")
print(len(t4))

t5=driver1.find_elements("xpath","//table[@id='table1']/descendant::tr")
print(len(t5))

t6=driver1.find_elements("xpath","//table[@id='table1']/descendant::th")
print(len(t6))

t7=driver1.find_elements("xpath","//table[@id='table1']/descendant::td")
print(len(t7))

r1=driver1.find_elements("xpath","//table[@id='table1']/descendant::tr/child::td[1]")
print(len(r1))

r2=driver1.find_elements("xpath","//table[@id='table1']/descendant::tr/child::td[2]")
print(len(r2))

r3=driver1.find_elements("xpath","//table[@id='table1']/descendant::tr/child::td[3]")
print(len(r3))

r4=driver1.find_elements("xpath","//table[@id='table1']/descendant::tr/child::td[4]")
print(len(r4))

r5=driver1.find_elements("xpath","//table[@id='table1']/descendant::tr/child::td[5]")
print(len(r5))

rows=driver1.find_elements("xpath","//table[@id='table1']/tbody/tr")
for row in rows:
    ln=row.find_element("xpath","./td[1]/self::td").text
    fn=row.find_element("xpath","./td[2]/self::td").text
    email=row.find_element("xpath","./td[3]/self::td").text
    due=row.find_element("xpath","./td[4]/self::td").text
    web=row.find_element("xpath","./td[5]/self::td").text
    print(ln,fn,email,due,web)

rows2=driver1.find_elements("xpath","//table[@id='table1']/tbody/tr")
for row in rows2:
    p1=row.find_element("xpath","./td[1]/parent::tr").tag_name
    p2=row.find_element("xpath","./td[2]/parent::tr").tag_name
    print(p1,p2)

rows3=driver1.find_elements("xpath","//table[@id='table1']/tbody/tr")
for row in rows3:
    a1=row.find_element("xpath","./td[1]/ancestor::table").get_attribute("id")
    print(a1)

rows4=driver1.find_elements("xpath","//table[@id='table1']/tbody/tr")
for row in rows4:
    f1=row.find_elements("xpath","./td[1]/following-sibling::td")
    print(len(f1))

rows5=driver1.find_elements("xpath","//table[@id='table1']/tbody/tr")
for row in rows5:
    p1=row.find_elements("xpath","./td[5]/preceding-sibling::td")
    print(len(p1))

rows6=driver1.find_elements("xpath","//table[@id='table1']/tbody/tr")
for row in rows6:
    f2=row.find_elements("xpath","./td[1]/following::td")
    print(len(f2))

rows7=driver1.find_elements("xpath","//table[@id='table1']/tbody/tr")
for row in rows7:
    p2=row.find_elements("xpath","./td[5]/preceding::td")
    print(len(p2))

h1=driver1.find_elements("xpath","//table[@id='table1']/thead/tr/th")
for h in h1:
    print(h.text)

h2=driver1.find_elements("xpath","//table[@id='table1']/thead/tr/th/following-sibling::th")
print(len(h2))

h3=driver1.find_elements("xpath","//table[@id='table1']/thead/tr/th/preceding-sibling::th")
print(len(h3))

c1=driver1.find_elements("xpath","//table[@id='table1']/descendant::td/ancestor::tr")
print(len(c1))

c2=driver1.find_elements("xpath","//table[@id='table1']/descendant::td/ancestor::tbody")
print(len(c2))

c3=driver1.find_elements("xpath","//table[@id='table1']/descendant::td/ancestor::table")
print(len(c3))

l1=driver1.find_elements("xpath","//table[@id='table1']/following::table")
print(len(l1))

l2=driver1.find_elements("xpath","//table[@id='table2']/preceding::table")
print(len(l2))

b1=driver1.find_elements("xpath","//table[@id='table2']/descendant::tr")
print(len(b1))

b2=driver1.find_elements("xpath","//table[@id='table2']/descendant::td")
print(len(b2))

rows8=driver1.find_elements("xpath","//table[@id='table2']/tbody/tr")
for row in rows8:
    ln=row.find_element("xpath","./td[1]").text
    fn=row.find_element("xpath","./td[2]").text
    email=row.find_element("xpath","./td[3]").text
    due=row.find_element("xpath","./td[4]").text
    web=row.find_element("xpath","./td[5]").text
    print(ln,fn,email,due,web)

rows9=driver1.find_elements("xpath","//table[@id='table2']/tbody/tr")
for row in rows9:
    f3=row.find_elements("xpath","./td[2]/following-sibling::td")
    p3=row.find_elements("xpath","./td[4]/preceding-sibling::td")
    print(len(f3),len(p3))

rows10=driver1.find_elements("xpath","//table[@id='table2']/tbody/tr")
for row in rows10:
    a2=row.find_element("xpath","./td[1]/ancestor::table").get_attribute("id")
    print(a2)

print(driver1.title)

time.sleep(5)
driver1.quit()
