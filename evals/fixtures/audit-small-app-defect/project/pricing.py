def ticket_total(count):
    price = 450 if count > 10 else 500
    return count * price
