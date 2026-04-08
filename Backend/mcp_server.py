from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

from main import run_analysis
from services.llm_report import generate_threat_report


# FASTAPI INIT


app = FastAPI(title="MCP Competitive Intelligence Server")



# INPUT MODEL


class MerchantInput(BaseModel):
    merchants: List[str]

# MCP TOOL ENDPOINT


@app.post("/analyze_merchants")
def analyze_merchants(input: MerchantInput):
    print("🚀 MCP CALLED:", input.merchants)

    # Run full pipeline
    results = run_analysis(input.merchants)

    # Generate LLM report
    report = generate_threat_report(results)

    return {
        "status": "success",
        "results": results,
        "report": report
    }



# HEALTH CHECK


@app.get("/")
def health():
    return {"status": "MCP server running 🚀"}



# OPTIONAL DEBUG ROUTE


@app.get("/test")
def test():
    return {"message": "MCP working fine"}