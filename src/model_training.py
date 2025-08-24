import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

def train_model(data_path="data/sample_sensor_data.csv", model_path="model.pkl"):
    df = pd.read_csv(data_path)

    X = df[['temp','vibration','pressure','rpm']]
    y = df['failure']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y)

    model = RandomForestClassifier(n_estimators=200, class_weight="balanced")
    model.fit(X_train, y_train)

    joblib.dump(model, model_path)
    print(f"✅ Model saved at {model_path}")

if __name__ == "__main__":
    train_model()
