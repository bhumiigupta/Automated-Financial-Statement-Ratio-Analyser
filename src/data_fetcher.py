import yfinance as yf
import pandas as pd 
def fetch_financial_statements(ticker_symbol: str) -> dict:
    """
    Fetches the latest annual Balance Sheet and Income Statement
    for a given stock ticker using Yahoo Finance.
    """
    ticker = yf.Ticker(ticker_symbol)

    # Pull annual financial statements (returned as pandas DataFrames)
    balance_sheet = ticker.balance_sheet
    income_statement = ticker.financials

    if balance_sheet.empty or income_statement.empty:
        raise ValueError(
            f"No financial statement data found for ticker '{ticker_symbol}'. "
            "Check that the ticker symbol is valid (e.g., 'AAPL' or 'D05.SI')."
        )

    company_name = ticker.info.get("longName", ticker_symbol.upper())

    # Grab the most recent fiscal year column (column index 0)
    latest_bs = balance_sheet.iloc[:, 0]
    latest_is = income_statement.iloc[:, 0]
    fiscal_date = str(balance_sheet.columns[0].date())

    return {
        "company_name": company_name,
        "ticker": ticker_symbol.upper(),
        "fiscal_date": fiscal_date,
        "balance_sheet": latest_bs,
        "income_statement": latest_is,
    }


if __name__ == "__main__":
    data = fetch_financial_statements("AAPL")
    print(f"Company: {data['company_name']} ({data['ticker']})")
    print(f"Latest Fiscal Year End: {data['fiscal_date']}")
    print("\nSample Balance Sheet Items:")
    print(data["balance_sheet"].head(5))