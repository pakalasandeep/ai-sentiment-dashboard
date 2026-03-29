from fastapi import FastAPI
from model.predict import predict

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Sentiment API running"}

@app.post("/predict")
def get_sentiment(text: str):
    sentiment = predict(text)
    return {"text": text, "sentiment": sentiment}