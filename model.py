import pandas as pd
from sklearn.linear_model import LogisticRegression
import os

DATA_FILE = "user_data.csv"
MODEL_FILE = "model.pkl"

model = LogisticRegression()

def train_model():
    if os.path.exists(DATA_FILE):
        df = pd.read_csv(DATA_FILE)

        if len(df) > 5:
            X = df[["time_spent", "clicks"]]
            y = df["preference"]
            model.fit(X, y)

def predict_preference(time_spent, clicks):
    # Simple rule-based fallback
    if time_spent > 5 and clicks > 3:
        return "Advanced Mode"
    else:
        return "Beginner Mode"