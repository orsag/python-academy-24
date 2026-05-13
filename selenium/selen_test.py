# python3 -m pip install selenium
import time

import requests

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select

# This is not needed if chromedriver is already on your path:
chromedriver_path = "/Users/simon/bin/chromedriver"

# Login page
# https://opensource-demo.orangehrmlive.com/web/index.php/auth/login

options = Options()
options.add_argument("--window-size=1920x1080")
options.add_argument("--verbose")
# options.add_argument("--headless")

browser = webdriver.Chrome(options=options)
browser.get("https://selenium.dev/")

# Browser commands
# driver.maximize_window()
# browser.minimize_window()
# browser.fullscreen_window()
# time.sleep(5)
# browser.back()
# browser.refresh()

# Viewport size - mobile testing
viewports = [(1024, 768), (640, 480)]
browser.set_window_size(viewports[0][0], viewports[0][1])

# Checkbox handling
checked_count = 0
browser.execute_script("window.scrollTo(0, document.body.scrollHeight);")
checkboxes = browser.find_element(By.XPATH, "//input[@type='checkbox']")
for checkbox in checkboxes:
    checkbox.send_keys(Keys.SPACE)
    if checkbox.is_selected():
        checked_count += 1

# Dropdown / Select
select_element = browser.find_element(By.ID, "dropdown")
select = Select(select_element)
# select option by index / value / visible_text
select.select_by_index(0)
select.select_by_value("value0")
option_count = len(select.options)

# Find broken links
all_links = browser.find_elements(By.TAG_NAME, "a")
print(f"Total number links: {len(all_links)}")
for link in all_links:
    href = link.get_attribute("href")
    response = requests.get(href)
    if response.status_code >= 400:
        print(f"Broken link: {href} | Status code: {response.status_code}")

# Find broken images
all_images = browser.find_elements(By.TAG_NAME, "img")
broken_images = []
for image in all_images:
    src = image.get_attribute("src")
    if src:
        response = requests.get(src)
        if response.status_code != 200:
            broken_images.append(src)
            print(f"Broken image found: {src}")

# Switch browser TABS
browser.switch_to.new_window()
browser.get("https://www.google.sk")
tabs_counter = len(browser.window_handles)
current_tab = browser.current_window_handle
if current_tab != browser.window_handles[0]:
    browser.switch_to.window(browser.window_handles[0])


title = browser.title
assert "Selenium" in title

# print(driver.find_element(By.ID, "news_box").text)
browser.close()
