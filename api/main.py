from fastapi import FastAPI
import joblib
import pandas as pd
from transformers import pipeline

app = FastAPI()

# Load ML model
model = joblib.load("model.pkl")

# Load LLM (can replace with OpenAI API if preferred)
qa_pipeline = pipeline("text-generation", model="tiiuae/falcon-7b-instruct")

@app.post("/predict")
def predict(sensor_data: dict):
    df = pd.DataFrame([sensor_data])
    prediction = model.predict(df)[0]
    return {"failure_predicted": bool(prediction)}

@app.post("/assistant")
def assistant(query: dict):
    text = query.get("question", "")
    response = qa_pipeline(text, max_length=150)[0]['generated_text']
    return {"assistant_response": response}
