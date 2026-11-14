import requests

stock_symbol = input("Enter Stock Symbol (e.g. TSLA, AAPL, MSFT, GOOGL): ").upper()
company_name = input("Enter Company Name: ")

STOCK_API_KEY = "8PN8V8J1I90SL8P3"
NEWS_API_KEY = "294c68e0d6a04a6ebe5d53744c13fabb"

# Get stock data
stock_params = {
    "function": "TIME_SERIES_DAILY",
    "symbol": stock_symbol,
    "apikey": STOCK_API_KEY
}

response = requests.get(
    "https://www.alphavantage.co/query",
    params=stock_params
)

data = response.json()["Time Series (Daily)"]

data_list = list(data.values())

yesterday = float(data_list[0]["4. close"])
previous = float(data_list[1]["4. close"])

difference = yesterday - previous
percentage = round(abs(difference) / previous * 100, 2)

arrow = "Up(increase)" if difference > 0 else "down(decrease)"

print(f"\n{stock_symbol}: {arrow}{percentage}%")


if percentage > 3:

    news_params = {
        "q": company_name,
        "apiKey": NEWS_API_KEY,
        "language": "en"
    }

    news_response = requests.get(
        "https://newsapi.org/v2/everything",
        params=news_params
    )

    articles = news_response.json()["articles"][:3]

    print("\nTop News:")

    for article in articles:
        print( article["title"])
        print( article["description"])

else:
    print("No significant price movement detected.")