#!/usr/bin/env python3
"""Plan or read a two-version test on a yes/no measure (trial started, purchased, returned).

  python3 sample_size.py plan --baseline 0.06 --lift 0.25 --daily-users 80
  python3 sample_size.py read --a-users 1500 --a-conversions 90 --b-users 1500 --b-conversions 120

--lift is relative: 0.25 means 6% rising to 7.5%.
"""
import argparse
import math
from statistics import NormalDist

Z = NormalDist()


def users_per_version(baseline, lift, alpha=0.05, power=0.8):
    p1, p2 = baseline, baseline * (1 + lift)
    if not 0 < p1 < 1 or not 0 < p2 < 1 or p1 == p2:
        raise ValueError("baseline and baseline*(1+lift) must be between 0 and 1, and lift must not be 0")
    za, zb = Z.inv_cdf(1 - alpha / 2), Z.inv_cdf(power)
    mean = (p1 + p2) / 2
    top = (za * math.sqrt(2 * mean * (1 - mean)) + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return math.ceil(top / (p2 - p1) ** 2)


def compare(na, xa, nb, xb, confidence=0.95):
    for n, x in ((na, xa), (nb, xb)):
        if n <= 0 or not 0 <= x <= n:
            raise ValueError("conversions must be between 0 and users, and users above 0")
    pa, pb = xa / na, xb / nb
    pooled = (xa + xb) / (na + nb)
    se0 = math.sqrt(pooled * (1 - pooled) * (1 / na + 1 / nb))
    p_value = 1.0 if se0 == 0 else 2 * (1 - Z.cdf(abs(pb - pa) / se0))
    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)
    margin = Z.inv_cdf(0.5 + confidence / 2) * se
    return pa, pb, p_value, pb - pa - margin, pb - pa + margin


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="mode", required=True)
    plan = sub.add_parser("plan")
    plan.add_argument("--baseline", type=float, required=True)
    plan.add_argument("--lift", type=float, required=True)
    plan.add_argument("--daily-users", type=float, help="new users reaching this step per day, both versions together")
    read = sub.add_parser("read")
    for name in ("a-users", "a-conversions", "b-users", "b-conversions"):
        read.add_argument(f"--{name}", type=int, required=True)
    a = p.parse_args()

    try:
        if a.mode == "plan":
            n = users_per_version(a.baseline, a.lift)
            print(f"Users needed per version: {n:,} ({2 * n:,} in total)")
            print(f"To detect {a.baseline:.1%} -> {a.baseline * (1 + a.lift):.1%} "
                  "(5% false alarm rate, 80% chance of spotting it)")
            if a.daily_users:
                if a.daily_users <= 0:
                    raise ValueError("daily users must be above 0")
                days = max(14, math.ceil(2 * n / a.daily_users))
                print(f"Expected length: about {days} days")
                if days > 56:
                    print("Too slow for a split test. Try a bolder change, or watch and interview users instead.")
        else:
            pa, pb, pv, low, high = compare(a.a_users, a.a_conversions, a.b_users, a.b_conversions)
            print(f"A: {pa:.2%}   B: {pb:.2%}   difference: {(pb - pa) * 100:+.2f} points")
            print(f"Likely true difference: {low * 100:+.2f} to {high * 100:+.2f} points (95% interval)")
            print(f"p-value: {pv:.3f}")
            if min(a.a_conversions, a.b_conversions) < 10:
                print("Very few conversions. Treat this as a hint only.")
            if pv < 0.05:
                print(f"{'B' if pb > pa else 'A'} is probably better, if you fixed the sample size before starting.")
            else:
                print("Not conclusive. This does not prove the versions are equal.")
    except ValueError as error:
        p.error(str(error))


if __name__ == "__main__":
    main()
