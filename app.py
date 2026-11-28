from flask import Flask, jsonify

app = Flask(__name__)

SENSOR_DATA = [
    {"id": 1, "kelembapan": 65.2},
    {"id": 2, "kelembapan": 70.8},
    {"id": 3, "kelembapan": 58.4},
    {"id": 4, "kelembapan": 72.1},
    {"id": 5, "kelembapan": 61.0},
]

@app.route("/sensor", methods=["GET"])
def get_sensor():
    return jsonify(SENSOR_DATA)

if __name__ == "__main__":
    app.run(debug=True)