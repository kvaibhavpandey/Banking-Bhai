import math

def calculate_fd(principal, rate, years):
    amount = principal * math.pow((1 + rate/100), years)
    return round(amount, 2)

def calculate_sip(monthly_investment, rate, years):
    # rate: annual %, convert to monthly
    r = rate / 100 / 12
    n = years * 12
    if r == 0:
        return monthly_investment * n
    amount = monthly_investment * ((math.pow(1 + r, n) - 1) / r) * (1 + r)
    return round(amount, 2)
