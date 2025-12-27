import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import pickle
import os

# Absolute path handling
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "student_data.csv")
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")

def train_model():
    print("Loading data from:", DATA_PATH)

    data = pd.read_csv(DATA_PATH)

    X = data[['attendance', 'study_hours', 'previous_score']]
    y = data['result']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LogisticRegression()
    model.fit(X_train, y_train)

    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)

    print("✅ model.pkl created at:", MODEL_PATH)

if __name__ == "__main__":
    train_model()
