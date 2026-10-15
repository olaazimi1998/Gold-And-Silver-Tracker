import yfinance as yf


def get_price(symbol, name):
    ticker = yf.Ticker(symbol)

    data = ticker.history(period="1d")
    if not data.empty:
        price = data['close'].iloc[-1]
        print(f"{name} ({symbol}): ${price: 2f}")
        return price
    else:
        print(f"i cant get the {name} price.")

if __name__ == "__main__":
    print("__Fetching live price__")

    get_price("GC=F", "Gold")
    get_price("SI=F", "Silver")
    print("__Complete__")

