#Practice File-22-01-2026 -Arpan Shandilya

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://bstackdemo.com/")
driver.maximize_window()

logo_xpath = driver.find_element(By.XPATH, "//a[@class='Navbar_logo__26S5Y']")
logo_css = driver.find_element(By.CSS_SELECTOR, "a.Navbar_logo__26S5Y")
logo_xpath_contains = driver.find_element(By.XPATH, "//a[contains(@class,'Navbar_logo')]")
logo_css_starts = driver.find_element(By.CSS_SELECTOR, "a[class^='Navbar_logo_']")

offers_xpath_text = driver.find_element(By.XPATH, "//a[text()='Offers']")
offers_xpath_contains = driver.find_element(By.XPATH, "//a[contains(text(),'Offers')]")
offers_css_contains = driver.find_element(By.CSS_SELECTOR, "a[href*='offers']")
offers_css_descendant = driver.find_element(By.CSS_SELECTOR, "ul li a#offers")

orders_xpath_normalize = driver.find_element(By.XPATH, "//a[normalize-space(text())='Orders']")
orders_xpath_starts = driver.find_element(By.XPATH, "//a[starts-with(text(),'Ord')]")
orders_css_ends = driver.find_element(By.CSS_SELECTOR, "a[href$='orders']")

favourites_xpath_parent_child = driver.find_element(By.XPATH, "//ul/li/a[@id='favourites']")
favourites_xpath_following = driver.find_element(By.XPATH, "//a[@id='favourites']/following-sibling::a")
favourites_css_adjacent = driver.find_element(By.CSS_SELECTOR, "#favourites + a")
favourites_css_general = driver.find_element(By.CSS_SELECTOR, "#favourites ~ a")

product_names_xpath = driver.find_elements(By.XPATH, "//div[@class='shelf-item__title']")
product_names_xpath_contains = driver.find_elements(By.XPATH, "//div[contains(@class,'shelf-item__title')]")
product_names_css = driver.find_elements(By.CSS_SELECTOR, "div.shelf-item__title")
product_names_css_starts = driver.find_elements(By.CSS_SELECTOR, "div[class^='shelf-item__title']")

product_prices_xpath_text = driver.find_elements(By.XPATH, "//div[contains(text(),'$')]")
product_prices_xpath_ancestor = driver.find_elements(By.XPATH, "//div[@class='shelf-item']//div[contains(text(),'$')]")
product_prices_css_contains = driver.find_elements(By.CSS_SELECTOR, "div[class*='shelf-item__price']")

iphone_price_xpath_parent = driver.find_element(By.XPATH, "//div[text()='iPhone 12 Mini']/parent::div//div[@class='shelf-item__price']")
iphone_price_xpath_ancestor = driver.find_element(By.XPATH, "//div[contains(text(),'iPhone 12 Mini')]/ancestor::div[@class='shelf-item']//div[@class='shelf-item__price']")
iphone_price_xpath_sibling = driver.find_element(By.XPATH, "//div[text()='iPhone 12 Mini']/following-sibling::div[@class='shelf-item__price']")

first_product_xpath = driver.find_element(By.XPATH, "//div[@class='shelf-item']//div[@class='shelf-item__title']")
first_product_xpath_following = driver.find_element(By.XPATH, "//div[@class='shelf-item'][2]/preceding-sibling::div//div[@class='shelf-item__title']")
first_product_css = driver.find_element(By.CSS_SELECTOR, "div.shelf-item:first-child div.shelf-item__title")

driver.quit()
