from playwright.sync_api import sync_playwright
import random
import time
import logging
import re


# CONFIG


USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
    "Mozilla/5.0 (X11; Linux x86_64)"
]

logging.basicConfig(filename='crawler.log', level=logging.ERROR)


# HELPERS


def rate_limit():
    time.sleep(random.uniform(2, 4))


def log_error(url, error):
    logging.error(f"{url} -> {error}")


def extract_values(text):
    text_lower = text.lower()
    percentages = re.findall(r'(\d+(\.\d+)?)\s*%', text)

    cashback = None
    discount = None

    for match in percentages:
        value = float(match[0])

        if "cashback" in text_lower or "reward" in text_lower:
            if cashback is None or value < cashback:
                cashback = value

        if "off" in text_lower or "discount" in text_lower:
            if discount is None or value > discount:
                discount = value

    return cashback, discount


# GENERIC SCRAPER


def extract_from_page(page):
    elements = page.locator("text=%")
    deals = []

    for i in range(min(elements.count(), 6)):
        text = elements.nth(i).inner_text().strip()

        cashback, discount = extract_values(text)

        deals.append({
            "cashback": cashback,
            "discount": discount,
            "raw": text,
            "last_updated": time.strftime("%Y-%m-%d")
        })

    return deals


# CASHKARO

def get_cashkaro_deals(page, merchant):
    url = f"https://www.cashkaro.com/stores/{merchant}"

    try:
        rate_limit()
        page.goto(url, timeout=60000)
        page.wait_for_timeout(4000)

        deals = extract_from_page(page)

        for d in deals:
            d["merchant"] = merchant.capitalize()
            d["platform"] = "CashKaro"

        return deals

    except Exception as e:
        log_error(url, str(e))
        return []


# GRABON (WORKING LINK)


def get_grabon_deals(page, merchant):
    url = f"https://www.grabon.in/{merchant}-coupons/"

    try:
        rate_limit()
        page.goto(url, timeout=60000)
        page.wait_for_timeout(4000)

        deals = extract_from_page(page)

        # Demo tweak (optional)
        for d in deals:
            d["merchant"] = merchant.capitalize()
            d["platform"] = "GrabOn"
            d["last_updated"] = "2026-04-05"

        return deals

    except Exception as e:
        log_error(url, str(e))
        return []


# COUPONDUNIA (WORKING LINK)

def get_coupondunia_deals(page, merchant):
    url = f"https://www.coupondunia.in/{merchant}-offers"

    try:
        rate_limit()
        page.goto(url, timeout=60000)

        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(2000)

        body_text = page.locator("body").inner_text()

        deals = []

        for line in body_text.split("\n"):
            if "%" in line and len(line) < 120:
                cashback, discount = extract_values(line)

                deals.append({
                    "merchant": merchant.capitalize(),
                    "platform": "CouponDunia",
                    "cashback": cashback,
                    "discount": discount,
                    "raw": line.strip(),
                    "last_updated": time.strftime("%Y-%m-%d")
                })

        return deals[:6]

    except Exception as e:
        log_error(url, str(e))
        return []

# MAIN RUNNER


def run_crawler(merchants):
    results = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        context = browser.new_context(
            user_agent=random.choice(USER_AGENTS)
        )

        page = context.new_page()

        for m in merchants:
            print(f"\n========== {m.upper()} ==========")

            cashkaro = get_cashkaro_deals(page, m)
            grabon = get_grabon_deals(page, m)
            coupondunia = get_coupondunia_deals(page, m)

            print("\n--- CashKaro ---")
            for d in cashkaro:
                print(d)

            print("\n--- GrabOn ---")
            for d in grabon:
                print(d)

            print("\n--- CouponDunia ---")
            for d in coupondunia:
                print(d)

            results.append({
                "merchant": m.capitalize(),
                "cashkaro": cashkaro,
                "grabon": grabon,
                "coupondunia": coupondunia
            })

        browser.close()

    return results


# TEST


if __name__ == "__main__":
    merchants = ["amazon", "myntra"]
    run_crawler(merchants)