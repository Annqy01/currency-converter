import requests

API_BASE = "https://open.er-api.com/v6/latest/"
SUPPORTED_CURRENCIES = ["GBP", "EUR", "USD", "PLN", "JPY"]

print("=== Currency Converter ===")
print("Supported currencies:", ", ".join(SUPPORTED_CURRENCIES))
print("Press Enter on amount to quit.")
print()

while True:
    amount_text = input("Amount: ").strip()
    if amount_text == "":
        print("Goodbye.")
        break

    try:
        amount = float(amount_text)
        if amount <= 0:
            print("Please enter a positive number.\n")
            continue
    except ValueError:
        print("Please enter a valid number.\n")
        continue

    from_curr = input("From currency: ").strip().upper()
    if from_curr not in SUPPORTED_CURRENCIES:
        print("Please choose one of:", ", ".join(SUPPORTED_CURRENCIES), "\n")
        continue

    to_curr = input("To currency: ").strip().upper()
    if to_curr not in SUPPORTED_CURRENCIES:
        print("Please choose one of:", ", ".join(SUPPORTED_CURRENCIES), "\n")
        continue

    if from_curr == to_curr:
        print(f"{amount:.2f} {from_curr} = {amount:.2f} {to_curr}\n")
        continue

    print("Converting...")

    url = API_BASE + from_curr

    try:
        response = requests.get(url, timeout=5)
        data = response.json()

        # Check for API failure
        if data.get("result") != "success":
            print("Could not get exchange rates. Please try again.\n")
            continue

        rates = data.get("rates", {})
        rate = rates.get(to_curr)

        if rate is None:
            print("Currency not available.\n")
            continue

        converted = amount * rate
        print(f"{amount:.2f} {from_curr} = {converted:.2f} {to_curr}\n")

    except Exception:
        print("Something went wrong. Please try again.\n")
