layout.append_layout_element(Paragraph(
    "To update this directory, edit contacts.csv and run the program again.",
    font_size=10, font_color=teal, margin_top=15,
))
PDF.write(what=document, where_to=folder / "output.pdf")
