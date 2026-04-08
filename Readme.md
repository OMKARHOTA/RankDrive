🚀 Competitive Intelligence System (MCP + AI + Web Scraping)
📌 Overview

This project is an AI-powered Competitive Intelligence System that analyzes merchants across multiple coupon platforms and identifies business risks and competitive gaps.

It collects real-time deal data from:

CashKaro
GrabOn
CouponDunia

Then it detects:

Pricing differences
Exclusivity gaps
Freshness delays

Finally, it generates:

Risk scores
AI insights
Strategic reports
🧠 Core Features

✅ Multi-platform scraping (Playwright)
✅ Gap detection engine
✅ Risk scoring algorithm
✅ AI-generated insights (LLM via Groq)
✅ MCP server integration (Claude-compatible)
✅ Alert system (Slack/Email – mock supported)
✅ React dashboard frontend

⚙️ System Architecture
Frontend (React)
        ↓
FastAPI (main.py)
        ↓
Crawler (Playwright)
        ↓
Gap Engine → Risk Engine → AI Insight
        ↓
LLM Report + Alerts
🕷️ Data Collection (Crawler)

Built using Playwright.

Platforms:
CashKaro → https://www.cashkaro.com/stores/{merchant}

GrabOn → https://www.grabon.in/{merchant}-coupons/

CouponDunia → https://www.coupondunia.in/{merchant}-offers

Extracted Data:
Cashback %
Discount %
Raw deal text
Last updated timestamp
📊 Gap Detection Algorithm

We detect 3 types of competitive gaps:

1. Pricing Gap

Competitor offering higher discount than GrabOn

if competitor_discount > grabon_discount:
    gaps.append("Pricing Gap")
2. Exclusivity Gap

Deal exists on competitor but not on GrabOn

if not grabon:
    return ["Exclusivity Gap"]
3. Freshness Gap

Competitor updated deals more recently (>48 hours)

if diff_hours >= 48:
    gaps.append("Freshness Gap")
⚠️ Risk Scoring Algorithm

Each gap has a weight:

RISK_WEIGHTS = {
    "Exclusivity Gap": 50,
    "Pricing Gap": 40,
    "Freshness Gap": 25
}
Final Score Logic:
Sum of gap weights
Combo boosts:
Pricing + Freshness → +10
Exclusivity + Pricing → +20
Max capped at 100
Risk Classification
Score	Status
≥ 80	High Risk
≥ 50	Moderate Risk
< 50	Low Risk
🤖 AI Insight + Report

**I have use GROQ API free key for generation of report** 
Uses **Groq API with LLM (llama-3.1-8b-instant)

Generates:
Merchant-level insights
Weekly competitive threat report
Strategic recommendations
🚨 Alert System

Supports:

Slack Webhooks
Email (SendGrid)
Note:

Currently using mock fallback mode (no API keys required).

print("📧 EMAIL ALERT (mock)")

👉 Can be easily activated by adding real credentials.

🔌 MCP Server (Claude Integration)

This project includes an MCP-compatible server.

Endpoint:
POST /analyze_merchants
How it works:
Accepts merchant list
Runs full pipeline
Returns structured JSON
Why MCP?
Allows integration with tools like Claude Desktop
Enables AI agents to call your backend as a tool
🚀 Backend Setup
1. Create virtual environment

python -m venv venv

venv\Scripts\activate

2. Install dependencies

pip install -r requirements.txt

playwright install

3. Run API server

uvicorn main:app --reload

4. Run MCP server

uvicorn mcp_server:app --port 8001

🌐 Frontend Setup (React)

1. Install dependencies

cd frontend

npm install

2. Run frontend

npm start

Features:

Merchant input
Analyze button
Loading indicator
Risk cards
AI report display
📦 API Usage
POST /analyze
{
  "merchants": ["amazon", "myntra"]
}
Response:
{
  "results": [...],
  "report": "AI generated report"
}
🧪 Demo Flow
Enter merchants
Click Analyze
System scrapes data
Detects gaps
Calculates risk
Generates AI insights
Displays report
💡 Key Highlights
Real-time scraping
Multi-source comparison
AI-powered decision support
MCP-ready architecture
Scalable & modular
🔮 Future Improvements
Add database (store historical trends)
Add charts/dashboard analytics
Real-time alert notifications
Improve scraping with proxies
Add authentication
👨‍💻 Author

Built as a full-stack AI system combining:

Web scraping
Backend APIs
AI/LLM integration
Frontend dashboard
⭐ Final Note

This project demonstrates:

System design thinking
AI integration
Real-world business intelligence

👉 Can be extended into a startup-grade SaaS product 🚀