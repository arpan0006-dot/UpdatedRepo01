# PRACTICE FILE -27-01-2026 -ARPAN SHANDILYA

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as E

d1=webdriver.Chrome()
d1.get("https://testautomationpractice.blogspot.com/")
d1.maximize_window()
wait=WebDriverWait(d1,20)

# ele1=d1.find_element("css selector","input[id=datepicker]")
# wait.until(E.element_to_be_clickable(("css selector","input[id=datepicker]")))
# y="2027"
# m="08"
# d="30"
#
#
# while True:
#     month_year=d1.find_element("class name","ui-datepicker-title").text
#     if m in month_year and y in month_year:
#         break
#     else:
#         wait.until(E.element_to_be_clickable(("css selector","a[title='Next']"))).click()
#
# d1.find_element("css selector","a[data-date='16']").click()
# d1.quit()
#
#
wait.until(E.element_to_be_clickable(("id","datepicker"))).click()

target_year="2027"
target_month="August"
target_day="30"

while True:
    month_year=wait.until(E.visibility_of_element_located(("class name","ui-datepicker-title"))).text
    if target_month in month_year and target_year in month_year:
        break
    else:
        wait.until(E.element_to_be_clickable(("xpath","//a[@title='Next']"))).click()

wait.until(E.element_to_be_clickable(("xpath",f"//a[@data-date='{target_day}']"))).click()

start_date=wait.until(E.element_to_be_clickable(("id","start-date")))
start_date.clear()
start_date.send_keys("08/15/2026")

end_date=wait.until(E.element_to_be_clickable(("id","end-date")))
end_date.clear()
end_date.send_keys("08/5/2026")


hdate=wait.until(E.element_to_be_clickable(("id","datepicker2")))
hdate.send_keys("2026-09-10")



d1.quit()


