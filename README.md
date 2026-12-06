# EmotiSense — Multi-Class NLP Emotion Detection Engine

A low-latency Natural Language Processing web application and REST API built with **FastAPI**, **TF-IDF vectorization**, and **Scikit-Learn** to classify free-form English text into six distinct emotional categories (`Sadness`, `Anger`, `Love`, `Surprise`, `Fear`, `Joy`) with calibrated confidence scores.

**Live Application:** `https://<your-render-service>.onrender.com`  
**Interactive API Docs (Swagger):** `https://<your-render-service>about:sanitized`

---

## Tech Stack
* **Backend:** Python 3.12, FastAPI, Uvicorn, Pydantic V2
* **NLP & Machine Learning:** Scikit-Learn, TF-IDF Vectorizer (`vectorizer.pkl`), Multi-Class Classifier (`model.pkl`), NumPy, Joblib
* **Frontend:** HTML5, CSS3, Vanilla JavaScript (`fetch` API)
* **Deployment:** Docker, Render Cloud

---

## Emotion Classes & Mapping

| Class ID | Emotion | Description |
| :--- | :--- | :--- |
| `0` | Sadness | Expressions of grief, loneliness, or disappointment |
| `1` | Anger | Expressions of frustration, irritation, or hostility |
| `2` | Love | Expressions of affection, nostalgia, or warmth |
| `3` | Surprise | Expressions of shock, amazement, or unexpected events |
| `4` | Fear | Expressions of anxiety, nervousness, or dread |
| `5` | Joy | Expressions of happiness, excitement, or gratitude |

---

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Serves the EmotiSense web interface |
| `GET` | `/health` | Health-check endpoint verifying API status |
| `POST` | `/predict` | Cleans input text, transforms via TF-IDF, and returns emotion label, class ID, and confidence % |

---

## Local Setup & Execution

### Option 1: Run via Docker
```bash
git clone https://github.com<your-username>/<your-nlp-repo>.git
cd <your-nlp-repo>
docker build -t emotisense-nlp .
docker run -p 8000:8000 emotisense-nlp
```
Open `http://127.0.0.1:8000` in your browser.

### Option 2: Run Locally with Python
1. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Start the FastAPI server:
   ```bash
   uvicorn app:app --reload
   ```
3. Open `http://127.0.0.1:8000` in your browser.
