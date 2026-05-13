from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()
options.add_argument("--window-size=1920x1080")
options.add_argument("--verbose")
# options.add_argument("--headless")

browser = webdriver.Chrome(options=options)
browser.get("https://the-internet.herokuapp.com/javascript_alerts")

alert_btn = browser.find_element(By.XPATH, '//*[@id="content"]/div/ul/li[1]/button')
alert_btn.click()

alert_modal = browser.switch_to.alert
alert_text = alert_modal.text
print(alert_text)
alert_modal.accept()  # alert_modal.dismiss() <- klik na Cancel
