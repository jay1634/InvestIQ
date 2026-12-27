# InvestIQ - Investment Research Platform

from stocks import ( get_all_stocks,
                    search_stock,
                    calculate_percentage_change,
                    search_stocks,
                    get_stock_performance,
                    get_gainers,
                    get_losers,
                    sort_stocks_by_performance,
                    )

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

def display_stock_list(stocks):

    if not stocks:
        print("\n No stocks found")
        return

    print ("\n STOCK RESULTS")

    for symbol, details in stocks.items():
        change = calculate_percentage_change(details["price"], details["previous_close"])
        print(f"{symbol}-{details['company']} : RS.{details['price']} ({change}%)")

def display_sorted_stocks():
    stocks = sort_stocks_by_performance()

    print("\n STOCKS SORTED BY PERFORMANCE")

    for symbol, details in stocks():
        change = calculate_percentage_change(details["price"], details["previous_close"])
        print(f"{symbol}-{details['company']} : RS.{details['price']} ({change}%)")

def main():

    while True:
        print("\n INVESTIQ STOCK EXPLORER")
        print("1. Display all stocks")
        print("2. Search stock")
        print("3. Display gainers")
        print("4. Display losers")
        print("5. Sort stocks by performance")
        print("6. Exit")

        choice = input("\n Enter your choice (1-6): ")

        if choice == "1":
            display_stock_list(get_all_stocks())

        elif choice == "2":
            query = input("\n Enter stock symbol to search: ")
            results = search_stocks(query)
            display_stock_list(results)

        elif choice == "3":
            display_stock_list(get_gainers())

        elif choice == "4":
            display_stock_list(get_losers())

        elif choice == "5":
            display_sorted_stocks()

        elif choice == "6":
            print("\n Exiting InvestIQ. Goodbye!")
            break   

        else:
            print("\n Invalid choice. Please try again.")

if __name__ == "__main__":
    main()