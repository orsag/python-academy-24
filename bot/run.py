from booking.booking import Booking

from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)

with Booking(options=chrome_options) as bot:
    bot.land_first_page()

    bot.hide_cookies_banner()

    bot.hide_register()

    bot.select_place("Donovaly")
