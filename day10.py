# PRACTICE FILE- 19-01-2026 -ARPAN SHANDILYA

from selenium import webdriver
from selenium.webdriver.common.by import By

dr1=webdriver.Chrome()
url1="https://beardo.in/"
dr1.get(url1)
dr1.maximize_window()
dr1.implicitly_wait(22)

print(dr1.title)

ele=dr1.find_element(By.LINK_TEXT,"SHOP")
ele.click()
print(dr1.title)
dr1.back()
print(dr1.title)

ele=dr1.find_element(By.LINK_TEXT,"BEARD")
ele.click()
print(dr1.title)
dr1.back()

ele=dr1.find_element(By.LINK_TEXT,"HAIR")
ele.click()
print(dr1.title)
dr1.back()

ele=dr1.find_element(By.LINK_TEXT,"SKIN")
ele.click()
print(dr1.title)
dr1.back()

ele=dr1.find_element(By.LINK_TEXT,"PERFUMES")
ele.click()
print(dr1.title)
dr1.back()

ele=dr1.find_element(By.LINK_TEXT,"GROOMING KITS")
ele.click()
print(dr1.title)
dr1.back()

search=dr1.find_element(By.XPATH,"//input[@type='search']")
search.send_keys("Beard Oil")

btn=dr1.find_element(By.XPATH,"//button[@type='submit']")
btn.click()
print(dr1.title)

items=dr1.find_elements(By.XPATH,"//a[contains(@href,'products')]")
for i in items[:5]:
    print(i.text)

items[0].click()
print(dr1.title)
dr1.back()

ele=dr1.find_element(By.XPATH,"//a[contains(text(),'Best Sellers')]")
ele.click()
print(dr1.title)
dr1.back()

ele=dr1.find_element(By.XPATH,"//a[contains(text(),'New Launches')]")
ele.click()
print(dr1.title)
dr1.back()

ele=dr1.find_element(By.XPATH,"//a[contains(text(),'Combos')]")
ele.click()
print(dr1.title)
dr1.back()

footer_links=dr1.find_elements(By.XPATH,"//footer//a")
for f in footer_links[:10]:
    print(f.text)

ele=dr1.find_element(By.XPATH,"//a[text()='About Us']")
ele.click()
print(dr1.title)
dr1.back()

ele=dr1.find_element(By.XPATH,"//a[text()='Contact Us']")
ele.click()
print(dr1.title)
dr1.back()

ele=dr1.find_element(By.XPATH,"//a[text()='Privacy Policy']")
ele.click()
print(dr1.title)
dr1.back()

ele=dr1.find_element(By.XPATH,"//a[text()='Terms & Conditions']")
ele.click()
print(dr1.title)
dr1.back()

dr1.execute_script("window.scrollTo(0,document.body.scrollHeight)")
dr1.execute_script("window.scrollTo(0,0)")

menu_items=dr1.find_elements(By.XPATH,"//nav//a")
for m in menu_items:
    print(m.text)

dr1.refresh()
print(dr1.title)

dr1.get("https://beardo.in/collections/perfumes")
print(dr1.title)

perfumes=dr1.find_elements(By.XPATH,"//a[contains(@href,'products')]")
for p in perfumes[:3]:
    p.click()
    print(dr1.title)
    dr1.back()

dr1.get("https://beardo.in/collections/beard-care")
print(dr1.title)

beard_items=dr1.find_elements(By.XPATH,"//a[contains(@href,'products')]")
for b in beard_items[:3]:
    b.click()
    print(dr1.title)
    dr1.back()

dr1.get("https://beardo.in/collections/hair-care")
print(dr1.title)

hair_items=dr1.find_elements(By.XPATH,"//a[contains(@href,'products')]")
for h in hair_items[:3]:
    h.click()
    print(dr1.title)
    dr1.back()

dr1.get("https://beardo.in/collections/skin-care")
print(dr1.title)

skin_items=dr1.find_elements(By.XPATH,"//a[contains(@href,'products')]")
for s in skin_items[:3]:
    s.click()
    print(dr1.title)
    dr1.back()

print("checking beardo completed")
dr1.quit()
