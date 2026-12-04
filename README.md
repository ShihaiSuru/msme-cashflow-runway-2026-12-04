# MSME Cash-Flow Runway Estimator (2026-12-04)

Practical starter tool for Indian MSMEs to estimate cash-flow runway and working capital requirements.

## The Problem

Indian MSMEs frequently face cash-flow gaps because money is locked in receivables, inventory, and GST credit. Delayed customer payments (high DSO), slow supplier terms, and the time between paying GST and claiming input credit create working capital pressure. Most small businesses lack a simple way to quantify how many days of runway they have or how much extra capital is tied up.

## The Solution

This repository provides a clean, commented Python script that calculates:

- Cash Conversion Cycle (CCC)
- Working capital locked in operations
- Estimated cash-flow runway (days)
- GST cash-flow impact (simplified)

It is designed as a demo / foundation that can be extended with real invoice data, UPI statements, or an AI layer for anomaly detection and forecasting.

## Quick Start

```bash
python cashflow_estimator.py
```

Or with custom numbers:

```bash
python cashflow_estimator.py --monthly-sales 850000 --dso 45 --dpo 30 --inventory-days 25 --gst-rate 18 --cash-balance 420000
```

## Example Output

```
=== MSME Cash-Flow Runway Estimate ===
Monthly Sales          : ₹8,50,000
Cash Conversion Cycle  : 40 days
Working Capital Locked : ₹11,33,333
GST Cash Impact (est.) : ₹51,000
Cash-Flow Runway       : 11.2 days
Recommendation         : Short runway — consider invoice discounting or tighter collections.
```

## Inputs Explained

| Input            | Meaning                              | Typical MSME Range |
|------------------|--------------------------------------|--------------------|
| Monthly Sales    | Average monthly revenue (₹)         | 2L – 50L+          |
| DSO              | Days Sales Outstanding (receivables) | 30–60 days         |
| DPO              | Days Payable Outstanding             | 15–45 days         |
| Inventory Days   | Days of stock held                   | 15–40 days         |
| GST Rate         | Applicable GST %                     | 5 / 12 / 18 / 28   |
| Cash Balance     | Current liquid cash (₹)             | —                  |

## Extending This Tool

- Parse real GST invoices (JSON/CSV from GST portal or accounting software)
- Reconcile UPI / bank statements
- Add simple AI forecasting (e.g., Prophet or linear regression on historical sales)
- Build a Streamlit / Gradio dashboard
- Connect to Tally / Busy / Zoho Books exports

## License

MIT — free for commercial and personal use. Built to help Indian MSMEs understand their cash position faster.

---

*Created as a practical fintech demo for MSME cash-flow systems.*
