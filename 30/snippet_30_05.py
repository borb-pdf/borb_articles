layout.append_layout_element(Paragraph(
    "Open a matching document at the listed page numbers. "
    "This search covers readable text only, not text in scanned images.",
    font_size=11, font_color=ink, margin_top=14))
PDF.write(what=report, where_to=folder / "output.pdf")
print("Saved output.pdf")
