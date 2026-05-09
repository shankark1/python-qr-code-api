from flask import Flask, request, jsonify
import qrcode

app = Flask(__name__)

@app.route("/")
def home():
    return "QR Code Generator API"

@app.route("/generate", methods=["POST"])
def generate_qr():

    data = request.get_json()

    text = data.get("text")

    if not text:
        return {"error": "Text is required"}

    img = qrcode.make(text)

    filename = "qrcode.png"

    img.save(filename)

    return jsonify({
        "message": "QR Code generated",
        "file": filename
    })

app.run(debug=True)