from fastapi import FastAPI, UploadFile, File, Form
from app.report_loader import load_report
from app.ai_insights import generate_insights
from app.chatbot import chat_response
from app.dashboard import generate_dashboard

app = FastAPI(title="AI Powered Payment Reporting System")

@app.post("/analyze-report")
async def analyze_report(file: UploadFile = File(...)):
    df = load_report(file.file)
    insights = generate_insights(df)
    generate_dashboard(df)

    return {
        "message": "Report analyzed successfully",
        "insights": insights,
        "dashboard": "dashboard.png"
    }

@app.post("/chat")
async def chat(question: str = Form(...), file: UploadFile = File(...)):
    df = load_report(file.file)
    answer = chat_response(question, df)

    return {"answer": answer}
