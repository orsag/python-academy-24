import requests

API_KEY = "DJFSHKJSDBFKBDOF390U204U2JKDSJAKDSB"
BASE_URL = f"https://api.freecurrencyapi.com/v1/latest?apikey={API_KEY}"
CURRENCIES = ["USD", "CAD", "EUR", "AUD"]


def convert_currency(base):
    currencies = ",".join(CURRENCIES)
    url = f"{BASE_URL}&base_currency={base}&currencies={currencies}"

    try:
        response = requests.get(url)
        data = response.json()
        return data["data"]
    except Exception:
        print("Invalid currency")
        return None


while True:
    base = input("Enter base currency (q for quit): ").upper()
    if base == "Q":
        break
    data = convert_currency(base)
    if not data:
        continue
    del data[base]
    for key, value in data.items():
        print(f"{key}: {value}")
