import time
from types import TracebackType
from typing import Type

import booking.constants as const

from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

options = Options()
options.add_argument("--window-size=1920x1080")


class Booking(webdriver.Chrome):
    def __init__(self, options, teardown=False):
        self.teardown = teardown
        super(Booking, self).__init__(options=options)
        self.maximize_window()

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ):
        if self.teardown:
            self.quit()
            # return super().__exit__(exc_type, exc, traceback)

    def land_first_page(self):
        self.get(const.BASE_URL)

    def hide_cookies_banner(self):
        try:
            WebDriverWait(self, 10).until(
                EC.visibility_of_element_located(
                    (By.XPATH, '//*[@id="onetrust-consent-sdk"]')
                )
            )

            cookies_accept = self.find_element(By.ID, "onetrust-accept-btn-handler")
            cookies_accept.click()
        except TimeoutException as error:
            print(error.msg)

    def hide_register(self):
        try:
            WebDriverWait(self, 10).until(
                EC.visibility_of_element_located((By.XPATH, const.DIALOG))
            )
            close_btn = self.find_element(By.XPATH, const.CLOSE_DIALOG)
            close_btn.click()
        except TimeoutException as error:
            print(error.msg)

    def select_place(self, place):
        input = self.find_element(By.NAME, "ss")
        input.clear()
        input.send_keys(place)
        try:
            WebDriverWait(self, 10).until(
                EC.visibility_of_element_located((By.ID, "autocomplete-results"))
            )
            print("Funguje!")
            first_option = self.find_element(By.XPATH, const.FIRST_OPTION)
            first_option.click()
        except Exception as error:
            print(error.msg)

    def apply_start_rating(self, star_value):
        star_filtration_box = self.find_element("filter_class")
        star_child_elements = star_filtration_box.find_element("*")

        for star_element in star_child_elements:
            if (
                str(star_element.get_attribute("innerHTML")).strip()
                == f"{star_value} stars"
            ):
                star_element.click()
