import json

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()
options.add_argument("--window-size=1920x1080")
options.add_argument("--verbose")
# options.add_argument("--headless")

with open("testdata.json", "r") as file:
    test_data = json.load(file)

for data in test_data["users"]:
    browser = webdriver.Chrome(options=options)
    browser.get("https://saucedemo.com")
    browser.implicitly_wait(5)
    username_field = browser.find_element(By.ID, "user-name").send_keys(
        data["user_name"]
    )
    password_field = browser.find_element(By.ID, "password").send_keys(data["password"])
    browser.quit()
