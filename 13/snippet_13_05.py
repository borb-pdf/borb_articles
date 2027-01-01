layout.append_layout_element(paragraph("Why this supplier?", 17, NAVY, True))
cheapest = quotes[0]
explanation = (
    f"{cheapest['name']} is {money(winner['total'] - cheapest['total'])} cheaper, "
    f"but its {cheapest['lead']}-day lead time misses the deadline. "
    f"{winner['name']} meets every requirement and has the lowest cost among "
    "qualifying quotations."
)
layout.append_layout_element(paragraph(explanation, 12))
layout.append_layout_element(paragraph(
    "Source files: original quotations and comparison.csv are attached.", 10, GRAY,
))
layout.append_layout_element(paragraph(
    "FICTIONAL DEMONSTRATION  /  Costs before tax",
    9, GRAY, border_color=HexColor(TEAL), border_width_top=1, padding_top=8,
))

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
assert report.get_number_of_pages() == 1
