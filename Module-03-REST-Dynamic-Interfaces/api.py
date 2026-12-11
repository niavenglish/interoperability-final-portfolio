
from flask import Flask, request, jsonify
import re
from decimal import Decimal, InvalidOperation

app = Flask(__name__)

purchases = []

@app.route("/purchases", methods=["POST"])
def create_purchase():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON data"}), 400

    product_id = data.get("product_id")
    description = data.get("description")
    customer_name = data.get("customer_name")
    email = data.get("email")
    price = data.get("price")
    is_online = data.get("is_online")

    if not all(isinstance(x, str) and x.strip() for x in
               [product_id, description, customer_name, email]):
        return jsonify({"error": "All text fields are required"}), 400

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return jsonify({"error": "Invalid email address"}), 400

    try:
        amount = Decimal(str(price))
    except (InvalidOperation, TypeError, ValueError):
        return jsonify({"error": "Invalid price"}), 400

    if not amount.is_finite() or amount <= 0 or amount > 1000:
        return jsonify({"error": "Price must be between $0.01 and $1000"}), 400

    if amount.as_tuple().exponent < -2:
        return jsonify({"error": "Price can have at most two decimal places"}), 400

    if not isinstance(is_online, bool):
        return jsonify({"error": "Invalid purchase status"}), 400

    purchase = {
        "product_id": product_id,
        "description": description,
        "customer_name": customer_name,
        "email": email,
        "price": float(amount),
        "purchase_type": "Online" if is_online else "In-Store"
    }

    purchases.append(purchase)

    return jsonify({
        "message": "Purchase submitted successfully!",
        "purchase": purchase
    }), 201


if __name__ == "__main__":
    app.run(debug=True)
