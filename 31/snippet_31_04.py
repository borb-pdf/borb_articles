fields = ["file", "page", "source_row", "item", "quantity", "unit_eur", "printed_eur",
          "calculated_eur", "difference_eur"]
with (folder / "line_items.csv").open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(line_items)

with (folder / "review_queue.csv").open("w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["file", "reason"])
    writer.writerows(reviews)

printed_total = sum((line["printed_eur"] for line in line_items), Decimal("0"))
calculated_total = sum((line["calculated_eur"] for line in line_items), Decimal("0"))
difference_total = printed_total - calculated_total
review_files = {filename for filename, _ in reviews}
