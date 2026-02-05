# PRACTICE FILE-03-02-2026 -ARPAN SHANDILYA

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select

# driver = webdriver.Chrome()
# driver.get("https://shoppersstack.com/")
# driver.maximize_window()
# wait=WebDriverWait(driver,30)
# act=ActionChains(driver)
# logo=wait.until(EC.presence_of_element_located(("xpath","//div[@class='navbar_logoBlock__JHzWj']/descendant::img[@alt='logo']")))
# print(logo.get_attribute("src"))
# driver.quit()
#

# def simple():
#     print("hello world")
#     print("from arpan")
#     return "Bye"
#
#
# simple()
# print(simple())
# print(30*"~")
#
# def simple1():
#     print("hello world")
#     yield "from arpan"
#     return "Bye"
#
# simple1()
# print(simple1())
# for i in simple1():
#     print(i)
#
# print(20*"-")
#
# def simple2():
#     yield "Statemnt 1"
#     yield "Statemnt 2"
#     yield "Statemnt 3"
#     yield "Statemnt 4"
#     yield "Statemnt 5"
#
# print(simple2)
# simple2()
#
# for i in simple2():
#     print(i)
#
# print(25*"-")

driver = webdriver.Chrome()
# url1="https://www.google.com/"
# driver.get(url1)
# driver.maximize_window()
#
wait=WebDriverWait(driver,100)
act=ActionChains(driver)
# search_bar=driver.find_element("xpath","//textarea[@class='gLFyf']")
# search_bar.send_keys("Myntra.com")
# submit_button=wait.until(EC.element_to_be_clickable((By.XPATH,"//div[@jsname='VlcLAe']//input[@value='Google Search' and @class='gNO89b' and @name='btnK' ]")))
#
# submit_button.click()
#
#
# driver.quit()
#
# url2="https://duckduckgo.com/"
# driver.get(url2)
# search_bar=driver.find_element(By.XPATH,"//input[@id='searchbox_input']")
# search_bar.send_keys("Flipkart.com")
# driver.maximize_window()
# search_btn=wait.until(EC.element_to_be_clickable(("xpath","//span[@title='Search']")))
# act.double_click(search_btn)
# print(driver.title)
# driver.quit()


