from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

from mcp.crawler_mcp import run_crawler
from engine.gap_engine import detect_gaps
from services.risk_engine import risk_analysis
from services.ai_insight import generate_ai_insight
from services.llm_report import generate_threat_report
from alerts.alert_service import trigger_alert

from fastapi.middleware.cors import CORSMiddleware

# FASTAPI INIT


app = FastAPI(title="Competitive Intelligence API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# REQUEST MODEL


class MerchantRequest(BaseModel):
    merchants: List[str]


# CORE FUNCTION


def run_analysis(merchants):
    results = []

    data = run_crawler(merchants)

    for item in data:
        merchant = item["merchant"]

        cashkaro = item["cashkaro"]
        grabon = item["grabon"]
        coupondunia = item["coupondunia"]

        # GAP DETECTION
        gaps = detect_gaps(cashkaro, grabon, coupondunia)

        # RISK SCORING
        result = risk_analysis(merchant, gaps)

        # AI INSIGHT
        insight = generate_ai_insight(
            merchant,
            result["gaps"],
            result["risk_score"]
        )

        result["insight"] = insight

        # ALERT SYSTEM
        trigger_alert(result)

        results.append(result)

    return results



# ROUTES


@app.get("/")
def home():
    return {"status": "API running 🚀"}


@app.post("/analyze")
def analyze(request: MerchantRequest):
    results = run_analysis(request.merchants)

    report = generate_threat_report(results)

    return {
        "results": results,
        "report": report
    }


# -------------------------
# CLI RUN (optional)
# -------------------------

if __name__ == "__main__":
    merchants = [
        "amazon",
        "myntra",
        "zomato",
        "swiggy",
        "makemytrip",
        "boat",
        "nykaa",
        "puma",
        "ajio",
        "cred"
    ]

    print("\n🚀 RUNNING ANALYSIS...\n")

    results = run_analysis(merchants)

    for r in results:
        print(f"""
==============================
📊 MERCHANT ANALYSIS
==============================
Merchant   : {r['merchant']}
Risk Score : {r['risk_score']}
Status     : {r['status']}
Gaps       : {', '.join(r['gaps'])}

🧠 Insight:
{r['insight']}
==============================
""")

    print("\n📊 GENERATING WEEKLY THREAT REPORT...\n")

    report = generate_threat_report(results)

    print("\n==============================")
    print("📈 COMPETITIVE THREAT REPORT")
    print("==============================\n")

    print(report)

    print("\n✅ PROCESS COMPLETED\n")