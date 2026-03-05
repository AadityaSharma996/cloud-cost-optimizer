from flask import Flask, jsonify
from flask_cors import CORS
from aws_fetch import fetch_instances
from optimizer import analyze_instances

app = Flask(__name__)
CORS(app)

@app.route("/metrics")
def metrics():

    instances = fetch_instances()
    results = analyze_instances(instances)

    return jsonify(results)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
