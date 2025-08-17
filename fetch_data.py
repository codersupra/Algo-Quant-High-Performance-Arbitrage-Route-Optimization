import requests
import pandas as pd

# Replace with your actual API key and endpoint
API_KEY = "YOUR_API_KEY"
symbol = "AAPL"
endpoint = f"https://finnhub.io/api/v1/stock/candle?symbol={symbol}&resolution=D&from=1672531200&to=1672617600&token={API_KEY}"

response = requests.get(endpoint)
data = response.json()

# Load into a pandas DataFrame for easy manipulation
df = pd.DataFrame(data)
print(df.head())