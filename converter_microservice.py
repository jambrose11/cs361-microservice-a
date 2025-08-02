from flask import Flask, request, jsonify

app = Flask(__name__)

# Conversion rates for example
conversion_rates = {
    ('USD', 'EUR'): 0.85,
    ('EUR', 'USD'): 1.18,
    ('grams', 'ounces'): 0.035274,
    ('ounces', 'grams'): 28.3495,
}

@app.route('/convert', methods=['POST'])
def convert():
    data = request.get_json()
    value = data.get('value')
    from_unit = data.get('from_unit')
    to_unit = data.get('to_unit')

    # Scaling numbers like 2500 -> 2.5K
    if from_unit == 'scale':
        if value >= 1_000_000:
            result = f"{round(value / 1_000_000, 1)}M"
        elif value >= 1_000:
            result = f"{round(value / 1_000, 1)}K"
        else:
            result = str(value)
        return jsonify({
            "input_value": value,
            "output_value": result,
            "input_unit": "scale",
            "output_unit": "scaled"
        })

    # Standard conversion
    rate = conversion_rates.get((from_unit, to_unit))
    if rate is None:
        return jsonify({"error": "Unsupported conversion"}), 400

    converted = round(value * rate, 2)
    return jsonify({
        "input_value": value,
        "input_unit": from_unit,
        "output_unit": to_unit,
        "converted_value": converted
    })

if __name__ == '__main__':
    app.run(debug=True, port=5001)
