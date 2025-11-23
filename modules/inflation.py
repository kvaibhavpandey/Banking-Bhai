def inflation_adjustment(current_amount, inflation_rate, years):
    factor = (1 + inflation_rate/100) ** years
    future_cost = current_amount * factor
    return round(future_cost, 2)
