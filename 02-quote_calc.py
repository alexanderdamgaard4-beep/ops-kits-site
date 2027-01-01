#!/usr/bin/env python3
"""Zero-dependency CLI quote calculator for small B2B service businesses."""
import sys

def calc_quote(hours: float, hourly_rate: float, materials: float, markup_pct: float = 35.0, fee_pct: float = 2.6, fee_fixed: float = 0.15):
    labor = hours * hourly_rate
    mat_price = materials * (1 + markup_pct / 100.0)
    subtotal = round(labor + mat_price, 2)
    est_fee = round(subtotal * (fee_pct / 100.0) + fee_fixed, 2)
    net = round(subtotal - est_fee, 2)
    return {"labor": labor, "materials_billed": round(mat_price, 2), "quote_total": subtotal, "est_fee": est_fee, "net": net}

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python3 quote_calc.py <hours> <hourly_rate> <materials> [markup_pct]")
        sys.exit(1)
    h, r, m = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
    mk = float(sys.argv[4]) if len(sys.argv) > 4 else 35.0
    res = calc_quote(h, r, m, mk)
    for k, v in res.items():
        print(f"{k}: ${v:,.2f}")
