def stock_portfolio_tracker():
    stock_prices = {
        "AAPL": 180.0,
        "TSLA": 250.0,
        "GOOGL": 140.0,
        "MSFT": 370.0,
        "AMZN": 150.0
    }
    
    portfolio = {}
    print("=== Stock Portfolio Tracker ===")
    print("Available stocks and prices:")
    for stock, price in stock_prices.items():
        print(f"  {stock}: ${price:.2f}")
    print("\nEnter your stocks (type 'done' when finished):")
    
    while True:
        symbol = input("\nEnter stock symbol (e.g., AAPL): ").upper().strip()
        if symbol == "DONE":
            break
            
        if symbol not in stock_prices:
            print("Stock not found in price list. Please enter a valid stock symbol.")
            continue
            
        try:
            quantity = int(input(f"Enter quantity for {symbol}: "))
            if quantity <= 0:
                print("Quantity must be greater than 0.")
                continue
            portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        except ValueError:
            print("Invalid input. Please enter a valid integer for quantity.")
    total_investment = 0.0
    summary_lines = ["=== Portfolio Summary ==="]
    
    for symbol, qty in portfolio.items():
        price = stock_prices[symbol]
        value = price * qty
        total_investment += value
        line = f"{symbol}: {qty} shares @ ${price:.2f} = ${value:.2f}"
        summary_lines.append(line)
        
    summary_lines.append(f"\nTotal Investment Value: ${total_investment:.2f}")
  
    print("\n" + "\n".join(summary_lines))
    
    save_option = input("\nWould you like to save the result to a text file? (y/n): ").lower().strip()
    if save_option == 'y':
        filename = "portfolio_summary.txt"
        with open(filename, "w") as file:
            file.write("\n".join(summary_lines))
        print(f"Portfolio saved to {filename} successfully!")

if __name__ == "__main__":
    stock_portfolio_tracker()
