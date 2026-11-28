from flask import Flask, request, jsonify
import pickle
import numpy as np
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    feature_list = [
        data.get("Nitrogen", 0),
        data.get("Phosphorus", 0),
        data.get("Potassium", 0),
        data.get("Temperature", 0),
        data.get("humidity", 0),
        data.get("ph", 0),
        data.get("rainfall", 0)
    ]
    model = pickle.load(open('model.pkl', 'rb'))
    prediction = model.predict(np.array(feature_list).reshape(1, -1))
    return jsonify({"prediction": prediction.item().title()})

if __name__ == '__main__':
    app.run(port=5001)