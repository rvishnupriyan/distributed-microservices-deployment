from flask import Flask, jsonify, request
import requests
import os

app = Flask(__name__)

PRODUCT_SERVICE_URL = os.environ.get("PRODUCT_SERVICE_URL", "http://localhost:8002")

USERS = [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"}
]

@app.route("/health")
def health():
    return jsonify({"status": "ok", "service": "user"}), 200

@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(USERS), 200

# Example endpoint that queries Product Service
@app.route("/users/<int:user_id>/products", methods=["GET"])
def user_products(user_id):
    # in real system we'd map user to products; here we just proxy to product service
    try:
        resp = requests.get(f"{PRODUCT_SERVICE_URL}/products", timeout=3)
        return jsonify({
            "user": next((u for u in USERS if u["id"] == user_id), None),
            "products": resp.json()
        }), resp.status_code
    except Exception as e:
        return jsonify({"error": "failed to reach product service", "details": str(e)}), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8001)
