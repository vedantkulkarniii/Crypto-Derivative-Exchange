import math

# --- Mark Price Calculation ---
def mark_price(index_price, funding_rate):
    return index_price * (1 + funding_rate)

# --- Funding Rate ---
def funding_payment(position_size, funding_rate):
    return position_size * funding_rate

# --- PnL Calculation ---
def pnl(entry_price, current_price, position_size, side="long"):
    if side == "long":
        return (current_price - entry_price) * position_size
    else:
        return (entry_price - current_price) * position_size

# --- Liquidation Price ---
def liquidation_price(entry_price, leverage, side="long"):
    if side == "long":
        return entry_price * (1 - 1/leverage)
    else:
        return entry_price * (1 + 1/leverage)

# --- Insurance Fund ---
insurance_fund = 100000

def update_insurance(loss):
    global insurance_fund
    insurance_fund += loss

# --- Risk Dashboard ---
def risk_ratio(collateral, position_value):
    return collateral / position_value

# --- Example Usage ---
if __name__ == "__main__":
    index_price = 30000
    funding_rate_val = 0.0001

    print("Mark Price:", mark_price(index_price, funding_rate_val))
    print("Funding Payment:", funding_payment(1000, funding_rate_val))
    print("PnL:", pnl(30000, 31000, 1, "long"))
    print("Liquidation Price:", liquidation_price(30000, 10, "long"))
    print("Risk Ratio:", risk_ratio(1000, 10000))
