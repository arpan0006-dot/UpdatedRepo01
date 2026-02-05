#Practice File- 10-01-2026 -ARPAN SHANDILYA

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# driver = webdriver.Chrome()
# driver.maximize_window()
#
# url = "https://www.google.com/"
# driver.get(url)
# print(driver.title)
#
# driver.find_element("name", "q").send_keys("Selenium Python")
# time.sleep(1)
#
# buttons = driver.find_elements("name", "btnK")
# print("Search buttons:", buttons)
#
# time.sleep(2)
# driver.quit()
#
#

# driver2 = webdriver.Firefox()
# driver2.maximize_window()
#
# url = "https://www.yahoo.com/"
# driver2.get(url)
# print(driver.title)
#
# driver2.find_element("id", "ybar-sbq").send_keys("Latest News")
#
# driver2.find_element("id", "ybar-search").click()
# time.sleep(2)
#
# print(driver2.title)
# driver2.quit()
#

# driver4 = webdriver.Chrome()
# driver4.maximize_window()
#
# url = "https://www.flipkart.com/"
# driver4.get(url)
# print(driver4.title)
# try:
#     driver4.find_element("xpath", "//button[text()='✕']").click()
# except:
#     print("No popup")
#
# driver4.find_element("name", "q").send_keys("Shoes")
#
# driver4.find_element("xpath", "//button[@type='submit']").click()
# time.sleep(2)
# print(driver4.title)
# driver4.quit()


#

# driver8= webdriver.Firefox()
# driver8.maximize_window()
# url = "https://www.myntra.com/"
# driver8.get(url)
# print(driver8.title)
#
# driver8.find_element("class name", "desktop-searchBar").send_keys("T-Shirts")
# icons = driver8.find_elements("class name", "desktop-navLink")
# print("Navigation items:", icons)
# time.sleep(2)
# driver8.quit()


driver9= webdriver.Edge()
driver9.maximize_window()

url = "https://www.nykaa.com/"
driver9.get(url)
print(driver9.title)

time.sleep(2)
driver9.find_element("name", "search-suggestions-nykaa").send_keys("Lipstick")
categories = driver9.find_elements("class name", "css-1mavm7h")
print("Categories:", categories)
time.sleep(2)
driver9.quit()
