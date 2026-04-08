
# LLM THREAT REPORT SERVICE


from groq import Groq
from dotenv import load_dotenv
import os
import json

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))



# MAIN FUNCTION


def generate_threat_report(analysis_data):
    """
    Generate competitive threat report using Groq LLM
    """

    # Convert data to readable JSON
    data_str = json.dumps(analysis_data, indent=2)

    prompt = f"""
You are a senior fintech strategy analyst working with GrabOn.

Analyze the following merchant risk data:

{data_str}

Generate a structured Competitive Threat Report:

1. High Risk Merchants (priority list)
2. Category-level insights (Fashion, Food, Travel)
3. Key competitive threats
4. Recommended strategies for each high-risk merchant:
   - exclusivity bonus
   - higher cashback tier
   - co-funded campaign

Guidelines:
- Be concise and actionable
- Use real insights from data (NOT generic)
- Avoid repeating same sentences
- Sound like a consulting report (McKinsey style)

Output format:

📊 Competitive Threat Report

🔴 High Risk Merchants:
...

📂 Category Insights:
...

⚠️ Key Threats:
...

🚀 Recommendations:
...
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a strategic business analyst."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"[LLM ERROR] {str(e)}"


# TEST


if __name__ == "__main__":
    sample_data = [
        {
            "merchant": "Amazon",
            "risk_score": 20,
            "status": "Low Risk",
            "gaps": ["Freshness Gap"],
            "insight": "Deals are outdated compared to competitors."
        }
    ]

    print(generate_threat_report(sample_data))