from pathlib import Path

from borb.pdf import (
    ChunkWithURL, Document, FixedColumnWidthTable, HexColor, Image,
    LayoutElement, Page, Paragraph, PDF, SingleColumnLayout, Table,
)

HERE = Path(__file__).resolve().parent
listings = [
    {
        "reference": "HL-021",
        "name": "The Linden House",
        "area": "Westwood Gardens",
        "price": 385000,
        "size": 142,
        "beds": 3,
        "baths": 2,
        "description": (
            "A compact contemporary home with an open-plan kitchen and living "
            "room, a separate study and a sheltered rear terrace. Large "
            "windows overlook the garden."
        ),
        "features": ["Open-plan living", "Dedicated study", "Private garden"],
        "nearby": [("Rail station", "0.8 km"), ("Local shops", "0.4 km"),
                   ("Park entrance", "0.3 km")],
        "photo": "linden.jpg",
        "photographer": "Bohdan Stocek",
        "url": "https://example.org/properties/HL-021",
    },
    {
        "reference": "HL-022",
        "name": "Alder Court",
        "area": "Riverside Quarter",
        "price": 420000,
        "size": 158,
        "beds": 4,
        "baths": 2,
        "description": (
            "A two-storey family home with a generous living area, a utility "
            "room and a quiet upstairs workspace. A covered entrance opens "
            "onto a planted courtyard."
        ),
        "features": ["Four bedrooms", "Upstairs workspace", "Covered entrance"],
        "nearby": [("Rail station", "1.1 km"), ("Local shops", "0.2 km"),
                   ("Park entrance", "0.6 km")],
        "photo": "alder.jpg",
        "photographer": "Roger Starnes Sr",
        "url": "https://example.org/properties/HL-022",
    },
]
CREAM = "F8F5EC"
FOREST = "24413C"
INK = "2E403D"
MUTED = "62736B"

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

def property_page(document, listing):
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(
        page, margin_left=36, margin_right=36,
        margin_top=30, margin_bottom=30,
    )
    layout.append_layout_element(paragraph(
        "H A R B O R   &   L I N D E N  /  FICTIONAL LISTING", 10, FOREST, True,
        border_color=HexColor(FOREST), border_width_top=3, padding_top=10,
        margin_bottom=8,
    ))
    layout.append_layout_element(Paragraph(
        listing["name"], font="Times-Roman", font_size=34,
        font_color=HexColor(FOREST), margin_top=8, margin_bottom=4,
    ))
    location_and_price = FixedColumnWidthTable(
        number_of_rows=1, number_of_columns=2, column_widths=[3, 2],
        margin_top=4, margin_bottom=10,
    )
    location_and_price.append_layout_element(paragraph(listing["area"], 13, MUTED))
    location_and_price.append_layout_element(paragraph(
        f"EUR {listing['price']:,}", 20, FOREST, True,
        horizontal_alignment=LayoutElement.HorizontalAlignment.RIGHT,
        text_alignment=LayoutElement.TextAlignment.RIGHT,
    ))
    layout.append_layout_element(location_and_price.no_borders())
    layout.append_layout_element(property_photo(listing))
    layout.append_layout_element(paragraph(
        f"Illustrative stock photo by {listing['photographer']} on Unsplash; not this listing.",
        8, MUTED, margin_top=4, margin_bottom=8,
    ))

    # Each fact has a label above its value.
    facts = FixedColumnWidthTable(
        number_of_rows=2, number_of_columns=3, margin_top=8, margin_bottom=14,
    )
    for values, size, color in [
        (("FLOOR AREA", "BEDROOMS", "BATHROOMS"), 9, MUTED),
        ((f"{listing['size']} m2", listing["beds"], listing["baths"]), 19, FOREST),
    ]:
        for value in values:
            facts.append_layout_element(Table.TableCell(
                paragraph(value, size, color, True),
                background_color=HexColor("E8E9DB"),
                border_color=HexColor("FFFFFF"),
                padding_left=10, padding_right=10,
                padding_top=5, padding_bottom=5,
            ))
    layout.append_layout_element(facts)
    return layout

def add_details(layout, listing):
    # The description and nearby facilities sit in two columns.
    description = FixedColumnWidthTable(
        number_of_rows=2 + len(listing["features"]), number_of_columns=1,
    )
    description.append_layout_element(Table.TableCell(
        paragraph("Inside the home", 17, FOREST, True), padding_top=4, padding_bottom=4,
    ))
    description.append_layout_element(Table.TableCell(
        paragraph(listing["description"], 11), padding_bottom=4, padding_top=4,
    ))
    for feature in listing["features"]:
        description.append_layout_element(Table.TableCell(
            paragraph(f"- {feature}", 11), padding_top=3, padding_bottom=3,
        ))

    nearby = FixedColumnWidthTable(
        number_of_rows=len(listing["nearby"]) + 2,
        number_of_columns=2, column_widths=[3, 1],
    )
    nearby.append_layout_element(Table.TableCell(
        paragraph("Around the corner", 17, FOREST, True),
        column_span=2, padding_top=4, padding_bottom=4,
    ))
    nearby.append_layout_element(Table.TableCell(
        paragraph("Example walking distances", 9, MUTED), column_span=2,
        padding_top=6, padding_bottom=6,
    ))
    for place, distance in listing["nearby"]:
        for value in (place, distance):
            nearby.append_layout_element(Table.TableCell(
                paragraph(value, 10),
                background_color=HexColor(CREAM),
                padding_left=5, padding_right=5, padding_top=7, padding_bottom=7,
            ))

    details = FixedColumnWidthTable(
        number_of_rows=1, number_of_columns=2, column_widths=[3, 2],
        margin_bottom=14,
    )
    details.append_layout_element(Table.TableCell(
        description.no_borders(), padding_right=12,
    ))
    details.append_layout_element(Table.TableCell(nearby.no_borders()))
    layout.append_layout_element(details.no_borders())

    viewing = FixedColumnWidthTable(
        number_of_rows=2, number_of_columns=2, column_widths=[3, 2],
    )
    for value, size, bold in [
        ("Arrange a viewing", 17, True),
        (f"Listing reference: {listing['reference']}", 10, False),
    ]:
        text = Table.TableCell(
            paragraph(value, size, "FFFFFF", bold),
            background_color=HexColor(FOREST), padding_left=12, padding_right=12,
            padding_top=7, padding_bottom=7,
        )
        viewing.append_layout_element(text)
        if bold:
            viewing.append_layout_element(Table.TableCell(
                ChunkWithURL(
                    "VIEW SAMPLE LISTING", listing["url"],
                    font="Helvetica-Bold", font_size=11,
                    font_color=HexColor("F1D9B3"),
                    vertical_alignment=LayoutElement.VerticalAlignment.MIDDLE,
                ),
                row_span=2, background_color=HexColor(FOREST),
                padding_top=10, padding_bottom=10,
                padding_left=12, padding_right=12,
            ))
    layout.append_layout_element(viewing.no_borders())
    layout.append_layout_element(paragraph(
        "Illustrative data only. The link is a demo address.", 9, MUTED,
    ))

brochure = Document()
for listing in listings:
    layout = property_page(brochure, listing)
    add_details(layout, listing)

PDF.write(brochure, HERE / "output.pdf")
assert brochure.get_number_of_pages() == len(listings)
