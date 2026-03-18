import time
from api import get_ticker, place_order
from strategy import pair_trading
from state import price_history, last_trade_time
from config import SLEEP_TIME, MAX_HISTORY, TRADE_SIZE_BTC, TRADE_SIZE_ETH


def update_prices(ticker):
    data = ticker.get("Data", {})

    for pair in price_history:
        if pair in data:
            price = data[pair]["LastPrice"]
            price_history[pair].append(price)

            if len(price_history[pair]) > MAX_HISTORY:
                price_history[pair].pop(0)


def execute(signal):
    global last_trade_time

    if signal == "SELL_BTC_BUY_ETH":
        print("Signal: SELL BTC, BUY ETH")
        place_order("BTC/USD", "SELL", TRADE_SIZE_BTC)
        place_order("ETH/USD", "BUY", TRADE_SIZE_ETH)

    elif signal == "BUY_BTC_SELL_ETH":
        print("Signal: BUY BTC, SELL ETH")
        place_order("BTC/USD", "BUY", TRADE_SIZE_BTC)
        place_order("ETH/USD", "SELL", TRADE_SIZE_ETH)

    last_trade_time = time.time()


def main():
    print("Starting trading bot...")

    while True:
        try:
            ticker = get_ticker()
            update_prices(ticker)

            signal = pair_trading(price_history)

            if signal:
                execute(signal)

        except Exception as e:
            print("Error:", e)

        time.sleep(SLEEP_TIME)


if __name__ == "__main__":
    main()