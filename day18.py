#PRACTICE FILE -29-01-2026 -ARPAN SHANDILYA

from selenium import webdriver
import os

from selenium.webdriver import ActionChains
from selenium.webdriver.common import action_chains
from selenium.webdriver.support.wait import WebDriverWait

#url1="https://www.flipkart.com/"
url3="https://testautomationpractice.blogspot.com/"
driver=webdriver.Chrome()
driver.maximize_window()
# url="http://watir.com/examples/shadow_dom.html"
# driver.get(url)
#implicitly_wait=WebDriverWait(driver,10)
#driver.get(url1)

# shadow_root=driver.find_element("css selector","[id='shadow_host']").shadow_root
# shadow_text=shadow_root.find_element("css selector","[class='info']").text
# print(shadow_text)
#
# nested_shadow=shadow_root.find_element("css selector","[id='nested_shadow_host']").shadow_root
# nested_text=nested_shadow.find_element("css selector","[id='nested_shadow_content']").text
# print(nested_text)
#
# new_shadow_root=driver.find_element("css selector","[id='shadow_host']").shadow_root
# new_shadow_element=new_shadow_root.find_element("css selector","[type='text']")
# new_shadow_element.send_keys("Arpan Shandilya")
# print(new_shadow_element.get_attribute("value"))
# s_dir=os.path.abspath("./screenshot")
# os.makedirs(s_dir,exist_ok=True)
# driver.execute_script("window.scrollTo(0,500);")
#
# driver.save_screenshot(f"{s_dir}/s1.png")
#
# driver.execute_script("window.scrollTo(0,document.body.scrollHeight);")
# driver.save_screenshot(f"{s_dir}/s2.png")
#
# driver.execute_script("window.scrollTo(0,0);")
# driver.save_screenshot(f"{s_dir}/s3.png")
#
#
#
#
#
#
# url2="https://www.wego.co.in/"
# driver.get(url2)
# s_dir=os.path.abspath("./s_wego")
# os.makedirs(s_dir,exist_ok=True)
# driver.execute_script("window.scrollTo(0,500);")
#
# driver.save_screenshot(f"{s_dir}/s1.png")
#
# driver.execute_script("window.scrollTo(0,document.body.scrollHeight);")
# driver.save_screenshot(f"{s_dir}/s2.png")
#
# driver.execute_script("window.scrollTo(0,0);")
# driver.save_screenshot(f"{s_dir}/s3.png")

act=ActionChains(driver)
driver.get(url3)
# file1=r"D:\Python\Selenium-Test\Selenium-Practice\s_wego\s1.png"
# file2=r"D:\Python\Selenium-Test\Selenium-Practice\s_wego\s2.png"
# file3=r"D:\Python\Selenium-Test\Selenium-Practice\s_wego\s3.png"
# choose1=driver.find_element("xpath","//input[@id='singleFileInput']")
# act.scroll_to_element(choose1).perform()
# act.pause(2)
# act.scroll_by_amount(0,200).perform()
# choose1.send_keys(file1)
# btn1=driver.find_element("xpath","//button[text()='Upload Single File']")
# act.pause(3)
# btn1.click()
# choose2=driver.find_element("xpath","//input[@id='multipleFilesInput']")
# choose2.send_keys(file2 +"\n" + file3)
# btn2=driver.find_element("xpath","//button[text()='Upload Multiple Files']")
# act.pause(3)
# btn2.click()
# act.pause(10)
# driver.quit()
#
# click_btn=driver.find_element("xpath","//button[text()='Copy Text']")
# act.double_click(click_btn).perform()
# act.pause(2)
#
# drag=driver.find_element("xpath","//div[@class='ui-widget-content ui-draggable ui-draggable-handle']")
# drop=driver.find_element("xpath","//div[@class='ui-widget-header ui-droppable']")
# act.move_to_element(drag).perform()
# act.pause(2).drag_and_drop(drag,drop).perform()
#
# driver.execute_script("arguments[0].scrollIntoView(true);",drag)
# act.pause(3)
# driver.execute_script("arguments[0].scrollIntoView(false);",drag)
#
# act.pause(4).reset_actions()
# act.pause(3)
# driver.execute_script("window.scrollTo(0,0);")
# act.pause(2)
#
#
# driver.quit()
#
user=driver.find_element("xpath","//input[@id='name']")
user.send_keys("TekPyramidNoida")
