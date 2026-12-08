from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify(message="Bonjour depuis le pipeline CI/CD Jenkins + Docker !")


@app.route("/health")
def health():
    return jsonify(status="ok"), 200


@app.route("/add")
def add():
    try:
        a = float(request.args.get("a", 0))
        b = float(request.args.get("b", 0))
    except ValueError:
        return jsonify(error="a et b doivent etre des nombres"), 400
    return jsonify(result=a + b)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
