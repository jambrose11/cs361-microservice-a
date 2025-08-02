import requests

def test_request(description, payload):
    print(f"--- {description} ---")
    response = requests.post("http://localhost:5001/convert", json=payload)
    print("Request:", payload)
    print("Response:", response.json())
    print()

# 1. Currency Conversion
test_request("Currency Conversion (USD to EUR)", {
    "value": 100,
    "from_unit": "USD",
    "to_unit": "EUR"
})

# 2. Measurement Conversion
test_request("Measurement Conversion (grams to ounces)", {
    "value": 100,
    "from_unit": "grams",
    "to_unit": "ounces"
})

# 3. Scaling Value
test_request("Scaling Number (2500 -> 2.5K)", {
    "value": 2500,
    "from_unit": "scale",
    "to_unit": "scaled"
})
