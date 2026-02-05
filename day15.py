#PRACTICE FILE -24-01-2026 -ARPAN SHANDILYA

# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# dr3=webdriver.Edge()
# url3="https://testautomationpractice.blogspot.com/"
# dr3.get(url3)
# dr3.maximize_window()
#
# wait=WebDriverWait(dr3,15)
# actions=ActionChains(dr3)
#
# print(dr3.title)
#
# dbl_btn=wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(text(),'Copy Text')]")))
# dr3.execute_script("arguments[0].scrollIntoView({block: 'center'});", dbl_btn)
# actions.double_click(dbl_btn).perform()
#
# field1=wait.until(EC.visibility_of_element_located((By.ID,"field1")))
# field2=wait.until(EC.visibility_of_element_located((By.ID,"field2")))
#
# actions.click(field1).send_keys("Selenium").perform()
# actions.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
# actions.key_down(Keys.CONTROL).send_keys("c").key_up(Keys.CONTROL).perform()
# actions.click(field2).key_down(Keys.CONTROL).send_keys("v").key_up(Keys.CONTROL).perform()
#
# drag=wait.until(EC.visibility_of_element_located((By.ID,"draggable")))
# drop=wait.until(EC.visibility_of_element_located((By.ID,"droppable")))
# dr3.execute_script("arguments[0].scrollIntoView({block: 'center'});", drag)
# actions.drag_and_drop(drag,drop).perform()
#
# Slider Section - Using a more direct CSS selector
# Added a tiny sleep because jQuery sliders often fail if moved too fast after appearing
# time.sleep(2)
# slider_handle = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#slider span")))
# dr3.execute_script("arguments[0].scrollIntoView({block: 'center'});", slider_handle)
# actions.drag_and_drop_by_offset(slider_handle, 80, 0).perform()
#
# input_box=wait.until(EC.visibility_of_element_located((By.ID,"name")))
# dr3.execute_script("arguments[0].scrollIntoView({block: 'center'});", input_box)
# actions.click(input_box).send_keys("ActionChains Test").perform()
#
# actions.send_keys(Keys.TAB).send_keys("TAB Navigation").perform()
#
# print("Final Title: " + dr3.title)
#
# dr3.quit()
# --------------------------------------------------


dr3=webdriver.Edge()
url6="https://bstackdemo.com/"
dr3.get(url6)
dr3.maximize_window()

wait=WebDriverWait(dr3,15)
actions=ActionChains(dr3)

wait.until(EC.title_contains("StackDemo"))
print(dr3.title)

apple_filter=wait.until(EC.element_to_be_clickable((By.XPATH,"//span[contains(text(), 'Apple')]")))
actions.move_to_element(apple_filter).click().perform()

actions.send_keys(Keys.ESCAPE).perform()

first_product=wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,"div.shelf-item")))
actions.move_to_element(first_product).perform()

buy_button=wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,".shelf-item__buy-btn")))
actions.move_to_element(buy_button).click().perform()

actions.move_to_element(buy_button).perform()

actions.context_click(first_product).perform()

actions.double_click(first_product).perform()

body=wait.until(EC.visibility_of_element_located((By.TAG_NAME,"body")))
actions.drag_and_drop_by_offset(body,20,0).perform()

print(dr3.title)

dr3.quit()