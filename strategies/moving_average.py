# strategies/moving_average.py

def moving_average_strategy(prices, short=5, long=20):
    signals = []
    
    for i in range(len(prices)):
        if i < long:
            signals.append(None)
            continue
        
        short_ma = sum(prices[i-short:i]) / short
        long_ma = sum(prices[i-long:i]) / long
        
        if short_ma > long_ma:
            signals.append("BUY")
        elif short_ma < long_ma:
            signals.append("SELL")
        else:
            signals.append(None)
    
    return signals