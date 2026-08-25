stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

print("📈 Stock Portfolio Tracker")
print("--------------------------------")

print("Available Stocks:")
for stock, price in stock_prices.items():
    print(stock, "-> $", price)

while True:
    stock = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("❌ Stock not available.")
        continue

    quantity = int(input("Enter quantity: "))

    portfolio[stock] = portfolio.get(stock, 0) + quantity

print("\n📊 Portfolio Summary")
print("--------------------------------")

for stock, quantity in portfolio.items():

    price = stock_prices[stock]
    investment = price * quantity

    total_investment += investment

    print(
        stock,
        "- Quantity:", quantity,
        "- Price: $", price,
        "- Investment: $", investment
    )

print("--------------------------------")
print("💰 Total Investment: $", total_investment)

save_file = input("\nDo you want to save the result to a file? (yes/no): ")

if save_file.lower() == "yes":

    with open("portfolio.txt", "w") as file:

        file.write("Stock Portfolio Summary\n")
        file.write("-----------------------\n")

        for stock, quantity in portfolio.items():

            price = stock_prices[stock]
            investment = price * quantity

            file.write(
                f"{stock} - Quantity: {quantity} - "
                f"Price: ${price} - Investment: ${investment}\n"
            )

        file.write("-----------------------\n")
        file.write(f"Total Investment: ${total_investment}\n")

    print("✅ Portfolio saved to portfolio.txt")
    