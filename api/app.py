from fastapi import FastAPI
from pydantic import BaseModel

from core.workflow import AnnualReportWorkflow


app = FastAPI(
    title="Annual Report AI Agent System",
    description="Demo API for multi-agent annual report analysis.",
    version="0.1.0",
)


class AnalyzeRequest(BaseModel):
    file_path: str


@app.post("/analyze")
def analyze(request: AnalyzeRequest) -> dict:
    workflow = AnnualReportWorkflow()
    result = workflow.run(request.file_path)
    return {
        "risk_score": result["risk_score"],
        "keywords": result["keywords"],
        "metrics": result["metrics"],
        "validation": result["validation"],
    }
