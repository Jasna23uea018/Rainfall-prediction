from flask import Flask, render_template, request
import joblib

app = Flask(__name__)
model = joblib.load("rainfall_predictor.pkl")

@app.route("/", methods=["GET", "POST"])
def predict():
    prediction_text = ""
    emoji = ""
    if request.method == "POST":
        humidity = float(request.form["humidity"])
        prediction = model.predict([[humidity]])[0]

        # Debug print
        print(f"DEBUG: Humidity = {humidity}, Prediction = {prediction}")

        if prediction == 1:
            prediction_text = "Yes, rain is likely. Take an umbrella!"
            emoji = "🌧️"
        else:
            prediction_text = "No, it will likely stay dry."
            emoji = "☀️"

        return render_template("index.html", prediction=prediction_text, emoji=emoji)

    return render_template("index.html", prediction=None)

if __name__ == "__main__":
    app.run(debug=True)
