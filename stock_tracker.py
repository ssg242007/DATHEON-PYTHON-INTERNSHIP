import csv
from datetime import datetime
import os

# Predefined stock prices (INR sample rates)
STOCK_PRICES = {
    "TCS": 3950.50,
    "INFY": 1620.00,
    "RELIANCE": 2980.75,
    "HDFCBANK": 1540.25,
    "WIPRO": 485.60,
    "TATAMOTORS": 920.40
}

LOG_FILE = "portfolio_logs.csv"

def display_stocks():
    print("\n--- Available Stocks ---")
    for ticker, price in STOCK_PRICES.items():
        print(f"{ticker:<12}: ₹{price:.2f}")
    print("------------------------")

def save_to_csv(portfolio_data, total_value):
    file_exists = os.path.isfile(LOG_FILE)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(LOG_FILE, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Timestamp", "Stock Ticker", "Quantity", "Price per Share (INR)", "Total Value (INR)"])
        
        for item in portfolio_data:
            writer.writerow([
                timestamp,
                item["ticker"],
                item["quantity"],
                f"{item['price']:.2f}",
                f"{item['value']:.2f}"
            ])
        writer.writerow([timestamp, "TOTAL PORTFOLIO", "-", "-", f"{total_value:.2f}"])
    print(f"\nData successfully saved to '{LOG_FILE}'!")

def main():
    print("=== Stock Portfolio Performance Tracker ===")
    portfolio = []
    
    while True:
        display_stocks()
        ticker = input("Stock ticker enter karein (ya finish karne ke liye 'done' likhein): ").strip().upper()
        
        if ticker == "DONE":
            break
        if ticker not in STOCK_PRICES:
            print("Invalid ticker! List mein se koi stock chunein.")
            continue
            
        try:
            qty = int(input(f"{ticker} ki quantity enter karein: "))
            if qty <= 0:
                print("Quantity 0 se zyada honi chahiye.")
                continue
        except ValueError:
            print("Please ek valid number enter karein.")
            continue
            
        price = STOCK_PRICES[ticker]
        value = price * qty
        portfolio.append({
            "ticker": ticker,
            "quantity": qty,
            "price": price,
            "value": value
        })
        print(f"Added: {qty} shares of {ticker} = ₹{value:.2f}")
        
    if not portfolio:
        print("\nPortfolio khali hai. Exiting...")
        return
        
    print("\n=== Portfolio Valuation Summary ===")
    total_investment = sum(item["value"] for item in portfolio)
    for item in portfolio:
        print(f"{item['ticker']:<12} | Qty: {item['quantity']:<4} | Price: ₹{item['price']:<8.2f} | Value: ₹{item['value']:.2f}")
    print("-" * 55)
    print(f"Total Portfolio Value: ₹{total_investment:.2f}")
    
    save_choice = input("\nKya is valuation ko CSV mein log karna hai? (y/n): ").strip().lower()
    if save_choice == "y":
        save_to_csv(portfolio, total_investment)

if __name__ == "__main__":
    main()
