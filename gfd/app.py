import os
import hashlib
from flask import Flask, request, jsonify

app = Flask(__name__)

VERIFY_TOKEN = os.environ.get("EBAY_VERIFICATION_TOKEN", "")

@app.get("/")
def health():
    return jsonify({"status": "online", "service": "CardFlow eBay deletion webhook"})

@app.get("/ebay/account-deletion")
def ebay_challenge():
    challenge_code = request.args.get("challenge_code", "")
    endpoint = os.environ.get("EBAY_ENDPOINT_URL", "").strip()

    if not challenge_code or not VERIFY_TOKEN or not endpoint:
        return jsonify({"error": "Missing challenge code or webhook configuration"}), 400

    digest = hashlib.sha256(
        (challenge_code + VERIFY_TOKEN + endpoint).encode("utf-8")
    ).hexdigest()
    return jsonify({"challengeResponse": digest}), 200

@app.post("/ebay/account-deletion")
def ebay_account_deletion():
    # Acknowledge the notification. Production CardFlow should subsequently
    # process the payload and delete/anonymize any matching stored eBay user data.
    payload = request.get_json(silent=True) or {}
    app.logger.info("Received eBay account-deletion notification; topic=%s",
                    (payload.get("metadata") or {}).get("topic", "unknown"))
    return "", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
