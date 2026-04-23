from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd

# ✅ FIRST create app
app = Flask(__name__)

# ✅ THEN load model
model = joblib.load("wine_quality_model.pkl")

# ✅ THEN define columns
columns = [
    'fixed acidity', 'volatile acidity', 'citric acid', 'residual sugar',
    'free sulfur dioxide', 'total sulfur dioxide',
    'density', 'pH', 'sulphates', 'alcohol'
]

# ✅ THEN routes
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json(force=True)

        features = [
            float(data["fixed_acidity"]),
            float(data["volatile_acidity"]),
            float(data["citric_acid"]),
            float(data["residual_sugar"]),
            float(data["free_sulfur_dioxide"]),
            float(data["total_sulfur_dioxide"]),
            float(data["density"]),
            float(data["pH"]),
            float(data["sulphates"]),
            float(data["alcohol"])
        ]

        input_df = pd.DataFrame([features], columns=columns)

        # 🔮 Prediction
        prediction = model.predict(input_df)[0]

        # 📊 Confidence Score
        if hasattr(model, "predict_proba"):
            probabilities = model.predict_proba(input_df)[0]
            score = round(max(probabilities) * 100, 2)
        else:
            score = 0

        # 🧠 Result
        result = "Good Quality Wine 🍷" if prediction >= 7  else "Bad Quality Wine ⚠️"

        # 💡 Recommendation
        recommendation = (
            "This wine is good 🍷"
            if prediction >= 7
            else "Improve alcohol, sulphates or acidity"
        )

        return jsonify({
            "result": result,
            "score": score,
            "recommendation": recommendation
        })

    except Exception as e:
        print("ERROR:", e)
        return jsonify({
            "result": "Error ❌",
            "recommendation": str(e)
        })


if __name__ == "__main__":
    app.run(debug=True)