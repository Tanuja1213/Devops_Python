import requests

api_key = "QGHMRCNXSP88XL8Z1" # Step1 get API Key

api_url="https://www.alphavantage.co" # Step 2 Find the base URL 

# symbol= "IBM"

# quary = f"/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={api_key}"

# print(api_url+quary)


symbol = input("Enter the Symbol you want Eg: IBM, AMZN, GOGL etc :  ")

def get_stock_market_data(symbol):
    quary = f"/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={api_key}"
    response = requests.get(url=api_url+quary)

    for key, value in response.json().items():
        if key == "Time Series (Daily)":
            continue               # continew used to skip 
        else:

            print(key,value)

get_stock_market_data(symbol)