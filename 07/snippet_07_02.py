NAVY = HexColor("233A54")
GOLD = HexColor("AF8C4B")
CREAM = HexColor("F9F6EE")
MUTED = HexColor("627080")
CENTER = LayoutElement.HorizontalAlignment.MIDDLE
document = Document()


def text(value, size, color=NAVY, font="Helvetica", alignment=CENTER):
    return Chunk(str(value), font=font, font_size=size, font_color=color,
                 horizontal_alignment=alignment)


def centered_row(element, padding=6):
    return Table.TableCell(element, padding_top=padding, padding_bottom=padding,
                           padding_left=12, padding_right=12)


def template():
    # A landscape page with a framed table that holds the complete certificate.
    page = Page(width_in_points=842, height_in_points=595)
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_top=32, margin_bottom=32,
                                margin_left=32, margin_right=32)
    frame = FixedColumnWidthTable(
        number_of_rows=9, number_of_columns=1, background_color=CREAM,
        border_color=GOLD, border_width_top=3, border_width_bottom=3,
        border_width_left=3, border_width_right=3,
        padding_top=42, padding_bottom=42, padding_left=28, padding_right=28,
    )
    frame.append_layout_element(centered_row(text(
        "N O R T H L I N E   /   S T U D I O   A C A D E M Y", 12, NAVY, "Helvetica-Bold")))
    frame.append_layout_element(centered_row(text("Certificate of completion", 35, NAVY, "Times-Roman"), 14))
    return layout, frame
