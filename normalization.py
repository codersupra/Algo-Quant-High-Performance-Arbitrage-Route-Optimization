# Sample data from two different exchanges
data_exch1 = {'s': 'AAPL', 'p': 180.50, 't': 1672617600000}
data_exch2 = {'symbol': 'APPL', 'price': 180.52, 'timestamp': '2023-01-02T09:00:00Z'}

def normalize_data(data):
    if 's' in data: # It's from exchange 1
        return {
            'symbol': data['s'],
            'price': float(data['p']),
            'timestamp': pd.to_datetime(data['t'], unit='ms')
        }
    elif 'symbol' in data: # It's from exchange 2
        return {
            'symbol': data['symbol'],
            'price': float(data['price']),
            'timestamp': pd.to_datetime(data['timestamp'])
        }
    return None

normalized_data_1 = normalize_data(data_exch1)
normalized_data_2 = normalize_data(data_exch2)

print(normalized_data_1)
print(normalized_data_2)