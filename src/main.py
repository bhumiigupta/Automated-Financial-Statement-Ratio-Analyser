from tabulate import tabulate
from data_fetcher import fetch_financial_statements
from ratio_calculator import calculate_ratios


def run_analyser():
    print("=" * 60)
    print("   AUTOMATED FINANCIAL STATEMENT RATIO ANALYSER")
    print("=" * 60)
    print("Enter a stock ticker symbol (e.g., AAPL, MSFT, TSLA, D05.SI)")
    print("Type 'exit' or 'quit' to close.\n")

    while True:
        ticker = input("Stock Ticker > ").strip()

        if ticker.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        if not ticker:
            continue

        try:
            print(f"\nFetching latest annual statements for {ticker.upper()}...")
            data = fetch_financial_statements(ticker)
            ratios = calculate_ratios(data)

            print(f"\nCompany: {data['company_name']} ({data['ticker']})")
            print(f"Fiscal Period Ending: {data['fiscal_date']}\n")
            print(tabulate(ratios, headers="keys", tablefmt="fancy_grid"))
            print()

        except Exception as e:
            print(f"\n[Error] {e}\n")


if __name__ == "__main__":
    run_analyser()
    