
#Prcatice File-13-01-2025 -ARPAN SHANDILYA
'''
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

dr1=webdriver.Edge()
url1="https://testautomationpractice.blogspot.com/"
dr1.get(url1)
dr1.maximize_window()

time.sleep(3)
print(dr1.title)

dr1.find_element("css selector", "#name").send_keys("Arpan Shandilya")
print(dr1.title)

dr1.find_element("css selector", "#email").send_keys("arpan@testyantra.com")
print(dr1.title)

dr1.find_element("css selector", "#phone").send_keys(9450095003)
print(dr1.title)

dr1.find_element("css selector", "#textarea").send_keys("Automation Practice Text Area")
print(dr1.title)

dr1.find_element("css selector", "#male").click()
print(dr1.title)

dr1.find_element("css selector", "#female").click()
print(dr1.title)

dr1.find_element("css selector", "#sunday").click()
print(dr1.title)

dr1.find_element("css selector", "#monday").click()
print(dr1.title)

dr1.find_element("css selector", "#tuesday").click()
print(dr1.title)

dr1.find_element("css selector", "#wednesday").click()
print(dr1.title)

dr1.find_element("css selector", "#thursday").click()
print(dr1.title)

dr1.find_element("css selector", "#friday").click()
print(dr1.title)

dr1.find_element("css selector", "#saturday").click()
print(dr1.title)

dr1.find_element("css selector", "#country").click()
print(dr1.title)

dr1.find_element("css selector", "#country option[value='india']").click()
print(dr1.title)

dr1.find_element("css selector", "#colors").click()
print(dr1.title)

dr1.find_element("css selector", "#colors option[value='red']").click()
print(dr1.title)

dr1.find_element("css selector", "#colors option[value='blue']").click()
print(dr1.title)

dr1.find_element("css selector", "#datepicker").send_keys("09/20/2026")
print(dr1.title)

dr1.find_element("css selector", "button[onclick='myFunction()']").click()
time.sleep(2)
dr1.switch_to.alert.accept()
print(dr1.title)

dr1.find_element("css selector", "button[onclick='myConfirm()']").click()
time.sleep(2)
dr1.switch_to.alert.dismiss()
print(dr1.title)

dr1.find_element("css selector", "button[onclick='myPrompt()']").click()
time.sleep(2)
dr1.switch_to.alert.send_keys("Selenium")
dr1.switch_to.alert.accept()
print(dr1.title)

dr1.find_element("css selector", "a[href='https://www.wikipedia.org/']").click()
time.sleep(3)
print(dr1.title)

dr1.back()
time.sleep(2)
print(dr1.title)

dr1.find_element("css selector", "a[href='https://www.google.com/']").click()
time.sleep(3)
print(dr1.title)

dr1.back()
time.sleep(2)
print(dr1.title)

dr1.find_element("css selector", "#HTML1 input").send_keys("Testing")
print(dr1.title)

dr1.find_element("css selector", "#HTML1 button").click()
time.sleep(2)
print(dr1.title)

dr1.find_element("css selector", "#slider").click()
print(dr1.title)

dr1.find_element("css selector", "#draggable").click()
print(dr1.title)

dr1.find_element("css selector", "#droppable").click()
print(dr1.title)

dr1.find_element("css selector",'input[id="Wikipedia1_wikipedia-search-input"][type="text"]').send_keys("Automation")
print(dr1.title)

dr1.find_element("css selector","input[type='radio'][id='male']").click()
time.sleep(3)
dr1.find_element("css selector","input[type='radio'][id='male']").clear()
print(dr1.title)

dr1.find_element("css selector","input[type='radio'][id='female']").click()
time.sleep(3)
print(dr1.title)

dr1.find_element("css selector","input[type='checkbox'][id^='sun']").click()
time.sleep(3)
dr1.find_element("css selector","input[type='checkbox'][id^='sun']").clear()
print(dr1.title)

dr1.find_element("css selector","input[type='checkbox'][id*='mon']").click()
time.sleep(3)
dr1.find_element("css selector","input[type='checkbox'][id^='mon']").clear()
print(dr1.title)

dr1.find_element("css selector","input[type='checkbox'][id$='day']").click()
print(dr1.title)

dr1.find_element("css selector","select[id='country'][class*='form']").click()
print(dr1.title)

dr1.find_element("css selector","select[id='country'] option[value='india']").click()
print(dr1.title)

dr1.find_element("css selector","select[id='colors']").click()
print(dr1.title)

dr1.find_element("css selector","select[id='colors'] option[value^='r']").click()
print(dr1.title)

dr1.find_element("css selector","select[id='colors'] option[value$='e']").click()
dr1.find_element("css selector","select[id='colors'] option[value$='e']").clear()
time.sleep(3)

print(dr1.title)

dr1.find_element("css selector","input[id*='date']").send_keys("10/01/2026")
time.sleep(2)
print(dr1.current_url)
print(dr1.title)

dr1.find_element(By.CSS_SELECTOR,"button[onclick*='Alert']").click()
time.sleep(3)
print(dr1.current_url)
print(dr1.title)

dr1.find_element("css selector","button[onclick^='myConfirm']").click()
time.sleep(2)
print(dr1.title)

print("Testing completed")
time.sleep(5)
dr1.quit()

'''

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

dr2=webdriver.Chrome()
url2="https://www.nykaaman.com/"
dr2.get(url2)
dr2.maximize_window()

time.sleep(5)

print(dr2.title)

dr2.find_element("link text","Brands").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element("link text","Categories").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element("partial link text","Fragrance").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element("partial link text","Skin").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element("partial link text","Hair").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.CSS_SELECTOR,"input[type='search']").send_keys("Perfume")
time.sleep(2)
print(dr2.title)

dr2.find_element("css selector","button[type='submit']").click()
time.sleep(5)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element("css selector","input[type='search']").clear()
dr2.find_element("css selector","input[type='search']").send_keys("Face Wash")
time.sleep(2)
print(dr2.title)

dr2.find_element("css selector","button[type='submit']").click()
time.sleep(5)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element("partial link text","Beard").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element("partial link text","Trimmer").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element("css selector","a[href*='deodorant']").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.CSS_SELECTOR,"css selector","a[href*='shampoo']").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.LINK_TEXT,"New Launches").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element("link text","Offers").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.PARTIAL_LINK_TEXT,"Gift").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)
print(dr2.title)
print(dr2.current_url)

print("Test completed")
time.sleep(5)
dr2.quit()
