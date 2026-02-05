# PRACTICE FILE -28-01-2026 -ARPAN SHANDILYA

from selenium import webdriver
import os
from selenium.webdriver.common import action_chains


driver=webdriver.Chrome()
url="https://testautomationpractice.blogspot.com/"
driver.get(url)

sample_path1=os.path.abspath("file1.txt")
sample_path2=os.path.abspath("file2.txt")
sample_path3=os.path.abspath("file3.txt")

with open(sample_path1,"w") as f1:
    f1.write("this is file 1")

print("File 1 generated")
with open(sample_path2,"w") as f2:
    f2.write("this is file 2")
print("File 2 generated")

with open(sample_path3,"w") as f3:
    f3.write("this is file 3")

print("File 3 generated")

file_up=driver.find_element("id","singleFileInput")
file_up.send_keys(sample_path1)
up_button=driver.find_element("xpath","//button[text()='Upload Single File']")
up_button.click()




































































































































#



























































































#-----------------------------------