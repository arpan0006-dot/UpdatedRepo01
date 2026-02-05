#PRACTICE FILE -17-01-2026 - ARPAN SHANDILYA
from selenium.webdriver.support.ui import Select
from selenium import webdriver
from time import sleep

# dr3=webdriver.Firefox()
# url3="https://pythonscraping.com/"
# dr3.get(url3)
# dr3.maximize_window()
#
# e1=dr3.find_element("xpath","")

dr4=webdriver.Chrome()
url4="https://testautomationpractice.blogspot.com/"
dr4.get(url4)
dr4.maximize_window()

dropdown=dr4.find_element("id","country")
print(dropdown.tag_name)
option_list=Select(dropdown)

all=option_list.options
for i in all:
    print(i)
    print(i.text)

option_list.select_by_index(1)
print(option_list.first_selected_option.text)
option_list.select_by_index(2)
print(option_list.first_selected_option.text)
option_list.select_by_index(4)
print(option_list.first_selected_option.text)
option_list.select_by_index(3)
print(option_list.first_selected_option.text)
option_list.select_by_index(5)
print(option_list.first_selected_option.text)
option_list.select_by_index(7)
print(option_list.first_selected_option.text)
option_list.select_by_visible_text("India")
print(option_list.first_selected_option.text)



dr4.quit()