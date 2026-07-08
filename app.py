from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/health')
def health():
    return "OK"

@app.route('/time')
def time():
    return jsonify({"time": "now"})
