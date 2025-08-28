from flask import Flask, request, jsonify
from flask_cors import CORS

# ✅ Import functions from model.py (inside backend folder)
from ml_model.backend.model import predict_from_symptoms, get_all_symptoms


app = Flask(__name__)
CORS(app)  # enable CORS so frontend can connect


@app.route("/predict", methods=["POST"])
def predict():
    """
    Endpoint: /predict
    Expects JSON body with "symptoms": ["symptom1", "symptom2", ...]
    Returns: predicted disease(s) with probabilities and severity
    """
    data = request.get_json()
    symptoms = data.get("symptoms", [])

    if not symptoms:
        return jsonify({"error": "No symptoms provided"}), 400

    result = predict_from_symptoms(symptoms)
    return jsonify(result)


@app.route("/symptoms", methods=["GET"])
def symptoms():
    """
    Endpoint: /symptoms
    Returns: list of all symptoms available in the dataset/model
    """
    return jsonify(get_all_symptoms())


if __name__ == "__main__":
    app.run(debug=True)
