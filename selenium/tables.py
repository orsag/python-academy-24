from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()
options.add_argument("--window-size=1920x1080")
options.add_argument("--verbose")
# options.add_argument("--headless")

browser = webdriver.Chrome(options=options)
browser.get("https://cosmocode.io/automation-practice-webtable/")

# Tables
browser.execute_script("window.scrollTo(0, 700)")
table = browser.find_element(By.ID, "countries")
rows = table.find_elements(By.TAG_NAME, "tr")
row_count = len(rows)
target_value = "Euro"
for row in rows:
    row_cells = row.find_elements(By.TAG_NAME, "td")
    if row_cells[3].text == target_value:
        print(f"Country: {row_cells[1].text} \t\tCapital: {row_cells[2].text}")


#   for item in row_cells:
#       if target_value in item.text:
#           print(f"Country: {row_cells[1].text} capital: {row_cells[2].text}")
#           break

browser.close()
