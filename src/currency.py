RATES = {
    "USD": 1.0,
    "EUR": 0.92,
    "GBP": 0.79,
    "INR": 83.5,
    "JPY": 149.5,
}


def convert(amount, from_currency, to_currency):
    from_currency = from_currency.upper()
    to_currency = to_currency.upper()

    if from_currency not in RATES:
        raise ValueError(f"Unsupported currency: {from_currency}")
    if to_currency not in RATES:
        raise ValueError(f"Unsupported currency: {to_currency}")
    if amount < 0:
        raise ValueError("Amount cannot be negative")

    in_usd = amount / RATES[from_currency]
    return round(in_usd * RATES[to_currency], 2)


def supported_currencies():
    return list(RATES.keys())


if __name__ == "__main__":
    print(convert(100, "USD", "INR"))
    print(convert(100, "EUR", "GBP"))
    print(supported_currencies())
