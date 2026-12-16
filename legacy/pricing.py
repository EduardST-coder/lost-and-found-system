"""Розрахунок вартості замовлення."""

BULK_QUANTITY_THRESHOLD = 10
BULK_DISCOUNT_RATE = 0.05

CUSTOMER_DISCOUNTS = {
    "regular": (0.05, 0.10),
    "vip": (0.10, 0.15),
    "staff": (0.15, 0.20),
}
DISCOUNT_THRESHOLD_LOW = 500
DISCOUNT_THRESHOLD_HIGH = 1000

WELCOME_DISCOUNT_RATE = 0.05
SPRING_DISCOUNT_THRESHOLD = 300
SPRING_DISCOUNT_AMOUNT = 50

FREE_DELIVERY_THRESHOLD = 800
NATIONAL_DELIVERY_FEE = 60
INTERNATIONAL_DELIVERY_FEE_LOW = 150
INTERNATIONAL_DELIVERY_FEE_HIGH = 100


def _calculate_delivery_fee(total, region):
    if region == "local":
        return 0
    if region == "national":
        return 0 if total > FREE_DELIVERY_THRESHOLD else NATIONAL_DELIVERY_FEE
    return (
        INTERNATIONAL_DELIVERY_FEE_HIGH
        if total > FREE_DELIVERY_THRESHOLD
        else INTERNATIONAL_DELIVERY_FEE_LOW
    )


def calculate_order_total(items, customer_type, promo_code, region):
    total = 0

    for item in items:
        quantity = item["quantity"]
        price = item["price"]

        if quantity <= 0 or price <= 0:
            continue

        line = price * quantity

        if quantity >= BULK_QUANTITY_THRESHOLD:
            line -= line * BULK_DISCOUNT_RATE

        total += line

    discounts = CUSTOMER_DISCOUNTS.get(customer_type)

    if discounts:
        if total > DISCOUNT_THRESHOLD_HIGH:
            discount_rate = discounts[1]
        elif total > DISCOUNT_THRESHOLD_LOW:
            discount_rate = discounts[0]
        else:
            discount_rate = 0

        total -= total * discount_rate

    if promo_code == "WELCOME":
        total -= total * WELCOME_DISCOUNT_RATE
    elif promo_code == "SPRING" and total > SPRING_DISCOUNT_THRESHOLD:
        total -= SPRING_DISCOUNT_AMOUNT

    delivery = _calculate_delivery_fee(total, region)

    total += delivery

    if total < 0:
        total = 0

    return round(total, 2)
