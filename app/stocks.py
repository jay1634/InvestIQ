# InvestIQ - Stock Data Management

stocks = {
        "RELIANCE" : {
            "company" : "Reliance Industries",
            "exchange" : "NSE",
            "price" : 1250.00,
            "previous_close" : 1200.00
            },
        "TCS" : {
            "company" : "TATA Consultancy Services",
            "exchange" : "NSE",
            "price" : 3450.00,
            "previous_close" : 3500.00
            },
        "INFY" : {
            "company" : "INFOSYS",
            "exchange" : "NSE",
            "price" : 1550.00,
            "previous_close" : 1500.00
            },
        "HDFC" : {
            "company" : "HDFC Bank",
            "exchange" : "NSE",
            "price" : 1770.00,
            "previous_close" : 1700.00
            },
        "ITC" : {
            "company" : "ITC Limited",
            "exchange" : "NSE",
            "price" : 450.00,
            "previous_close" : 500.00
            }
        }

def get_all_stocks():
    return stocks

def search_stock(symbol):
    return stocks.get(symbol.upper())

def calculate_percentage_change(price,previous_close):
    change = ((price-previous_close)/(previous_close))*100
    return round(change,2)
