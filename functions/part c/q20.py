#c4
def price_after_discount(price, discount=10):
    discount_amount = price * discount / 100

    return price - discount_amount

print(price_after_discount(2000))
print(price_after_discount(2000, 25))