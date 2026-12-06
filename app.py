import re
import joblib
import numpy as np
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

EMOTION_MAP = {
    0: {"label": "Sadness", "emoji": "😢", "color": "#38bdf8"},
    1: {"label": "Anger", "emoji": "😠", "color": "#f43f5e"},
    2: {"label": "Love", "emoji": "❤️", "color": "#ec4899"},
    3: {"label": "Surprise", "emoji": "😲", "color": "#f59e0b"},
    4: {"label": "Fear", "emoji": "😨", "color": "#a78bfa"},
    5: {"label": "Joy", "emoji": "😊", "color": "#10b981"},
}

def clean_text(text: str) -> str:
    return re.sub(r"[^a-zA-Z\s]", "", text.lower()).strip()

app = FastAPI(title="EmotiSense — Multi-Class NLP Emotion Detector")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class EmotionInput(BaseModel):
    text: str = Field(..., min_length=2, max_length=3000)

@app.get("/")
def serve_frontend():
    return FileResponse("index.html")

@app.get("/app.js")
def serve_js():
    return FileResponse("app.js")

@app.get("/health")
def health():
    return{"status": "ok"}
@app.post("/predict")
def emotion_predict(payload: EmotionInput):
    cleaned = clean_text(payload.text)
    if not cleaned:
        raise HTTPException(status_code=400, detail="Please enter valid English words.")

    feature = vectorizer.transform([cleaned])
    pred = int(model.predict(feature)[0])
    meta = EMOTION_MAP.get(pred, {"label": f"Class {pred}", "emoji": "🧠", "color": "#38bdf8"})


    if hasattr(model, "predict_proba"):
        probs = model.predict_proba(feature)[0]
        confidence = round(float(np.max(probs)) * 100, 2)
    elif hasattr(model, "decision_function"):
        scores = model.decision_function(feature)[0]
        exp_scores = np.exp(scores - np.max(scores))
        probs = exp_scores / exp_scores.sum()
        confidence = round(float(np.max(probs)) * 100, 2)
    else:
        confidence = None

    return {
        "class_id": pred,
        "emotion": meta["label"],
        "emoji": meta["emoji"],
        "color": meta["color"],
        "confidence_percent": confidence,
    }
