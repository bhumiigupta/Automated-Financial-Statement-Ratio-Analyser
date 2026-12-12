import pandas as pd


def _safe_get(series: pd.Series, possible_keys: list[str]) -> float | None:
    """
    Looks up the first matching accounting line item from Yahoo Finance's
    Balance Sheet or Income Statement, returning None if missing/NaN.
    """
    for key in possible_keys:
        if key in series.index and pd.notna(series[key]):
            return float(series[key])
    return None


def _safe_divide(numerator: float | None, denominator: float | None) -> float | None:
    """Safely divides two numbers, returning None if inputs are missing or zero."""
    if numerator is None or denominator is None or denominator == 0:
        return None
    return numerator / denominator


def calculate_ratios(financial_data: dict) -> list[dict]:
    """
    Computes core Liquidity, Leverage, Profitability, and Efficiency ratios
    from the fetched Balance Sheet and Income Statement.
    """
    bs = financial_data["balance_sheet"]
    inc = financial_data["income_statement"]

    # Extract key Balance Sheet items
    current_assets = _safe_get(bs, ["Current Assets"])
    inventory = _safe_get(bs, ["Inventory"]) or 0.0
    current_liabilities = _safe_get(bs, ["Current Liabilities"])
    total_assets = _safe_get(bs, ["Total Assets"])
    total_debt = _safe_get(bs, ["Total Debt"])
    total_equity = _safe_get(bs, ["Stockholders Equity", "Total Equity Gross Minority Interest"])

    # Extract key Income Statement items
    revenue = _safe_get(inc, ["Total Revenue", "Operating Revenue"])
    gross_profit = _safe_get(inc, ["Gross Profit"])
    net_income = _safe_get(inc, ["Net Income"])

    # Calculate ratios
    current_ratio = _safe_divide(current_assets, current_liabilities)
    quick_ratio = _safe_divide(
        (current_assets - inventory) if current_assets is not None else None,
        current_liabilities,
    )
    debt_to_equity = _safe_divide(total_debt, total_equity)
    debt_to_assets = _safe_divide(total_debt, total_assets)
    gross_margin = _safe_divide(gross_profit, revenue)
    net_margin = _safe_divide(net_income, revenue)
    roe = _safe_divide(net_income, total_equity)
    asset_turnover = _safe_divide(revenue, total_assets)

    def fmt(val: float | None, as_percent: bool = False) -> str:
        if val is None:
            return "N/A"
        return f"{val * 100:.2f}%" if as_percent else f"{val:.2f}x"

    return [
        {"Category": "Liquidity", "Ratio": "Current Ratio", "Value": fmt(current_ratio)},
        {"Category": "Liquidity", "Ratio": "Quick Ratio", "Value": fmt(quick_ratio)},
        {"Category": "Leverage", "Ratio": "Debt-to-Equity", "Value": fmt(debt_to_equity)},
        {"Category": "Leverage", "Ratio": "Debt-to-Assets", "Value": fmt(debt_to_assets, True)},
        {"Category": "Profitability", "Ratio": "Gross Profit Margin", "Value": fmt(gross_margin, True)},
        {"Category": "Profitability", "Ratio": "Net Profit Margin", "Value": fmt(net_margin, True)},
        {"Category": "Profitability", "Ratio": "Return on Equity (ROE)", "Value": fmt(roe, True)},
        {"Category": "Efficiency", "Ratio": "Asset Turnover", "Value": fmt(asset_turnover)},
    ]


if __name__ == "__main__":
    from data_fetcher import fetch_financial_statements

    sample_data = fetch_financial_statements("AAPL")
    for row in calculate_ratios(sample_data):
        print(f"{row['Category']:<15} | {row['Ratio']:<24} | {row['Value']}")