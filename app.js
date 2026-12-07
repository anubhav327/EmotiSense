const API_BASE =  "https://emotisense-df2j.onrender.com";
  window.location.hostname === "127.0.0.1" || window.location.hostname === "localhost"
    ? "http://127.0.0.1:8000"
    : window.location.origin;

// Check GET /health on page load
async function checkHealth() {
  const statusEl = document.getElementById("apiStatus");
  try {
    const res = await fetch(`${API_BASE}/health`);
    if (res.ok) {
      statusEl.style.color = "#10b981";
      statusEl.textContent = "● FastAPI Online";
    } else {
      statusEl.textContent = "● API Error";
    }
  } catch {
    statusEl.style.color = "#f43f5e";
    statusEl.textContent = "● API Offline";
  }
}
checkHealth();

// Submit text to POST /predict
document.getElementById("emotionForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const text = document.getElementById("inputText").value.trim();
  if (!text) return;

  const btn = document.getElementById("detectBtn");
  const pill = document.getElementById("emotionPill");
  const confEl = document.getElementById("confDisplay");

  btn.disabled = true;
  btn.textContent = "Classifying...";

  try {
    const res = await fetch(`${API_BASE}/predict`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });

    const data = await res.json();
    if (!res.ok) {
      throw new Error(data.detail ? JSON.stringify(data.detail) : "Prediction failed");
    }

    pill.style.color = data.color;
    pill.style.borderColor = data.color;
    pill.textContent = `${data.emoji} ${data.emotion.toUpperCase()} (Class ${data.class_id})`;
    confEl.textContent =
      data.confidence_percent !== null ? `Confidence: ${data.confidence_percent}%` : "Classified";
  } catch (err) {
    pill.style.color = "#f43f5e";
    pill.style.borderColor = "#f43f5e";
    pill.textContent = "Error: " + err.message;
  } finally {
    btn.disabled = false;
    btn.textContent = "Detect Emotion";
  }
});
