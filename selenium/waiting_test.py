from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

options = Options()
options.add_argument("--window-size=1920x1080")
options.add_argument("--verbose")

driver = webdriver.Chrome(options=options)
driver.get("https://the-internet.herokuapp.com/add_remove_elements/")

driver.implicitly_wait(10)  # not waiting 10, only needed time

addElement = driver.find_element(By.XPATH, '//*[@id="content"]/div/button')
addElement.click()

driver.implicitly_wait(30)

# deleteBtn = driver.find_element(By.CSS_SELECTOR, ".added-manually")
# print(deleteBtn.text)

WebDriverWait(driver, 5).until(
    EC.text_to_be_present_in_element(
        # element filtration
        (By.CLASS_NAME, "added-manually"),
        # expected text
        "Delete",
    )
)
