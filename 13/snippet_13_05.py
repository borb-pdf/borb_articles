text(page, "Why this supplier?", 36, 648, 523, 17, NAVY, True)
cheapest = quotes[0]
explanation = (
    f"{cheapest['name']} is {money(winner['total'] - cheapest['total'])} cheaper, "
    f"but its {cheapest['lead']}-day lead time misses the deadline. "
    f"{winner['name']} meets every requirement and has the lowest cost among "
    "qualifying quotations."
)
text(page, explanation, 36, 675, 523, 12)
text(page, "Source files: original quotations and comparison.csv are attached.",
     36, 742, 523, 10, GRAY)
block(page, 36, 777, 523, 2, TEAL)
text(page, "FICTIONAL DEMONSTRATION  /  Costs before tax  /  01",
     36, 788, 523, 9, GRAY)

columns = ["name", "reference", "quantity", "unit", "shipping",
           "total", "lead", "warranty", "status", "filename"]
with (HERE / "comparison.csv").open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(quotes)

for quote in quotes:
    path = QUOTE_DIR / quote["filename"]
    report.append_file(path.name, path.read_bytes())
report.append_file("comparison.csv", (HERE / "comparison.csv").read_bytes())
PDF.write(report, HERE / "output.pdf")
