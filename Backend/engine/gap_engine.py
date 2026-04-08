from datetime import datetime

# HELPERS

def get_best_discount(deals):
    return max([d["discount"] or 0 for d in deals], default=0)


def get_latest_time(deals):
    times = []
    for d in deals:
        try:
            times.append(datetime.strptime(d["last_updated"], "%Y-%m-%d"))
        except:
            continue
    return max(times) if times else None


# GAP DETECTION (FINAL)

def detect_gaps(cashkaro, grabon, coupondunia):
    gaps = []

    # 👉 Combine competitors
    competitors = cashkaro + coupondunia

    # Exclusivity Gap
    if not grabon or len(grabon) == 0:
        return ["Exclusivity Gap"]

    # Pricing Gap
    comp_discount = get_best_discount(competitors)
    gr_discount = get_best_discount(grabon)

    if comp_discount > gr_discount:
        gaps.append("Pricing Gap")

    # Freshness Gap (>48 hrs)
    try:
        comp_time = get_latest_time(competitors)
        gr_time = get_latest_time(grabon)

        if comp_time and gr_time:
            diff_hours = (comp_time - gr_time).total_seconds() / 3600

            if diff_hours >= 48:
                gaps.append("Freshness Gap")

    except:
        pass

    return gaps