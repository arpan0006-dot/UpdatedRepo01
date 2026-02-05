# PRACTICE FILE -22-01-2026 -ARPAN SHANDILYA

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

d1=webdriver.Chrome()
d1.maximize_window()


url1="https://www.coursera.org/"
url2="https://www.irctc.co.in/nget/train-search"
url3="https://www.myntra.com/"
url4="https://www.purplle.com/"
url5="https://online.kfc.co.in/"
url6="https://www.google.com/"
url7="https://www.dominos.co.in/"
url8="https://www.anytimefitness.co.in/"

d1.get(url1)
main_window=d1.current_window_handle
print("Main Window Title:",d1.title)

d1.switch_to.new_window("tab")
d1.get(url2)
print(d1.title)

d1.switch_to.new_window("tab")
d1.get(url3)
print(d1.title)

d1.switch_to.new_window("tab")
d1.get(url4)
print(d1.title)

d1.switch_to.new_window("window")
d1.get(url5)
print(d1.title)

d1.switch_to.new_window("window")
d1.get(url6)
print(d1.title)

d1.switch_to.new_window("tab")
d1.get(url7)
print(d1.title)

d1.switch_to.new_window("window")
d1.get(url8)
print(d1.title)

handles=d1.window_handles
print("Total Windows:",len(handles))

d1.switch_to.window(handles[0])
print("Index 0:",d1.title)

d1.switch_to.window(handles[1])
print("Index 1:",d1.title)

d1.switch_to.window(handles[2])
print("Index 2:",d1.title)

d1.switch_to.window(handles[3])
print("Index 3:",d1.title)

d1.switch_to.window(handles[4])
print("Index 4:",d1.title)

d1.switch_to.window(handles[5])
print("Index 5:",d1.title)

d1.switch_to.window(handles[6])
print("Index 6:",d1.title)

d1.switch_to.window(handles[7])
print("Index 7:",d1.title)

d1.switch_to.window(main_window)
print("Main Window:",d1.title)

for h in handles:
    d1.switch_to.window(h)
    print("Window:",d1.current_window_handle)
    print("Title:",d1.title)

d1.switch_to.window(handles[-1])
print("Last Window:",d1.title)

d1.switch_to.window(handles[0])
print("Active Window:",d1.title)

d1.switch_to.window(handles[2])
print("Active Window:",d1.title)
print("Closed Window:",d1.title)
d1.close()

print(f"Active Window:",d1.current_window_handle)
print(f"Current url:",d1.current_url)

d1.quit()


