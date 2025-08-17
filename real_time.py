import websocket
import json

def on_message(ws, message):
    data = json.loads(message)
    # The 'data' dictionary will contain real-time updates
    # This is where you would process and normalize the data
    print(data)

def on_error(ws, error):
    print(f"### error ### {error}")

def on_close(ws, close_status_code, close_msg):
    print("### closed ###")

def on_open(ws):
    # This is a sample subscription message for Binance
    # You would send a similar message to your chosen exchange
    ws.send('{"method":"SUBSCRIBE","params":["btcusdt@trade"],"id":1}')

if __name__ == "__main__":
    websocket.enableTrace(True)
    ws = websocket.WebSocketApp("wss://stream.binance.com:9443/ws",
                              on_open=on_open,
                              on_message=on_message,
                              on_error=on_error,
                              on_close=on_close)
    ws.run_forever()