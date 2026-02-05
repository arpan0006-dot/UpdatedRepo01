#Practice File- Arpan Shandilya- 20-01-2026
from selenium import webdriver

# from selenium import webdriver
#
# driver1=webdriver.Chrome()
# url1="https://practicetestautomation.com/"
# driver1.get(url1)
# driver1.maximize_window()
# driver1.implicitly_wait(20)
#
# driver1.find_element("partial link text","Practice").click()
# print(driver1.title)
# ele=driver1.find_element("xpath","//a[contains(.,'Test Login Page')]")
# ele.click()
# print(ele.is_displayed())
# print(ele.is_enabled())
# print(ele.tag_name)
# print(ele.size)
# ele.click()
# print(driver1.title)
#
# username=driver1.find_element("css selector","input#username")
# print(username.is_displayed())
# print(username.is_enabled())
# print(username.tag_name)
# print(username.size)
# username.send_keys("student")
#
# password=driver1.find_element("css selector","input#password")
# print(password.is_displayed())
# print(password.is_enabled())
# print(password.tag_name)
# print(password.size)
# password.send_keys("Password123")
#
# login_btn=driver1.find_element("css selector","button#submit")
# print(login_btn.is_displayed())
# print(login_btn.is_enabled())
# print(login_btn.tag_name)
# print(login_btn.size)
# login_btn.click()
#
# print(driver1.title)
#
# menu=driver1.find_element("css selector","ul#menu-primary-items")
# print(menu.is_displayed())
# print(menu.is_enabled())
# print(menu.tag_name)
# print(menu.size)
#
# links=driver1.find_elements("css selector","ul#menu-primary-items li a")
# for l in links:
#     print(l.text)
#     print(l.is_displayed())
#     print(l.is_enabled())
#     print(l.tag_name)
#     print(l.size)
#
# driver1.find_element("css selector","a[href*='practice-test-exceptions']").click()
# print(driver1.title)
#
# driver1.back()
# print(driver1.title)
#
# driver1.find_element("css selector","a[href*='practice-test-logout']").click()
# print(driver1.title)
#
# driver1.find_element("css selector","a[href='/']").click()
# print(driver1.title)
#
# footer_links=driver1.find_elements("css selector","footer a")
# for f in footer_links:
#     print(f.text)
#     print(f.is_displayed())
#     print(f.is_enabled())
#     print(f.tag_name)
#     print(f.size)
#
# driver1.quit()
#


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver2 = webdriver.Chrome()
url2 = "https://online.kfc.co.in/"
driver2.get(url2)
driver2.maximize_window()

wait = WebDriverWait(driver2, 20)

wait.until(EC.title_contains("KFC"))
print(driver2.title)

menu_button=wait.until(EC.element_to_be_clickable(("link text","Menu")))
print(menu_button.is_displayed(), menu_button.is_enabled(), menu_button.tag_name, menu_button.size)
menu_button.click()

start_order=wait.until(EC.element_to_be_clickable(("link text","Start Order")))
start_order.click()

print(start_order.is_displayed(), start_order.is_enabled(), start_order.tag_name, start_order.size)


first_suggestion = wait.until(EC.element_to_be_clickable((By.XPATH, "(//ul[contains(@class,'suggestions')]/li)[1]")))
print(first_suggestion.is_displayed(), first_suggestion.is_enabled(), first_suggestion.tag_name, first_suggestion.size)
first_suggestion.click()

wait.until(EC.text_to_be_present_in_element((By.XPATH, "//span[contains(@class,'location-display')]"), "Mumbai"))
print(driver2.title)

menu_chicken_buckets = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@href,'/menu/chicken-buckets')]")))
print(menu_chicken_buckets.is_displayed(), menu_chicken_buckets.is_enabled(), menu_chicken_buckets.tag_name, menu_chicken_buckets.size)
menu_chicken_buckets.click()

wait.until(EC.title_contains("CHICKEN BUCKETS"))
print(driver2.title)

back_home = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='/']")))
print(back_home.is_displayed(),back_home.is_enabled(),back_home.tag_name,back_home.size)
back_home.click()

wait.until(EC.title_contains("KFC"))
print(driver2.title)

offers = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@href,'/offers')]")))
print(offers.is_displayed(), offers.is_enabled(), offers.tag_name, offers.size)
offers.click()

wait.until(EC.title_contains("Offers"))
print(driver2.title)

back_home2 = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='/']")))
print(back_home2.is_displayed(), back_home2.is_enabled(), back_home2.tag_name, back_home2.size)
back_home2.click()

wait.until(EC.title_contains("KFC"))
print(driver2.title)

menu_box_meals = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@href,'/menu/box-meals')]")))
print(menu_box_meals.is_displayed(), menu_box_meals.is_enabled(), menu_box_meals.tag_name, menu_box_meals.size)
menu_box_meals.click()

wait.until(EC.title_contains("BOX MEALS"))
print(driver2.title)

driver2.back()
wait.until(EC.title_contains("KFC"))
print(driver2.title)

menu_burgers = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@href,'/menu/burgers')]")))
print(menu_burgers.is_displayed(), menu_burgers.is_enabled(), menu_burgers.tag_name, menu_burgers.size)
menu_burgers.click()

wait.until(EC.title_contains("BURGERS"))
print(driver2.title)

driver2.back()
wait.until(EC.title_contains("KFC"))
print(driver2.title)

track_order = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@href,'/track-order')]")))
print(track_order.is_displayed(), track_order.is_enabled(), track_order.tag_name, track_order.size)
track_order.click()

wait.until(EC.title_contains("Track"))
print(driver2.title)

driver2.back()
wait.until(EC.title_contains("KFC"))
print(driver2.title)

help_us = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@href,'/help')]")))
print(help_us.is_displayed(), help_us.is_enabled(), help_us.tag_name, help_us.size)
help_us.click()

wait.until(EC.title_contains("Help"))
print(driver2.title)

driver2.back()
wait.until(EC.title_contains("KFC"))
print(driver2.title)

about_us = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@href,'/about-kfc')]")))
print(about_us.is_displayed(), about_us.is_enabled(), about_us.tag_name, about_us.size)
about_us.click()

wait.until(EC.title_contains("About"))
print(driver2.title)

driver2.back()
wait.until(EC.title_contains("KFC"))
print(driver2.title)

driver2.back()
wait.until(EC.title_contains("KFC"))
print(driver2.title)

privacy=wait.until(EC.element_to_be_clickable((By.XPATH,"//a[contains(@href,'/privacy')]")))
print(privacy.is_displayed(), privacy.is_enabled(), privacy.tag_name, privacy.size)
privacy.click()

wait.until(EC.title_contains("Privacy"))
print(driver2.title)

driver2.back()
wait.until(EC.title_contains("KFC"))
print(driver2.title)


driver2.quit()

