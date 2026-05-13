from datetime import datetime, timedelta

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

options = Options()
options.add_argument("--window-size=1920x1080")
options.add_argument("--verbose")
# options.add_argument("--headless")

browser = webdriver.Chrome(options=options)
browser.get("https://globalsqa.com/demo-site/datepicker/")

iframe = browser.find_element(
    By.XPATH, "//*[@id='post-2661']/div[2]/div/div/div[1]/p/iframe"
)

browser.switch_to.frame(iframe)

input = browser.find_element(By.XPATH, "//*[@id='datepicker']")

input.click()  # opens datepicker

current_date = datetime.now()
next_date = current_date + timedelta(days=1)
formatted_date = next_date.strftime("%m/%d/%y")
input.send_keys(formatted_date + Keys.TAB)

# SELECT
month_dropdown = browser.find_element(By.XPATH, "//*[@id='datepicker']")
select = Select(month_dropdown)
select.select_by_value(f"1/2024")

# MOUSE HOWER HANDLING
menu_element = browser.find_element(By.CSS_SELECTOR, ".nav")
hidden_submenu = browser.find_element(By.CSS_SELECTOR, ".nav #submenu1")
ActionChains(browser).move_to_element(menu_element).click(hidden_submenu).perform()


browser.close()
