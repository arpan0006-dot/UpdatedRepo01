
from selenium import webdriver

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.wikipedia.org/")
img=driver.find_element("xpath","//img[@src='portal/wikipedia.org/assets/img/Wikipedia-logo-v2.png']")
img.screenshot("wikipedia.png")
print("wikipedia.png")
driver.quit()
driver=webdriver.Chrome()