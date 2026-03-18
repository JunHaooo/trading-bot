import numpy as np
from config import THRESHOLD, MIN_HISTORY


def pair_trading(price_history):
    btc = price_history["BTC/USD"]
    eth = price_history["ETH/USD"]

    if len(btc) < MIN_HISTORY:
        return None

    ratio_series = np.array(btc) / np.array(eth)
    current_ratio = ratio_series[-1]
    mean_ratio = np.mean(ratio_series)

    if current_ratio > mean_ratio * (1 + THRESHOLD):
        return "SELL_BTC_BUY_ETH"

    elif current_ratio < mean_ratio * (1 - THRESHOLD):
        return "BUY_BTC_SELL_ETH"

    return None