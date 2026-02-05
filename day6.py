#PRACTICE FILE- 14-01-2026 -ARPAN SHANDILYA

from selenium import webdriver
import time

from selenium.webdriver import Keys


dr1=webdriver.Chrome()
url1="https://the-internet.herokuapp.com/tables"
dr1.get(url1)
dr1.maximize_window()

tab1=dr1.find_element("xpath","//table[@id='table1']")
print("TABLE 1")
rows1=tab1.find_elements("xpath",".//tbody/tr")
for j in rows1:
        ln=j.find_element("css selector","td:nth-child(1)").text
        fn=j.find_element("css selector","td:nth-child(2)").text
        email=j.find_element("xpath","./td[3]").text
        due=j.find_element("xpath","./td[4]").text
        web=j.find_element("xpath","./td[5]").text
        print(f"Last name -{ln} First Name-{fn} Email-{email} Due-{due} Website-{web} \n")

tab2=dr1.find_element("xpath","//table[@id='table2']")

rows2=tab2.find_elements("xpath",".//tbody/tr")
print("TABLE 2")
for j in rows2:
        ln=j.find_element("css selector","td:nth-child(1)").text
        fn=j.find_element("css selector","td:nth-child(2)").text
        email=j.find_element("xpath","./td[3]").text
        due=j.find_element("xpath","./td[4]").text
        web=j.find_element("xpath","./td[5]").text
        print(f"Last name -{ln} First Name-{fn} Email-{email} Due-{due} Website-{web} \n")

tb=tab1.find_elements("xpath", ".//tbody")

print("TABLE 1 AGAIN")
for body in tb:
    rows3=body.find_elements("xpath", "./tr")

    for j in rows3:
        ln=j.find_element("css selector","td:nth-child(1)").text
        fn=j.find_element("css selector","td:nth-child(2)").text
        email=j.find_element("xpath","./td[3]").text
        due=j.find_element("xpath","./td[4]").text
        web=j.find_element("xpath","./td[5]").text
        print(f"Last name -{ln} First Name-{fn} Email-{email} Due-{due} Website-{web} \n")

'''
print("-"*30)
dr1.find_element("xpath","//a[@href='http://elementalselenium.com/']").click()

time.sleep(2)
print(dr1.title)
print(dr1.current_url)
dr1.find_element("xpath","//a[@class='navbar__item navbar__link' and @href='/tips']").click()
time.sleep(3)
dr1.find_element("xpath","//a[@href='/tips/71-mobile-testing-pyramid']").click()
'''
print(dr1.title)
dr1.quit()


# dr3=webdriver.Edge()
# url3="https://shoppersstack.com/"
# dr3.get(url3)
# time.sleep(2)
#
# dr3.find_element("css selector","button[id='loginBtn']").click()
# time.sleep(2)
# print(dr3.title)
# print(dr3.current_url)
# dr3.find_element("xpath","//button[@id='vertical-tab-1']").click()
# dr3.find_element("xpath","//input[@name='Email' and @id='Email']").send_keys("arpan0006@hotmail.com")
# dr3.find_element("xpath","//input[@id='Password' and @name='Password']").send_keys("Jhansi#284419")
# time.sleep(3)
# dr3.find_element("xpath","//button[@type='submit']").click()
# time.sleep(3)
# print(dr3.title)
#