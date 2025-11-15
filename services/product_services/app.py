from flask import Flask, jsonify

app = Flask(__name__)

PRODUCTS = [
    {"id": 1, "name": "Keyboard"},
    {"id": 2, "name": "Mouse"},
    {"id": 3, "name": "Monitor"}
]

@app.route("/health")
def health():
    return jsonify({"status": "ok", "service": "product"}), 200

@app.route("/products", methods=["GET"])
def get_products():
    return jsonify(PRODUCTS), 200

# simple endpoint to fetch a single product
@app.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    p = next((x for x in PRODUCTS if x["id"] == product_id), None)
    if p:
        return jsonify(p), 200
    return jsonify({"error": "not found"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8002)
