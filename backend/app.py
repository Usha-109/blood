from flask import Flask, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
from tensorflow.keras.models import load_model # pyright: ignore[reportMissingImports]

app = Flask(__name__)
CORS(app)

# Load trained model
model = load_model("model.h5")

classes = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]

def preprocess_image(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, (128, 128))
    normalized = resized / 255.0
    return normalized.reshape(1, 128, 128, 1)

@app.route("/predict", methods=["POST"])
def predict():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"})
    
    file = request.files["file"]
    npimg = np.frombuffer(file.read(), np.uint8)
    img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)
    processed = preprocess_image(img)
    prediction = model.predict(processed)
    index = np.argmax(prediction)
    return jsonify({"blood_group": classes[index]})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
