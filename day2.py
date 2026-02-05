
#Practice File -09-01-2025- Arpan Shandilya

from selenium import webdriver
from selenium.webdriver.common.by import By

# driver=webdriver.Chrome()
# a="https://practicetestautomation.com/practice-test-login/"
# driver.get(a)
# print(driver.title)
# driver.find_element(By.ID,"username").send_keys("student")
# driver.find_element("id","password").send_keys("Password123")
# driver.find_element(By.ID,"submit").click()

driver2=webdriver.Firefox()
b="https://practicetestautomation.com/practice-test-login/"
driver2.get(b)
print(driver2.title)
driver2.find_element(By.ID,"username").send_keys("student")
driver2.find_element("id","password").send_keys("Password123")
driver2.find_element(By.ID,"submit").click()
print(driver2.title)
driver2.find_element(By.ID,"menu-primary-items").click()
print(driver2.title)
driver2.back()


print("Printing Elements")
ele1=driver2.find_elements("class name","menu")
print(ele1)
driver2.find_element("id","menu-primary-items").click()
print(driver2.title)
driver2.find_element("class name","menu-primary-items")
print(driver2.title)
# d3 = webdriver.Chrome()
# d3.maximize_window()
# g="https://www.google.com/"
# d3.get(g)
# print(d3.title)
# d3.find_element("class name","gLFyf").send_keys("TekPyramid")
# print(d3.title)
# c=d3.find_elements("class name","gNO89b")
# print(c)
# print(d3.title)

# d4=webdriver.Edge()
# d4.maximize_window()
# amz="https://www.amazon.in/?tag=msndeskabkin-21&ref=pd_sl_6o3s351few_e&adgrpid=1317216540085412&hvadid=82326299628147&hvnetw=o&hvqmt=e&hvbmt=be&hvdev=c&hvlocint=90&hvlocphy=150034&hvtargid=kwd-82326918066337:loc-90&hydadcr=5621_2377279&mcid=00b68736187630269a1e98bad98e55ec"
# d4.get(amz)
#
# print(d4.title)
# d4.find_element(By.ID,"twotabsearchtextbox").send_keys("Pizza Cutter")
# d4.find_element("id","nav-search-submit-text").click()
# print(d4.title)

# d5=webdriver.Chrome()
# d5.maximize_window()
# s="https://shoppersstack.com/"
# d5.get(s)
# print(d5.title)
# d5.find_element("id","men").click()
# print(d5.title)
# d5.back()
# d5.find_element("id","women").click()
# print(d5.title)