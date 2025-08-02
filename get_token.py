from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# ⚠️ غيّر هذا إلى رابط API الأصلي الذي يرجع التوكن
API_URL = "https://your-api-endpoint.com"

@app.route("/api/get_token", methods=["GET"])
def get_token():
    uid = request.args.get("uid")
    password = request.args.get("pass")

    if not uid or not password:
        return jsonify({"error": "Missing uid or pass"}), 400

    try:
        response = requests.get(API_URL, params={"uid": uid, "password": password})
        if response.status_code == 200:
            data = response.json()
            return jsonify({"token": data.get("token")})
        else:
            return jsonify({"error": "Failed to get token from API"}), response.status_code
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ✅ للتجربة المحلية فقط
if __name__ == "__main__":
    app.run(debug=True)
