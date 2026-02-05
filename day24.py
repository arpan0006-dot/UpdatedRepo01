#PRACTICE FILE -05-02-2026 -ARPAN SHANDILYA

from selenium import webdriver
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import os
from selenium.common.exceptions import WebDriverException

driver=webdriver.Edge()
driver.get("https://www.amazon.in/?&tag=googhydrabk1-21&ref=pd_sl_6o3s351fev_e&adgrpid=150668181581&hvpone=&hvptwo=&hvadid=674842289449&hvpos=&hvnetw=g&hvrand=11472102522634534259&hvqmt=e&hvdev=c&hvdvcmdl=&hvlocint=&hvlocphy=9061660&hvtargid=kwd-300061672064&hydadcr=5621_2359492&gad_source=1")
driver.maximize_window()
wait=WebDriverWait(driver,30)


# pincode=wait.until(EC.element_to_be_clickable(("xpath","//span[@id='glow-ingress-line1']")))
# pincode.click()
sc=os.path.abspath("./screenshot")
os.makedirs(sc,exist_ok=True)
# pincode.screenshot(f"{sc}\\sc1.png")
# pin_Feild=wait.until(EC.visibility_of_element_located(("css selector","input[id='GLUXZipUpdateInput']")))
# pin_Feild.send_keys("284003")
# driver.save_screenshot(f"{sc}\\sc2.png")
# pin_click=wait.until(EC.element_to_be_clickable(("css selector","input[class='a-button-input'][type='submit'][aria-labelledby='GLUXZipUpdate-announce']")))
# pin_click.click()
#

try:
    pincode = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@id='glow-ingress-line1']")))
    pincode.click()
except WebDriverException as e:
    driver.save_screenshot(f"{sc}/fail_pincode_click.png")
    print(f"Failed to click pincode link: {e}")
    driver.quit()


try:
    pin_Feild = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[id='GLUXZipUpdateInput']")))
    pin_Feild.send_keys("284003")
except WebDriverException as e:
    driver.save_screenshot(f"{sc}/fail_pinfield_input.png")
    print(f"Failed to enter pincode: {e}")
    driver.quit()

try:
    pin_click = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[class='a-button-input'][type='submit'][aria-labelledby='GLUXZipUpdate-announce']")))
    pin_click.click()
except WebDriverException as e:
    driver.save_screenshot(f"{sc}/fail_pin_submit.png")
    print(f"Failed to submit pincode: {e}")
    driver.quit()


class ButtonNotClickable(Exception):
    pass

try:
    todays_deals=wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,"a[data-csa-c-id='mf81sp-jledck-kz3rmx-5ycf5h']")))
    todays_deals.click()
except ButtonNotClickable as e:
    driver.save_screenshot(f"{sc}/fail_button_not_click.png")
    driver.quit()




