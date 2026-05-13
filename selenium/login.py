from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

username = "standard_user"
password = "secret_sauce"

options = Options()
options.add_argument("--window-size=1920x1080")
options.add_argument("--verbose")

browser = webdriver.Chrome(options=options)
browser.get("https://saucedemo.com/")

username_field = browser.find_element(By.ID, "user-name")
password_field = browser.find_element(By.ID, "password")

username_field.send_keys(username)
password_field.send_keys(password)

login_button = browser.find_element(By.ID, "login-button")
assert not login_button.get_attribute("disabled")

login_button.click()

success_element = browser.find_element(By.CSS_SELECTOR, ".title")
assert success_element.text == "Products"
