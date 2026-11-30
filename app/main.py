from fastapi import FastAPI
from pydantic import BaseModel
from pathlib import Path
import json

from models.sentiment import analyze_sentiment

app = FastAPI(
    title="Customer Feedback AI",
    version="1.0.0"
)

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "feedback.json"


class FeedbackRequest(BaseModel):
    customer_name: str
    feedback: str


@app.get("/")
def home():
    return {"message": "Welcome to Customer Feedback AI"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/feedback")
def submit_feedback(data: FeedbackRequest):

    sentiment = analyze_sentiment(data.feedback)

    record = {
        "customer_name": data.customer_name,
        "feedback": data.feedback,
        "sentiment": sentiment
    }

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        feedback_list = json.load(file)

    feedback_list.append(record)

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(feedback_list, file, indent=4)

    return {
        "message": "Feedback saved successfully",
        **record
    }


@app.get("/feedback")
def get_feedback():

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)