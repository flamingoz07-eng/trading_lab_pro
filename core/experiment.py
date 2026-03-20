import random

def simulate_market(steps=1000):
    price = 100
    prices = []

    for _ in range(steps):
        price += random.uniform(-1, 1)
        prices.append(price)

    return prices


def run_strategy(prices, tp_pct, sl_pct):

    capital = 1_000_000
    position = None
    entry_price = 0
    wins = 0
    losses = 0

    for price in prices:

        # abrir posición si no hay
        if position is None:
            position = "LONG"
            entry_price = price
            continue

        change_pct = (price - entry_price) / entry_price

        # take profit
        if change_pct >= tp_pct:
            capital *= (1 + tp_pct)
            wins += 1
            position = None

        # stop loss
        elif change_pct <= -sl_pct:
            capital *= (1 - sl_pct)
            losses += 1
            position = None

    total_trades = wins + losses
    win_rate = wins / total_trades if total_trades > 0 else 0

    return capital, total_trades, win_rate


# ----------------------
# EXPERIMENTO
# ----------------------

prices = simulate_market(2000)

# Scalping
scalp_capital, scalp_trades, scalp_wr = run_strategy(prices, 0.005, 0.005)

# Swing
swing_capital, swing_trades, swing_wr = run_strategy(prices, 0.02, 0.02)

print("===== RESULTADOS =====")
print("\nSCALPING")
print("Capital final:", round(scalp_capital, 2))
print("Trades:", scalp_trades)
print("Win Rate:", round(scalp_wr * 100, 2), "%")

print("\nSWING")
print("Capital final:", round(swing_capital, 2))
print("Trades:", swing_trades)
print("Win Rate:", round(swing_wr * 100, 2), "%")