def new_layout(document):
    page = Page()
    document.append_page(page)
    return SingleColumnLayout(
        page, margin_left=36, margin_right=36,
        margin_top=36, margin_bottom=36,
    )


def paragraph(value, size=12, color=INK, bold=False, **style):
    return Paragraph(
        str(value), font_size=size, font_color=HexColor(color),
        font="Helvetica-Bold" if bold else "Helvetica", **style,
    )


def page_heading(layout, heading, subtitle):
    # A borderless table keeps the two lines together in a banner.
    header = FixedColumnWidthTable(number_of_rows=2, number_of_columns=1)
    for value, size, color, bold in [
        (heading, 26, WHITE, True),
        (subtitle, 11, "C4DADC", False),
    ]:
        header.append_layout_element(Table.TableCell(
            paragraph(value, size, color, bold),
            background_color=HexColor(NAVY),
            padding_left=16, padding_right=16,
            padding_top=10, padding_bottom=10,
        ))
    layout.append_layout_element(header.no_borders())


for offer in offers:
    quote = Document()
    layout = new_layout(quote)
    page_heading(layout, offer["name"], "Supplier quotation | Fictional sample")
    lines = [
        f"Supplier: {offer['name']}",
        f"Reference: {offer['reference']}",
        "Item: USB-C docking station",
        f"Quantity: {quantity}",
        f"Unit price EUR: {offer['unit']}",
        f"Shipping EUR: {offer['shipping']}",
        f"Lead time days: {offer['lead']}",
        f"Warranty months: {offer['warranty']}",
    ]
    for line in lines:
        layout.append_layout_element(paragraph(line, 14, margin_top=20))
    PDF.write(quote, QUOTE_DIR / f"{offer['reference']}.pdf")
