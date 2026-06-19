from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Mini App Web</h1><p>Bienvenido al sistema CI/CD</p>"

@app.route("/status")
def status():
    return {"status": "OK", "version": "1.0"}

if __name__ == "__main__":
    app.run(debug=True)
