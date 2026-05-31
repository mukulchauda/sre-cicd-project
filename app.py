from flask import Flask
import socket
import os

app = Flask(__name__)

@app.route("/")
def home():
    return f"""
    <h1>SRE CI/CD Project Running</h1>
    <h2>Hostname: {socket.gethostname()}</h2>
    """

@app.route("/health")
def health():
    return "OK"

@app.route("/version")
def version():
    return "Version 1.0"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
