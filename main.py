from fastapi import FastAPI
from pydantic import BaseModel
import pickle

app = FastAPI()

# Load model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Request schema
class ReviewRequest(BaseModel):
    review: str


@app.get("/")
def home():
    return {"message": "ReviewGuard API is running"}

@app.post("/detect")
def detect_review(data: ReviewRequest):

    review_text = data.review

    vec = vectorizer.transform([review_text])
    pred = model.predict(vec)[0]

    if pred == 1:
        result = "Fraud Review"
    else:
        result = "Legitimate Review"

    return {
        "review": review_text,
        "prediction": result
    }