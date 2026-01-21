#PRACTICE FILE -12-01-2026 -ARPAN SHANDILYA
'''
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

dr1=webdriver.Chrome()
url1="https://docs.github.com/en"
dr1.get(url1)

time.sleep(3)
dr1.find_element(By.LINK_TEXT,"Apps")
print("Title:",dr1.title)
dr1.find_element(By.LINK_TEXT,"Apps").click()
print("Title :",dr1.title)
time.sleep(5)

dr1.maximize_window()
time.sleep(3)

print("Title :", dr1.title)

dr1.find_element(By.LINK_TEXT, "Apps").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "GitHub Docs").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "REST").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "GitHub Docs").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "Webhooks").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "GitHub Docs").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "Products").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "GitHub Docs").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "Get started").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "Quickstart").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.back()
time.sleep(2)

dr1.find_element(By.LINK_TEXT, "Set up Git").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.back()
time.sleep(2)

dr1.find_element(By.LINK_TEXT, "Guides").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "Hello World").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.back()
time.sleep(2)

dr1.find_element(By.LINK_TEXT, "GitHub flow").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.back()
time.sleep(2)


dr1.find_element(By.LINK_TEXT, "Authentication").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "Keeping your account and data secure").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.back()
time.sleep(2)



search_box = dr1.find_element(By.NAME, "query")
search_box.send_keys("authentication")
time.sleep(2)
search_box.submit()
time.sleep(3)

print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "About authentication to GitHub").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.back()
time.sleep(2)

dr1.find_element(By.LINK_TEXT, "REST API").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "Using the REST API").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.back()
time.sleep(2)


dr1.find_element(By.LINK_TEXT, "Webhooks").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "Creating webhooks").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.back()
time.sleep(2)


dr1.find_element(By.LINK_TEXT, "GitHub CLI").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "About GitHub CLI").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.back()
time.sleep(2)

dr1.find_element(By.LINK_TEXT, "Security").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "Security advisories").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.back()
time.sleep(2)

dr1.find_element(By.LINK_TEXT, "Enterprise").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.find_element(By.LINK_TEXT, "About GitHub Enterprise").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.back()
time.sleep(2)
dr1.find_element(By.LINK_TEXT, "Terms").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.back()
time.sleep(2)

dr1.find_element(By.LINK_TEXT, "Privacy").click()
time.sleep(2)
print("Title:", dr1.title)

dr1.back()
time.sleep(2)

dr1.find_element(By.LINK_TEXT, "Status").click()
time.sleep(2)
print("Title:", dr1.title)

print("Final Page Title:", dr1.title)
print("Github Checked")

dr1.quit()



from selenium import webdriver
from selenium.webdriver.common.by import By
import time

dr2 = webdriver.Edge()
url2 = "https://www.healthkart.com/"
dr2.get(url2)
dr2.maximize_window()
time.sleep(5)

print(dr2.title)

dr2.find_element(By.ID, "wzrk-cancel").click()
time.sleep(2)

print(dr2.title)

dr2.find_element(By.LINK_TEXT, "Brands").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.LINK_TEXT, "Category").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.LINK_TEXT, "Best Sellers").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.LINK_TEXT, "Offers").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

search_box = dr2.find_element(By.NAME, "q")
search_box.send_keys("Whey Protein")
time.sleep(2)
search_box.submit()
time.sleep(5)

print(dr2.title)

dr2.back()
time.sleep(3)

search_box = dr2.find_element(By.NAME, "q")
search_box.clear()
search_box.send_keys("Creatine")
time.sleep(2)
search_box.submit()
time.sleep(5)

print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.LINK_TEXT, "Login").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.LINK_TEXT, "My Account").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.LINK_TEXT, "HK Cash").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.LINK_TEXT, "Track Order").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.LINK_TEXT, "Customer Support").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.LINK_TEXT, "About Us").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.LINK_TEXT, "Contact Us").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.LINK_TEXT, "Terms & Conditions").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.LINK_TEXT, "Privacy Policy").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.LINK_TEXT, "Return Policy").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

dr2.find_element(By.LINK_TEXT, "Blog").click()
time.sleep(4)
print(dr2.title)

dr2.back()
time.sleep(3)

print("Succesfully Browsed Healthakart .com")
time.sleep(5)
print(dr2.current_url)

dr2.quit()
print(dr2.current_url)



from selenium import webdriver
from selenium.webdriver.common.by import By
import time

dr3 = webdriver.Firefox()
url3 = "https://shoppersstack.com/"
dr3.get(url3)
dr3.maximize_window()
time.sleep(6)

print(dr3.title)

dr3.find_element(By.ID, "men").click()
time.sleep(4)
print(dr3.title)

dr3.back()
time.sleep(3)

dr3.find_element(By.ID, "women").click()
time.sleep(4)
print(dr3.title)

dr3.back()
time.sleep(3)

dr3.find_element(By.ID, "kids").click()
time.sleep(4)
print(dr3.title)

dr3.back()
time.sleep(3)

search_box = dr3.find_element(By.NAME, "search")
search_box.send_keys("Shirt")
time.sleep(2)
search_box.submit()
time.sleep(5)

print(dr3.title)

dr3.back()
time.sleep(3)

search_box = dr3.find_element(By.NAME, "search")
search_box.clear()
search_box.send_keys("Shoes")
time.sleep(2)
search_box.submit()
time.sleep(5)

print(dr3.title)

dr3.back()
time.sleep(3)

dr3.find_element(By.LINK_TEXT, "Electronics").click()
time.sleep(4)
print(dr3.title)

dr3.back()
time.sleep(3)

dr3.find_element(By.LINK_TEXT, "Jewellery").click()
time.sleep(4)
print(dr3.title)

dr3.back()
time.sleep(3)

dr3.find_element(By.LINK_TEXT, "Login").click()
time.sleep(4)
print(dr3.title)

dr3.back()
time.sleep(3)

dr3.find_element(By.LINK_TEXT, "Register").click()
time.sleep(4)
print(dr3.title)

dr3.back()
time.sleep(3)

dr3.find_element(By.LINK_TEXT, "Cart").click()
time.sleep(4)
print(dr3.title)

dr3.back()
time.sleep(3)

dr3.find_element(By.LINK_TEXT, "Wishlist").click()
time.sleep(4)
print(dr3.title)

dr3.back()
time.sleep(3)

dr3.find_element(By.LINK_TEXT, "Orders").click()
time.sleep(4)
print(dr3.title)

dr3.back()
time.sleep(3)

dr3.find_element(By.LINK_TEXT, "Contact Us").click()
time.sleep(4)
print(dr3.title)

dr3.back()
time.sleep(3)

dr3.find_element(By.LINK_TEXT, "About Us").click()
time.sleep(4)
print(dr3.title)

dr3.back()
time.sleep(3)

dr3.find_element(By.LINK_TEXT, "Privacy Policy").click()
time.sleep(4)
print(dr3.title)

dr3.back()
time.sleep(3)

dr3.find_element(By.LINK_TEXT, "Terms & Conditions").click()
time.sleep(4)
print(dr3.title)

dr3.back()
time.sleep(3)

print("EShopperstack Check completed")
time.sleep(5)
dr3.quit()
print(dr3.current_url)

'''



