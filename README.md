# Rainfall Prediction

A small Flask web application that predicts whether rain is likely based on a user-entered humidity value.

## Project files

- `app.py` — Flask web application.
- `rainfall_model.py` — trains a Logistic Regression model and saves `rainfall_predictor.pkl`.
- `templates/index.html` — input form and prediction display.
- `screenshots/` — screenshot supplied for the project.
- `requirements.txt` — Python dependencies.

## Run locally

1. Open a terminal in this project folder.
2. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Train and save the model:

   ```bash
   python rainfall_model.py
   ```

4. Start the Flask app:

   ```bash
   python app.py
   ```

5. Open `http://127.0.0.1:5000` in your browser.

## Important note

The supplied model-training code uses a small, manually created sample dataset based on humidity values. It does not currently train from a real `Rainfall.csv` dataset. This is a demonstration model, not a reliable weather forecast.
