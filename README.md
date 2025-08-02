# Microservice A - Unit Converter for ZJ’s Finance Tracker

## 📦 Description

This microservice converts:
- **Currency**: e.g. USD → EUR
- **Measurements**: grams ↔ ounces
- **Large numbers to scaled format**: e.g. 2500 → 2.5K

It communicates via **HTTP REST API** and returns responses in **JSON** format.

---

## 🔌 Communication Contract

### How to Make a Request

**POST** to:

`http://localhost:5001/convert`

### Example Request (JSON):

```json
{
  "value": 100,
  "from_unit": "USD",
  "to_unit": "EUR"
}

{
  "input_value": 100,
  "input_unit": "USD",
  "output_unit": "EUR",
  "converted_value": 85.0
}

{
  "value": 2500,
  "from_unit": "scale",
  "to_unit": "scaled"
}

{
  "input_value": 2500,
  "input_unit": "scale",
  "output_unit": "scaled",
  "output_value": "2.5K"
}
