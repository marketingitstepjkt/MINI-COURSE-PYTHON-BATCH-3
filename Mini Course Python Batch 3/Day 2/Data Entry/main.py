# 1. Import library
import time

from openpyxl import load_workbook
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Cek file excel dulu
file_excel = load_workbook(filename="D:\Mini Course Python Batch 3\Day 2\Data Entry\data.xlsx")

sheet_range = file_excel["Sheet1"]

# 2. Setup browser > direct ke website tujuan
browser = webdriver.Chrome()

browser.get("https://demoqa.com/webtables")
browser.maximize_window()

# Kita tunggu semua elemen muncul
browser.implicitly_wait(10)

# 3. Mulai looping
baris = 2

while baris <= len(sheet_range["A"]):
    first_name = sheet_range["A" + str(baris)].value
    last_name = sheet_range["B" + str(baris)].value
    email = sheet_range["C" + str(baris)].value
    age = sheet_range["D" + str(baris)].value
    salary = sheet_range["E" + str(baris)].value
    department = sheet_range["F" + str(baris)].value

    # Handle add button
    add_button = browser.find_element(By.ID, "addNewRecordButton")
    add_button.click()

    # Check kondisi sesuai data
    try:
        WebDriverWait(browser, 10).until(EC.visibility_of_element_located((By.ID, "registration-form-modal")))

        browser.find_element(By.ID, "firstName").send_keys(first_name)
        browser.find_element(By.ID, "lastName").send_keys(last_name)
        browser.find_element(By.ID, "userEmail").send_keys(email)
        browser.find_element(By.ID, "age").send_keys(age)
        browser.find_element(By.ID, "salary").send_keys(salary)
        browser.find_element(By.ID, "department").send_keys(department)
        browser.find_element(By.ID, "submit").click()

    except TimeoutException:
        print("Website error")
        break

    # Hentikan proses selama 1 detik
    time.sleep(1)

    print(f"Data ke- {baris} sudah selesai terinput, namanya {first_name}")
    baris = baris + 1

print("Selesai")


