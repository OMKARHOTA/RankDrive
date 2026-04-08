import requests


try:
    from sendgrid import SendGridAPIClient
    from sendgrid.helpers.mail import Mail
    SENDGRID_AVAILABLE = True
except:
    SENDGRID_AVAILABLE = False

# CONFIG

SLACK_WEBHOOK_URL = "YOUR_SLACK_WEBHOOK_URL"
SENDGRID_API_KEY = "YOUR_SENDGRID_API_KEY"

OPS_EMAIL = "ops@grabon.ai"

TOP_CATEGORIES = ["Fashion", "Food", "Travel"]

MERCHANT_CATEGORY = {
    "Myntra": "Fashion",
    "Ajio": "Fashion",
    "Puma": "Fashion",
    "Nykaa": "Fashion",
    "Zomato": "Food",
    "Swiggy": "Food",
    "MakeMyTrip": "Travel",
    "Amazon": "General"
}

# ALERT CONDITION


def should_alert(merchant, risk_score, gaps):
    category = MERCHANT_CATEGORY.get(merchant, "General")

    if category in TOP_CATEGORIES and risk_score >= 70:
        if "Pricing Gap" in gaps or "Exclusivity Gap" in gaps:
            return True

    return False

# SLACK ALERT


def send_slack_alert(message):
    if not SLACK_WEBHOOK_URL or "YOUR_" in SLACK_WEBHOOK_URL:
        print("\n💬 SLACK ALERT (mock)")
        print(message)
        return

    payload = {"text": message}

    try:
        requests.post(SLACK_WEBHOOK_URL, json=payload)
    except Exception as e:
        print("Slack alert failed:", e)

# EMAIL ALERT

def send_email_alert(subject, message):
    # 🔁 Fallback if SendGrid not configured
    if not SENDGRID_AVAILABLE or "YOUR_" in SENDGRID_API_KEY:
        print("\n📧 EMAIL ALERT (mock)")
        print("Subject:", subject)
        print(message)
        return

    try:
        email = Mail(
            from_email='alerts@grabon.ai',
            to_emails=OPS_EMAIL,
            subject=subject,
            html_content=message
        )

        sg = SendGridAPIClient(SENDGRID_API_KEY)
        sg.send(email)

    except Exception as e:
        print("Email alert failed:", e)

# MAIN ALERT TRIGGER


def trigger_alert(analysis):
    merchant = analysis["merchant"]
    score = analysis["risk_score"]
    gaps = analysis["gaps"]

    if not should_alert(merchant, score, gaps):
        return

    category = MERCHANT_CATEGORY.get(merchant, "General")

    message = f"""
🚨 HIGH RISK MERCHANT ALERT 🚨

Merchant: {merchant}
Category: {category}
Risk Score: {score}

Gaps Detected:
{', '.join(gaps)}

⚠️ Recommended Action:
Initiate renegotiation within 24 hours.
"""

    print("\n🔥 ALERT TRIGGERED 🔥")

    send_slack_alert(message)

    send_email_alert(
        f"[ALERT] {merchant} - High Defection Risk",
        message
    )