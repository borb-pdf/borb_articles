CENT = Decimal("0.01")

def money(value):
    return f"${value:,.2f}"

lines = []
for item in brief["services"]:
    entry = catalog[item["code"]]
    quantity = int(item["quantity"])
    unit_price = Decimal(entry["price"])
    if quantity <= 0 or unit_price < 0:
        raise ValueError("Invalid quantity or price")
    lines.append((entry["name"], quantity, unit_price, unit_price * quantity))
subtotal = sum((line[3] for line in lines), Decimal("0.00"))
rate = Decimal(brief["discount_percent"]) / 100
assert 0 <= rate <= 1
discount = (subtotal * rate).quantize(CENT, rounding=ROUND_HALF_UP)
total = subtotal - discount
