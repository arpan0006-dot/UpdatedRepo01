#PRACTICE FILE -04-02-2026 -ARPAN SHANDILYA

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
url = "https://open.spotify.com/?flow_ctx=743cef5e-e2ee-4439-93ba-7597344ffd7f%3A1762196057"
driver.get(url)

wait = WebDriverWait(driver, 10)

wait.until(EC.presence_of_element_located((By.TAG_NAME, "img")))
images = driver.find_elements(By.TAG_NAME, "img")

for img in images:
    link = img.get_attribute("src")
    print(link)

sample_link = wait.until(EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, "Spotify")))
sample_link.click()

wait.until(EC.number_of_windows_to_be(2))

original_window = driver.current_window_handle

for window_handle in driver.window_handles:
    if window_handle != original_window:
        driver.switch_to.window(window_handle)
        break

print(driver.title)

driver.close()
driver.switch_to.window(original_window)

driver.quit()