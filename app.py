from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
from model import predict_preference, train_model
import os

app = Flask(__name__)

DATA_FILE = "user_data.csv"

# Create dataset if not exists
if not os.path.exists(DATA_FILE):
    df = pd.DataFrame(columns=["time_spent", "clicks", "preference"])
    df.to_csv(DATA_FILE, index=False)

# Train model initially
train_model()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    time_spent = float(request.form["time_spent"])
    clicks = int(request.form["clicks"])

    preference = predict_preference(time_spent, clicks)

    # Save to dataset
    df = pd.read_csv(DATA_FILE)
    df.loc[len(df)] = [time_spent, clicks, preference]
    df.to_csv(DATA_FILE, index=False)

    return redirect(url_for("dashboard", pref=preference))

@app.route("/dashboard")
def dashboard():
    pref = request.args.get("pref")
    return render_template("dashboard.html", preference=pref)

if __name__ == "__main__":
    app.run(debug=True)