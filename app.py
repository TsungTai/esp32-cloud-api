from flask import Flask, jsonify, request

app = Flask(__name__)

CONFIG_DB = {
    "1234": {
        "version": 1,
        "brightness": 80,
        "baudrate": 500000,
        "deviceName": "ESP32-Display"
    }
}

@app.route("/api/device/config")
def get_config():
    uid = request.args.get("uid", "1234")
    return jsonify(CONFIG_DB.get(uid, {}))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)