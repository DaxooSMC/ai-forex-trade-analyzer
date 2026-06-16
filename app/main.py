from app.chart_reader import read_chart_image
from fastapi import FastAPI, UploadFile, File, Form
from app.llm import analyze_trade
import os

app = FastAPI(title="AI Forex Trade Analyzer")

os.makedirs("uploads", exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "AI Forex Trade Analyzer Running"
    }


@app.post("/analyze")
async def analyze(
    chart_description: str = Form(...),
    chart: UploadFile = File(...)
):
    file_path = f"uploads/{chart.filename}"

    with open(file_path, "wb") as f:
        f.write(await chart.read())

    chart_observations = read_chart_image(file_path)

    combined_analysis_input = f"""
Manual Chart Description:
{chart_description}

Computer Vision Chart Observations:
{chart_observations}
"""

    analysis = analyze_trade(combined_analysis_input)

    return {
        "filename": chart.filename,
        "chart_observations": chart_observations,
        "analysis": analysis
    }


@app.get("/health")
def health():
    return {"status": "healthy"}