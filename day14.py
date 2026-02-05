# PRACTICE FILE -23-01-2026 -ARPAN SHANDILYA
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver=webdriver.Chrome()
url="https://testautomationpractice.blogspot.com/"
driver.get(url)
driver.maximize_window()

wait=WebDriverWait(driver,10)

print(driver.title)

alert_btn=wait.until(EC.element_to_be_clickable((By.ID,"alertBtn")))
alert_btn.click()

alert=wait.until(EC.alert_is_present())
print(alert.text)
alert.accept()

confirm_btn=wait.until(EC.element_to_be_clickable((By.ID,"confirmBtn")))
confirm_btn.click()

alert=wait.until(EC.alert_is_present())
print(alert.text)
alert.dismiss()

prompt_btn=wait.until(EC.element_to_be_clickable((By.ID,"promptBtn")))
prompt_btn.click()

alert=wait.until(EC.alert_is_present())
print(alert.text)
alert.send_keys("Selenium Practice")
alert.accept()

print(driver.title)

driver.quit()
