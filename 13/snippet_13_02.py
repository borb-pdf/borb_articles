def block(page, x, top, width, height, color):
    Shape(
        coordinates=[(0, 0), (width, 0), (width, height),
                     (0, height), (0, 0)],
        fill_color=HexColor(color),
        stroke_color=None,
    ).paint((x, H - top - height, width, height), page)


def text(page, value, x, top, width, size=12, color=INK, bold=False):
    paragraph = Paragraph(
        value, font_size=size, font_color=HexColor(color),
        font="Helvetica-Bold" if bold else "Helvetica", multiplied_leading=1.3,
    )
    _, height = paragraph.get_size((width, 500))
    paragraph.paint((x, H - top - height, width, height), page)


def page_heading(page, heading, subtitle):
    block(page, 0, 0, W, 120, NAVY)
    text(page, heading, 36, 36, 523, 26, WHITE, True)
    text(page, subtitle, 36, 81, 523, 11, "C4DADC")


for offer in offers:
    quote = Document()
    page = Page(width_in_points=W, height_in_points=H)
    quote.append_page(page)
    page_heading(page, offer["name"], "Supplier quotation | Fictional sample")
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
    for index, line in enumerate(lines):
        text(page, line, 36, 160 + 32 * index, 520, 14)
    PDF.write(quote, QUOTE_DIR / f"{offer['reference']}.pdf")
