def split_bill(total_amount, people_count):
    if people_count <= 0:
        return None
    each = total_amount / people_count
    return round(each, 2)
