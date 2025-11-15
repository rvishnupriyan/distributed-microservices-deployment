from flask import Flask, request, jsonify

app = Flask(__name__)

SENT = []

@app.route("/health")
def health():
    return jsonify({"status": "ok", "service": "notification"}), 200

# Accepts a POST with {"to":"user","message":"..."}
@app.route("/notify", methods=["POST"])
def notify():
    data = request.get_json(force=True, silent=True) or {}
    to = data.get("to")
    message = data.get("message")
    if not to or not message:
        return jsonify({"error": "missing to or message"}), 400
    record = {"to": to, "message": message}
    SENT.append(record)
    # In real app you'd call an email/sms provider. Here we just store it.
    return jsonify({"status": "sent", "record": record}), 201

@app.route("/notifications", methods=["GET"])
def get_notifications():
    return jsonify(SENT), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8003)
