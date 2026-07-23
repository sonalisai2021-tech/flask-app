from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Trigger successfully completed"

app.run(host="0.0.0.0", port=5000)
