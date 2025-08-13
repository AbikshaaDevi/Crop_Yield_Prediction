from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Load the trained Lasso regression model
model = joblib.load("lasso_crop_yield_model.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    error = None
    if request.method == "POST":
        try:
            # Parse inputs
            rainfall_mm = float(request.form["rainfall_mm"])
            soil_quality_index = float(request.form["soil_quality_index"])
            farm_size_hectares = float(request.form["farm_size_hectares"])
            sunlight_hours = float(request.form["sunlight_hours"])
            fertilizer_kg = float(request.form["fertilizer_kg"])

            # Prepare input DataFrame
            input_data = pd.DataFrame([[
                rainfall_mm,
                soil_quality_index,
                farm_size_hectares,
                sunlight_hours,
                fertilizer_kg
            ]], columns=['rainfall_mm', 'soil_quality_index', 'farm_size_hectares', 'sunlight_hours', 'fertilizer_kg'])

            # Make prediction
            pred = model.predict(input_data)[0]
            prediction = f"Predicted Crop Yield: {pred:.2f} tons/hectare"
        except Exception as e:
            error = f"Error: {str(e)}"

    return render_template("index.html", prediction=prediction, error=error)

if __name__ == "__main__":
    app.run(debug=True)
