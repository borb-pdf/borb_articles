# Create a supporting paper as a separate document, as an operations team might.
appendix = Document()
appendix_page = new_page(appendix)
branded_header(appendix_page, "OPERATIONS ESTIMATE / SUPPLIER BREAKDOWN", "A1")
# Leave a space above the table for the final board pack heading.
text(appendix_page, "Indicative estimate for the proposed packing station.",
     40, 150, 515, 12, MUTED)
show_rows(
    appendix_page, ("Cost item", "Amount (EUR)"),
    [(item, f"{value:,}") for item, value in costs],
    (52, 420), (340, 120), 192,
)
block(appendix_page, 40, 378, 515, 45, PALE)
text(appendix_page, "Total requested", 52, 391, 300, 14, INK, True)
text(appendix_page, f"EUR {requested_budget:,}", 420, 391, 120, 14,
     INK, True)
estimate_file = HERE / "capacity_estimate.pdf"
PDF.write(appendix, estimate_file)

csv_file = HERE / "performance.csv"
with csv_file.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["measure", "actual", "target", "unit"])
    writer.writerows(measures)
