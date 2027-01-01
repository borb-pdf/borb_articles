monthly = defaultdict(lambda: {"revenue": 0, "orders": 0, "cost": 0})
for row in sales:
    for field in ("revenue", "orders", "cost"):
        monthly[row["month"]][field] += row[field]

revenue = [monthly[month]["revenue"] for month in months]
orders = [monthly[month]["orders"] for month in months]
margin = [100 * (monthly[m]["revenue"] - monthly[m]["cost"]) /
          monthly[m]["revenue"] for m in months]
latest = months[-1]
region_totals = {region: sum(r["revenue"] for r in sales
                             if r["month"] == latest and r["region"] == region)
                 for region in regions}
change = (revenue[-1] / revenue[-2] - 1) * 100
target = 125_000
assert sum(region_totals.values()) == revenue[-1]
