layout.append_layout_element(Paragraph(
    "Source data: sales.csv is included as a file attachment.",
    font_size=10, font_color=MUTED, border_color=ACCENT,
    border_width_top=1, padding_top=8,
))
document.append_file(sales_file.name, sales_file.read_bytes())
output = HERE / "output.pdf"
PDF.write(what=document, where_to=output)
reopened = PDF.read(output)
assert reopened is not None
assert reopened.get_number_of_pages() == 1
assert reopened.get_files()[sales_file.name] == sales_file.read_bytes()
print(f"Wrote {output.name}; verified attached source data.")
