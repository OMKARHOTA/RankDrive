from fastapi import APIRouter
from main import run_analysis
from services.llm_report import generate_threat_report

router = APIRouter()

# ANALYZE ALL


@router.get("/analyze")
def analyze():
    merchants = ["amazon", "myntra"]

    results = run_analysis(merchants)

    return {
        "status": "success",
        "data": results
    }


# ANALYZE SINGLE

@router.get("/analyze/{merchant}")
def analyze_single(merchant: str):
    results = run_analysis([merchant.lower()])

    return results[0] if results else {"error": "No data"}

# LLM REPORT


@router.get("/report")
def get_report():
    merchants = ["amazon", "myntra"]

    results = run_analysis(merchants)

    report = generate_threat_report(results)

    return {
        "report": report
    }