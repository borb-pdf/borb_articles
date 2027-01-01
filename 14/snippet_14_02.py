# The included Unsplash photographs have matching proportions, so they can
# share the same image size without stretching or drawing new artwork.
def property_photo(listing):
    return Image(HERE / "photos" / listing["photo"], size=(523, 270),
                 margin_top=10, margin_bottom=4)


def paragraph(value, size=12, color=INK, bold=False, **style):
    return Paragraph(
        str(value), font_size=size, font_color=HexColor(color),
        font="Helvetica-Bold" if bold else "Helvetica", **style,
    )
