# Currency Converter (Python)

A simple command-line currency converter written in Python.  
It uses a free public exchange-rate API to convert between currencies.

## Supported currencies
GBP, EUR, USD, PLN, JPY

## How to run

1. Install the requests library:
   pip install requests

2. Run the script:
   python3 currency_converter.py

## How it works
- The program asks the user for an amount and two currency codes.
- It fetches the latest exchange rate from the open.er-api.com API.
- The converted result is printed in the terminal.
- Press Enter on the amount prompt to exit.
