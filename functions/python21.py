def price_after_discount(price, discount=10):
    discount_amount = price * discount / 100
    final_price = price - discount_amount
    return float(final_price)


print(price_after_discount(2000))
print(price_after_discount(2000, 25))