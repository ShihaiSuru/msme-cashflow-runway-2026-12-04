#!/usr/bin/env python3
"""
MSME Cash-Flow Runway Estimator
================================
Practical starter script for Indian MSMEs.

Calculates:
- Cash Conversion Cycle (CCC)
- Working capital locked
- Estimated cash runway in days
- Simplified GST cash-flow impact

Usage:
    python cashflow_estimator.py
    python cashflow_estimator.py --monthly-sales 850000 --dso 45 --dpo 30 --inventory-days 25 --gst-rate 18 --cash-balance 420000
"""

import argparse
from dataclasses import dataclass


@dataclass
class CashFlowInputs:
    monthly_sales: float          # Average monthly revenue in INR
    dso: float                    # Days Sales Outstanding
    dpo: float                    # Days Payable Outstanding
    inventory_days: float         # Days of inventory held
    gst_rate: float               # GST percentage (e.g. 18)
    cash_balance: float           # Current cash on hand in INR


def calculate_ccc(dso: float, inventory_days: float, dpo: float) -> float:
    """Cash Conversion Cycle = DSO + Inventory Days - DPO"""
    return dso + inventory_days - dpo


def working_capital_locked(monthly_sales: float, ccc: float) -> float:
    """Approximate WC locked = (monthly sales / 30) * CCC"""
    daily_sales = monthly_sales / 30.0
    return daily_sales * ccc


def gst_cash_impact(monthly_sales: float, gst_rate: float) -> float:
    """
    Simplified estimate of cash blocked in GST.
    Assumes ~1/3 of the month's GST liability is temporarily locked
    before input credit or refund is realised.
    """
    monthly_gst = monthly_sales * (gst_rate / 100.0)
    return monthly_gst / 3.0


def runway_days(cash_balance: float, monthly_sales: float, wc_locked: float, gst_impact: float) -> float:
    """
    Rough runway = available cash / daily net burn.
    Daily burn approximated as (WC locked + GST impact) / 30.
    """
    daily_requirement = (wc_locked + gst_impact) / 30.0
    if daily_requirement <= 0:
        return float("inf")
    return cash_balance / daily_requirement


def recommend(runway: float) -> str:
    if runway < 15:
        return "Short runway — consider invoice discounting, tighter collections, or short-term working capital loan."
    elif runway < 45:
        return "Moderate runway — monitor receivables closely and negotiate better supplier terms."
    else:
        return "Healthy runway — good buffer for growth or unexpected delays."


def format_inr(amount: float) -> str:
    """Indian number formatting with ₹"""
    return f"₹{amount:,.0f}"


def main():
    parser = argparse.ArgumentParser(description="MSME Cash-Flow Runway Estimator")
    parser.add_argument("--monthly-sales", type=float, default=750_000,
                        help="Average monthly sales in INR")
    parser.add_argument("--dso", type=float, default=42,
                        help="Days Sales Outstanding")
    parser.add_argument("--dpo", type=float, default=28,
                        help="Days Payable Outstanding")
    parser.add_argument("--inventory-days", type=float, default=22,
                        help="Inventory holding days")
    parser.add_argument("--gst-rate", type=float, default=18,
                        help="GST rate in percent")
    parser.add_argument("--cash-balance", type=float, default=380_000,
                        help="Current cash balance in INR")

    args = parser.parse_args()

    inputs = CashFlowInputs(
        monthly_sales=args.monthly_sales,
        dso=args.dso,
        dpo=args.dpo,
        inventory_days=args.inventory_days,
        gst_rate=args.gst_rate,
        cash_balance=args.cash_balance,
    )

    ccc = calculate_ccc(inputs.dso, inputs.inventory_days, inputs.dpo)
    wc = working_capital_locked(inputs.monthly_sales, ccc)
    gst = gst_cash_impact(inputs.monthly_sales, inputs.gst_rate)
    runway = runway_days(inputs.cash_balance, inputs.monthly_sales, wc, gst)
    rec = recommend(runway)

    print("=== MSME Cash-Flow Runway Estimate ===")
    print(f"Monthly Sales          : {format_inr(inputs.monthly_sales)}")
    print(f"Cash Conversion Cycle  : {ccc:.0f} days")
    print(f"Working Capital Locked : {format_inr(wc)}")
    print(f"GST Cash Impact (est.) : {format_inr(gst)}")
    print(f"Cash-Flow Runway       : {runway:.1f} days")
    print(f"Recommendation         : {rec}")


if __name__ == "__main__":
    main()
