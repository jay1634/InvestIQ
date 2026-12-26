# InvestIQ - Investment Research Platform

from stocks import ( get_all_stocks , search_stock , calculate_percentage_change)

def display_stocks():
    print("\n INVESTIQ STOCK EXPLORER")

    for symbol, details in get_all_stocks().items():
        print(f"{symbol}-{details['company']}")

def display_stock_details (symbol):
    stock = search_stock(symbol)

    if stock is None:
        print("\n Stock not found")
        return

    change = calculate_percentage_change (stock["price"],stock["previous_close"])

    print ("\n STOCK DETAILS")
    print (f"Company : {stock['company']}")
    print (f"Exchange : {stock['exchange']}")
    print (f"Currnet price : RS.{stock['price']}")
    print (f"Previous Close : RS.{stock['previous_close']}")
    print (f"Percentage change : {change}%")

if __name__ == "__main__":
    display_stocks()

    symbol = input("\n Enter stock symbol to search: ")

    display_stock_details(symbol)