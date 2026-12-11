"""Track a portfolio using prices entered by the user and log snapshots to CSV."""

import csv
from datetime import datetime
from pathlib import Path

CSV_PATH = Path("portfolio_summary.csv")
FIELDS = ("timestamp", "ticker", "shares", "buy_price", "current_price", "cost_basis", "market_value", "gain_loss", "gain_loss_percent")


def ask_number(prompt: str, *, allow_zero: bool = False) -> float:
    while True:
        try:
            value = float(input(prompt).strip())
            if value < 0 or (value == 0 and not allow_zero):
                print("Enter a positive number." if not allow_zero else "Enter zero or a positive number.")
                continue
            return value
        except ValueError:
            print("Enter a valid number, such as 12.50.")


def main() -> None:
    print("Portfolio tracker (enter prices in the same currency).")
    holdings = []
    while True:
        ticker = input("Ticker (or press Enter to finish): ").strip().upper()
        if not ticker:
            if holdings:
                break
            print("Add at least one holding before finishing.")
            continue
        buy = ask_number("Purchase price per share: ", allow_zero=True)
        current = ask_number("Current price per share: ", allow_zero=True)
        shares = ask_number("Number of shares: ")
        cost = buy * shares
        value = current * shares
        gain = value - cost
        percent = (gain / cost * 100) if cost else None
        holdings.append((ticker, shares, buy, current, cost, value, gain, percent))

    timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
    rows = []
    for ticker, shares, buy, current, cost, value, gain, percent in holdings:
        rows.append({"timestamp": timestamp, "ticker": ticker, "shares": f"{shares:.8g}",
                     "buy_price": f"{buy:.2f}", "current_price": f"{current:.2f}",
                     "cost_basis": f"{cost:.2f}", "market_value": f"{value:.2f}",
                     "gain_loss": f"{gain:.2f}",
                     "gain_loss_percent": "N/A (zero cost basis)" if percent is None else f"{percent:.2f}%"})

    new_file = not CSV_PATH.exists() or CSV_PATH.stat().st_size == 0
    with CSV_PATH.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if new_file:
            writer.writeheader()
        writer.writerows(rows)

    total_cost = sum(item[4] for item in holdings)
    total_value = sum(item[5] for item in holdings)
    print("\nPortfolio summary")
    print(f"{'Ticker':<10}{'Shares':>10}{'Cost basis':>15}{'Market value':>16}{'Gain / loss':>15}")
    for row in rows:
        print(f"{row['ticker']:<10}{float(row['shares']):>10g}{float(row['cost_basis']):>15.2f}{float(row['market_value']):>16.2f}{float(row['gain_loss']):>15.2f}")
    print(f"Total cost: {total_cost:.2f} | Current value: {total_value:.2f} | Gain/loss: {total_value - total_cost:.2f}")
    print(f"Snapshot appended to {CSV_PATH.resolve()}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nPortfolio entry cancelled.")
