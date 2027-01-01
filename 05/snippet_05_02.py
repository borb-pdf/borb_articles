INK = HexColor("18313B")
TEAL = HexColor("007C78")
PALE = HexColor("E7F5F1")
LIGHT = HexColor("F3F6F7")
AMBER = HexColor("AA4E16")
WHITE = HexColor("FFFFFF")
CENTER = LayoutElement.HorizontalAlignment.MIDDLE
document = Document()


def text(value, size=11, color=INK, bold=False, **style):
    return Paragraph(str(value), font_size=size, font_color=color,
                     font="Helvetica-Bold" if bold else "Helvetica", **style)


def cell(element, shade=None, padding=8):
    return Table.TableCell(
        element, background_color=shade, padding_left=padding,
        padding_right=padding, padding_top=padding, padding_bottom=padding,
    )


def new_page(title, subtitle):
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_left=40, margin_right=40,
                                margin_top=40, margin_bottom=40)
    header = FixedColumnWidthTable(number_of_rows=3, number_of_columns=1,
                                   background_color=INK)
    header.append_layout_element(cell(text("NORTHLINE / FULFILMENT", 10, HexColor("A5DCD4"), True), padding=12))
    header.append_layout_element(cell(text(title, 28, WHITE, True), padding=12))
    header.append_layout_element(cell(text(subtitle, 11, WHITE), padding=12))
    layout.append_layout_element(header.no_borders())
    return layout


def footer(layout, number):
    layout.append_layout_element(text(f"DEMO DATA / BATCH NL-2401 / PAGE {number} OF 3", 9, TEAL))
