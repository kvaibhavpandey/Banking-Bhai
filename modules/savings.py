def calculate_savings_goal(target_amount, months):
    if months <= 0:
        return None
    per_month = target_amount / months
    return round(per_month, 2)
