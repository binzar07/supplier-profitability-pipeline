"""
Automated Supplier & Product Profitability Evaluation Pipeline
Cleans noisy supplier CSV records, computes landed cost and net margin,
and ranks candidate products using transparent rule-based scoring.
"""

import pandas as pd


def load_sample_supplier_data() -> pd.DataFrame:
    """Representative sample mimicking noisy 1688/wholesale CSV exports."""
    return pd.DataFrame(
        [
            {"sku": "BL-001", "product": "Collagen Eye Patches", "unit_cost_usd": 1.15, "shipping_usd": 0.65, "sale_price_usd": 12.99, "weight_g": 85, "fragile": False},
            {"sku": "BL-002", "product": "Glass Serum Bottle", "unit_cost_usd": 2.40, "shipping_usd": 1.80, "sale_price_usd": 14.50, "weight_g": 210, "fragile": True},
            {"sku": "BM-003", "product": "Argan Hair Mask", "unit_cost_usd": 1.80, "shipping_usd": 0.90, "sale_price_usd": 16.99, "weight_g": 150, "fragile": False},
            {"sku": "BL-004", "product": "Overnight Wrapping Mask", "unit_cost_usd": None, "shipping_usd": 0.70, "sale_price_usd": 15.00, "weight_g": 95, "fragile": False},
        ]
    )


def evaluate_products(df: pd.DataFrame, platform_fee_pct: float = 0.15) -> pd.DataFrame:
    """Cleans missing rows and computes unit economics + sourcing score."""
    cleaned = df.dropna(subset=["unit_cost_usd", "shipping_usd", "sale_price_usd"]).copy()

    cleaned["landed_cost_usd"] = cleaned["unit_cost_usd"] + cleaned["shipping_usd"]
    cleaned["platform_fee_usd"] = cleaned["sale_price_usd"] * platform_fee_pct
    cleaned["net_profit_usd"] = (
        cleaned["sale_price_usd"] - cleaned["landed_cost_usd"] - cleaned["platform_fee_usd"]
    )
    cleaned["net_margin_pct"] = (cleaned["net_profit_usd"] / cleaned["sale_price_usd"]) * 100.0

    # Simple sourcing rule: prefer non-fragile, lightweight (<= 180g), margin >= 50%
    cleaned["score"] = (
        (cleaned["net_margin_pct"] >= 50.0).astype(int) * 40
        + (~cleaned["fragile"]).astype(int) * 35
        + (cleaned["weight_g"] <= 180).astype(int) * 25
    )

    cols = ["sku", "product", "landed_cost_usd", "net_profit_usd", "net_margin_pct", "score"]
    return cleaned[cols].sort_values(by="score", ascending=False).round(2)


def main():
    raw_df = load_sample_supplier_data()
    ranked = evaluate_products(raw_df)
    print("\n=== Ranked Product Sourcing Evaluation ===")
    print(ranked.to_string(index=False))


if __name__ == "__main__":
    main()
  
