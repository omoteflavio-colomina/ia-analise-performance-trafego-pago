"""Análise básica e reproduzível da base fictícia do estudo.

Uso:
    pip install pandas
    python scripts/analise_campanhas.py
"""

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "original" / "muse_paid_media_synthetic_data.csv"


def summarize(frame: pd.DataFrame) -> dict[str, float]:
    investment = frame["investment_brl"].sum()
    impressions = frame["impressions"].sum()
    clicks = frame["link_clicks"].sum()
    add_to_cart = frame["add_to_cart"].sum()
    purchases = frame["purchases"].sum()
    revenue = frame["revenue_brl"].sum()

    return {
        "investment_brl": investment,
        "impressions": impressions,
        "clicks": clicks,
        "add_to_cart": add_to_cart,
        "purchases": purchases,
        "revenue_brl": revenue,
        "cpm": investment / impressions * 1000,
        "ctr_pct": clicks / impressions * 100,
        "cpc": investment / clicks,
        "click_to_cart_pct": add_to_cart / clicks * 100,
        "cart_to_purchase_pct": purchases / add_to_cart * 100,
        "click_to_purchase_pct": purchases / clicks * 100,
        "cpa": investment / purchases if purchases else float("nan"),
        "roas": revenue / investment,
        "ticket": revenue / purchases if purchases else float("nan"),
    }


def print_summary(title: str, values: dict[str, float]) -> None:
    print(f"\n{title}")
    for key, value in values.items():
        print(f"- {key}: {value:,.2f}")


def main() -> None:
    data = pd.read_csv(DATA_PATH, encoding="utf-8-sig", parse_dates=["date"])

    expected_rows = data["campaign_id"].nunique() * data["date"].nunique()
    print("Validação da base fictícia")
    print(f"- Linhas: {len(data)}")
    print(f"- Campanhas: {data['campaign_id'].nunique()}")
    print(f"- Dias: {data['date'].nunique()}")
    print(f"- Grade campanha-dia completa: {len(data) == expected_rows}")
    print(f"- Valores ausentes: {int(data.isna().sum().sum())}")
    print(f"- Duplicidades campanha-dia: {int(data.duplicated(['campaign_id', 'date']).sum())}")

    print_summary("Totais do período", summarize(data))

    print("\nResumo por campanha")
    rows = []
    for campaign_id, group in data.groupby("campaign_id"):
        row = {"campaign_id": campaign_id}
        row.update(summarize(group))
        rows.append(row)
    print(pd.DataFrame(rows).round(2).to_string(index=False))

    camp02 = data[data["campaign_id"] == "CAMP_02"]
    before = camp02[camp02["date"].dt.day < 20]
    after = camp02[camp02["date"].dt.day >= 20]
    print_summary("CAMP_02 — 01 a 19/11/2026", summarize(before))
    print_summary("CAMP_02 — 20 a 30/11/2026", summarize(after))


if __name__ == "__main__":
    main()
