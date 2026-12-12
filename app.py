
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Flask API is running!"})

@app.route("/api/data", methods=["POST"])
def receive_data():
    data = request.get_json()
    return jsonify({
        "message": "Data received successfully",
        "data": data
    })

if __name__ == "__main__":
    app.run(debug=True)
