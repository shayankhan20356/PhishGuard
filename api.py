from fastapi import FastAPI
from pydantic import BaseModel
from core.url_analyzer import analyze_url

app = FastAPI(
    title="PhishGuard – Phishing Detection Platform",
    description="Developed by Shayan Khan (Kali Linux)",
    version="1.0"
)

class URL(BaseModel):
    url: str

@app.post("/analyze")
def analyze(data: URL):
    return analyze_url(data.url)
