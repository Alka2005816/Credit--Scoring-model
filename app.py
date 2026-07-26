from flask import Flask, render_template, request, jsonify
import joblib
import pandas as pd
import numpy as np

app = Flask(__name__)

# Load model files
model = joblib.load("models/credit_model.pkl")
encoders = joblib.load("models/encoders.pkl")
features = joblib.load("models/features.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        form_data = request.get_json()

        input_data = {}

        # Create input according to model features
        for feature in features:
            value = form_data.get(feature, 0)

            # Encode categorical values
            if feature in encoders:
                encoder = encoders[feature]

                try:
                    value = encoder.transform([str(value)])[0]
                except:
                    value = 0
            else:
                try:
                    value = float(value)
                except:
                    value = 0

            input_data[feature] = value

        df = pd.DataFrame([input_data])

        # Prediction
        prediction = model.predict(df)[0]

        # Probability
        if hasattr(model, "predict_proba"):
            probability = model.predict_proba(df)[0]
            confidence = float(np.max(probability))
        else:
            confidence = 0.5

        # Credit score 300 - 850
        credit_score = int(300 + (confidence * 550))

        # Risk result
        prediction_text = str(prediction).lower()

        if prediction_text in ["good", "1", "low"]:
            risk = "Low Credit Risk"
            message = "Congratulations! You are a low credit risk applicant."
        else:
            risk = "High Credit Risk"
            message = "Applicant may have a high credit risk."

        return jsonify({
            "success": True,
            "score": credit_score,
            "risk": risk,
            "message": message
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        })


if __name__ == "__main__":
    app.run(debug=True)