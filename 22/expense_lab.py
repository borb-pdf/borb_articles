expenses = [
    ("coffee", 4), ("train", 12),
    ("lunch", 18), ("train", 8),
    ("coffee", 5), ("lunch", 14),
]

def totals_by_category(rows):
    totals = {}
    for category, amount in rows:
        totals[category] = totals.get(category, 0) + amount
    return totals

print(totals_by_category(expenses))
