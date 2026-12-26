# Supplier & Product Profitability Pipeline (Python)

A lightweight, reproducible Python script for cleaning noisy wholesale/supplier product exports, calculating unit economics (landed cost, platform fees, net profit, and margin), and ranking candidate products by operational constraints (weight and fragility).

## What It Does
- Drops incomplete supplier rows missing cost, shipping, or price fields.
- Calculates **landed cost**, **platform fees**, **net profit**, and **net margin (%)**.
- Scores and ranks products using clear rule-based criteria (margin >= 50%, non-fragile, lightweight <= 180g).

## How to Run
1. Install the required package:
   `pip install -r requirements.txt`
2. Run the script:
   `python pipeline.py`
