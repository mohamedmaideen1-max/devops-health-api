import os
import socket
from flask import Flask, jsonify
app = Flask(__name__)

@app.get("/")
def home():
    return jsonify({ "message": os.getenv("APP_MESSAGE", "Hello devops!"), "Status": "running"})

@app.get("/health")
def health():
    return jsonify({"Status":"healthy"}), 200

@app.get("/info")
def info():
    return jsonify({ "version": os.getenv("APP_VERSION", "1.0"), "hostname": socket.gethostname()})
if  __name__  == "__main__":
    app.run(host="0.0.0.0", port=8080)