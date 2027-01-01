# Create a supporting paper as a separate document, as an operations team might.
appendix = Document()
# Reserve a generous top margin for the board pack's appendix heading.
layout = new_layout(appendix, margin_top=150)
layout.append_layout_element(paragraph(
    "OPERATIONS ESTIMATE / SUPPLIER BREAKDOWN", 11, MUTED, True,
))
layout.append_layout_element(paragraph(
    "Indicative estimate for the proposed packing station.", 13,
))
layout.append_layout_element(table(
    ("Cost item", "Amount (EUR)"),
    [(item, f"{value:,}") for item, value in costs], [3, 1],
))
layout.append_layout_element(panel([
    paragraph("Total requested", 12, ACCENT, True),
    paragraph(f"EUR {requested_budget:,}", 25, INK, True),
]))
footer(layout, "A1")
estimate_file = HERE / "capacity_estimate.pdf"
PDF.write(appendix, estimate_file)

csv_file = HERE / "performance.csv"
with csv_file.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["measure", "actual", "target", "unit"])
    writer.writerows(measures)
