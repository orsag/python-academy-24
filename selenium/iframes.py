import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()
options.add_argument("--window-size=1920x1080")
options.add_argument("--verbose")
# options.add_argument("--headless")

browser = webdriver.Chrome(options=options)
browser.get("https://the-internet.herokuapp.com/iframe")

# inside iframe content
iframe = browser.find_element(By.ID, "mce_0_ifr")
browser.switch_to.frame(iframe)

text_editor = browser.find_element(By.ID, "tinymce")
text_editor.clear()
text_editor.send_keys("This is Selenium generated text")
time.sleep(5)

# out of inframe content, must go back
browser.switch_to.default_content()
link_element = browser.find_element(By.TAG_NAME, "a")
link_element.click()

# Nested frames <frameset>
browser.switch_to.new_window()
browser.get("https://the-internet.herokuapp.com/nested_frames")
browser.switch_to.frame("frame-top")
# switch to middle frame
browser.switch_to.frame("frame-middle")

content = browser.find_element(By.ID, "content")
print(content.text)

# out of inframe content, must go back
browser.switch_to.default_content()
browser.close()
