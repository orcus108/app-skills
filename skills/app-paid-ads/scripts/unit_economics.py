#!/usr/bin/env python3
"""Unit economics for one app plan. Run once per plan; do not blend plans.

Example:
  python3 unit_economics.py --price 39.99 --paid-rate 0.05 --refund-rate 0.05 \
      --renewals 0.3 --target-margin 0.3 --cpi 1.20 --downloads-per-1000-views 2
"""
import argparse


def share(text):
    value = float(text)
    if not 0 <= value <= 1:
        raise argparse.ArgumentTypeError("use a share between 0 and 1, e.g. 0.05 for 5%")
    return value


def positive(text):
    value = float(text)
    if value <= 0:
        raise argparse.ArgumentTypeError("must be above 0")
    return value


def not_negative(text):
    value = float(text)
    if value < 0:
        raise argparse.ArgumentTypeError("cannot be negative")
    return value


def calculate(price, paid_rate, store_fee=0.15, tax=0.0, refund_rate=0.0,
              renewals=0.0, cost_per_payer=0.0, target_margin=0.3):
    """renewals = average number of extra paid periods per payer after the first."""
    per_payment = price * (1 - tax) * (1 - store_fee) * (1 - refund_rate)
    first = per_payment - cost_per_payer
    lifetime = per_payment * (1 + renewals) - cost_per_payer
    return {
        "first_per_payer": first,
        "lifetime_per_payer": lifetime,
        "first_per_download": first * paid_rate,
        "lifetime_per_download": lifetime * paid_rate,
        "max_cpi": max(0.0, lifetime * paid_rate * (1 - target_margin)),
        "max_cost_per_payer": max(0.0, lifetime * (1 - target_margin)),
    }


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--price", type=positive, required=True, help="price per billing period")
    p.add_argument("--paid-rate", type=share, required=True, help="share of downloads that pay")
    p.add_argument("--store-fee", type=share, default=0.15)
    p.add_argument("--tax", type=share, default=0.0, help="share of price lost to VAT or similar")
    p.add_argument("--refund-rate", type=share, default=0.0)
    p.add_argument("--renewals", type=not_negative, default=0.0,
                   help="average extra paid periods per payer; use 0 until you have real data")
    p.add_argument("--cost-per-payer", type=not_negative, default=0.0, help="AI, server and support cost over the lifetime")
    p.add_argument("--target-margin", type=share, default=0.3)
    p.add_argument("--cpi", type=positive, help="what you pay per download now")
    p.add_argument("--downloads-per-1000-views", type=positive)
    a = p.parse_args()

    r = calculate(a.price, a.paid_rate, a.store_fee, a.tax, a.refund_rate,
                  a.renewals, a.cost_per_payer, a.target_margin)
    print(f"Kept per payer, first payment:   {r['first_per_payer']:.2f}")
    print(f"Kept per payer, lifetime:        {r['lifetime_per_payer']:.2f}")
    print(f"Worth of a download, first pay:  {r['first_per_download']:.2f}")
    print(f"Worth of a download, lifetime:   {r['lifetime_per_download']:.2f}  (break-even cost per download)")
    print(f"Most to pay per download at {a.target_margin:.0%} margin: {r['max_cpi']:.2f}")
    print(f"Most to pay per new payer at {a.target_margin:.0%} margin: {r['max_cost_per_payer']:.2f}")
    if r["lifetime_per_payer"] <= 0:
        print("WARNING: each payer loses money before any marketing. Fix price or costs first.")
    if a.downloads_per_1000_views:
        value = a.downloads_per_1000_views * r["lifetime_per_download"]
        print(f"Worth of 1,000 views: {value:.2f}; "
              f"most to pay: {max(0.0, value * (1 - a.target_margin)):.2f}")
    if a.cpi:
        profit = r["lifetime_per_download"] - a.cpi
        print(f"At {a.cpi:.2f} per download: {profit:+.2f} per download over the lifetime, "
              f"{r['first_per_download'] - a.cpi:+.2f} on first payment")
        if r["first_per_download"] < a.cpi <= r["lifetime_per_download"]:
            print("NOTE: profitable only if renewals happen. You carry the cash gap until then.")
        elif profit < 0:
            print("NOTE: losing money at this cost.")


if __name__ == "__main__":
    main()
