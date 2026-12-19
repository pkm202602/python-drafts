
#  dollar-euro-pound-rate-today.py 

#This script uses only Python's standard library (urllib.request and json, with no API key or extra packages required) to fetch today's live US Dollar ($), Euro (€), and British Pound (£) exchange rates against the Bangladeshi Taka (BDT ৳) as well as global cross-rates, plus an optional quick currency converter at the prompt.


import urllib.request
import json
from datetime import datetime


def fetch_rates():
    url = "https://open.er-api.com/v6/latest/USD"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0"}
    )
    with urllib.request.urlopen(req, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))
    return data


def show_exchange_rates():
    print("\n" + "=" * 62)
    print("       TODAY'S LIVE CURRENCY EXCHANGE RATES (USD / EUR / GBP)")
    print("=" * 62)
    print("Fetching latest rates...")

    try:
        data = fetch_rates()
    except Exception as e:
        print(f"Error fetching live rates: {e}")
        print("Please check your internet connection and try again.")
        return

    if data.get("result") != "success":
        print("Error: Could not retrieve valid exchange rate data.")
        return

    rates = data.get("rates", {})
    last_updated = data.get("time_last_update_utc", "Unknown")

    usd_to_bdt = rates.get("BDT")
    usd_to_eur = rates.get("EUR")
    usd_to_gbp = rates.get("GBP")

    if not all([usd_to_bdt, usd_to_eur, usd_to_gbp]):
        print("Error: Missing one or more required currency rates.")
        return

    eur_to_bdt = usd_to_bdt / usd_to_eur
    gbp_to_bdt = usd_to_bdt / usd_to_gbp

    eur_to_usd = 1 / usd_to_eur
    gbp_to_usd = 1 / usd_to_gbp
    gbp_to_eur = usd_to_eur / usd_to_gbp

    now_local = datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")

    print(f"Local Checked Time : {now_local}")
    print(f"Market Rate Update : {last_updated}")
    print("-" * 62)
    print("  RATES IN BANGLADESHI TAKA (BDT ৳)")
    print("-" * 62)
    print(f"  1 US Dollar ($ USD)     =  {usd_to_bdt:,.2f} BDT")
    print(f"  1 Euro (€ EUR)          =  {eur_to_bdt:,.2f} BDT")
    print(f"  1 British Pound (£ GBP) =  {gbp_to_bdt:,.2f} BDT")
    print("-" * 62)
    print("  GLOBAL CROSS-RATES")
    print("-" * 62)
    print(f"  1 EUR (€) = {eur_to_usd:.4f} USD  |  1 USD ($) = {usd_to_eur:.4f} EUR")
    print(f"  1 GBP (£) = {gbp_to_usd:.4f} USD  |  1 USD ($) = {usd_to_gbp:.4f} GBP")
    print(f"  1 GBP (£) = {gbp_to_eur:.4f} EUR  |  1 EUR (€) = {1/gbp_to_eur:.4f} GBP")
    print("=" * 62)

    while True:
        choice = input("\nConvert an amount to BDT? (y/n): ").strip().lower()
        if choice != "y":
            break
        curr = input("Enter currency (USD, EUR, or GBP): ").strip().upper()
        if curr not in ("USD", "EUR", "GBP"):
            print("Invalid currency. Please enter USD, EUR, or GBP.")
            continue
        try:
            amt = float(input(f"Enter amount in {curr}: ").strip())
            rate = {"USD": usd_to_bdt, "EUR": eur_to_bdt, "GBP": gbp_to_bdt}[curr]
            print(f"  -> {amt:,.2f} {curr} = {amt * rate:,.2f} BDT (৳)")
        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    show_exchange_rates()






# Ln 3824








