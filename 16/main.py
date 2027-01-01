from pathlib import Path
import json
from pprint import pformat

from borb.pdf import (
    CodeSnippet, Document, FixedColumnWidthTable, Heading, HexColor,
    Mermaid, Page, Paragraph, PDF, SingleColumnLayout, Table,
)

HERE = Path(__file__).resolve().parent
specification_file = HERE / "api_spec.json"
spec = json.loads(specification_file.read_text(encoding="utf-8"))
endpoints = spec["endpoints"]

DARK = "16283A"
INK = "263848"
MUTED = "627485"
TEAL = "14877C"
PALE = "E7F4F0"
WHITE = "FFFFFF"

def paragraph(value, size=12, color=INK, bold=False, **style):
    return Paragraph(
        str(value), font_size=size, font_color=HexColor(color),
        font="Helvetica-Bold" if bold else "Helvetica", **style,
    )


def new_layout(document):
    page = Page()
    document.append_page(page)
    return SingleColumnLayout(
        page, margin_left=40, margin_right=40, margin_top=36, margin_bottom=36,
    )


def table(headers, rows, widths):
    result = FixedColumnWidthTable(
        number_of_rows=len(rows) + 1,
        number_of_columns=len(headers),
        column_widths=widths,
    )
    for index, row in enumerate([headers] + rows):
        for value in row:
            result.append_layout_element(Table.TableCell(
                paragraph(value, 11, WHITE if index == 0 else INK, index == 0),
                background_color=HexColor(
                    DARK if index == 0 else "EDF3F4" if index % 2 else WHITE
                ),
                padding_top=7, padding_bottom=7,
                padding_left=7, padding_right=7,
            ))
    return result.no_borders()


def footer(layout, number):
    layout.append_layout_element(paragraph(
        f"{spec['name'].upper()}  /  v{spec['version']}  /  DEMO ONLY  /  {number:02}",
        9, MUTED, margin_top=22, padding_top=8,
        border_color=HexColor(TEAL), border_width_top=1,
    ))

manual = Document()
layout = new_layout(manual)
header = FixedColumnWidthTable(number_of_rows=3, number_of_columns=1)
for value, size, color, bold in [
    ("DEVELOPER HANDBOOK", 11, "86D0C2", True),
    (f"{spec['name']} API", 32, WHITE, True),
    (f"Version {spec['version']}  |  Fictional API specification", 11, "BCD5D5", False),
]:
    header.append_layout_element(Table.TableCell(
        paragraph(value, size, color, bold),
        background_color=HexColor(DARK),
        padding_left=16, padding_right=16, padding_top=7, padding_bottom=7,
    ))
layout.append_layout_element(header.no_borders())

layout.append_layout_element(paragraph("Get started", 18, DARK, True))
layout.append_layout_element(paragraph(spec["description"]))
layout.append_layout_element(paragraph(
    f"Demo base address: {spec['base_url']}", 11, TEAL, True,
))
layout.append_layout_element(paragraph("The shipment workflow", 17, DARK, True))
layout.append_layout_element(Mermaid(spec["workflow"], size=(500, 60)))
layout.append_layout_element(paragraph(
    "Register a shipment, save its ID, then check its progress.", 11, MUTED,
))

layout.append_layout_element(paragraph("Endpoints at a glance", 17, DARK, True))
endpoint_rows = [(e["method"], e["path"], e["title"]) for e in endpoints]
layout.append_layout_element(table(
    ("Method", "Path", "Purpose"), endpoint_rows, [1, 3, 3],
))

layout.append_layout_element(paragraph("Authentication", 17, DARK, True))
layout.append_layout_element(paragraph(spec["authentication"]))
layout.append_layout_element(paragraph(
    "This is a documentation example, not a live service. "
    "The next pages show each endpoint with its request, response and status codes.",
    11, TEAL, True, background_color=HexColor(PALE),
    padding_top=10, padding_bottom=10, padding_left=12, padding_right=12,
))
footer(layout, 1)

def endpoint_page(endpoint, number):
    layout = new_layout(manual)
    layout.append_layout_element(paragraph(
        f"{spec['name']} API  /  ENDPOINT REFERENCE", 10, MUTED, True,
        border_color=HexColor(DARK), border_width_top=3, padding_top=10,
    ))
    # A navigation entry is added automatically when we add the heading.
    layout.append_layout_element(Heading(
        endpoint["title"], outline_level=0, font_size=25,
        font_color=HexColor(DARK), margin_bottom=12,
    ))
    route = FixedColumnWidthTable(number_of_rows=1, number_of_columns=2,
                                  column_widths=[1, 5])
    for element in [
        paragraph(endpoint["method"], 14, TEAL, True),
        Paragraph(endpoint["path"], font_size=14, font="Courier-Bold",
                  font_color=HexColor(DARK)),
    ]:
        route.append_layout_element(Table.TableCell(
            element, background_color=HexColor(PALE),
            padding_left=12, padding_right=12, padding_top=10, padding_bottom=10,
        ))
    layout.append_layout_element(route.no_borders())
    layout.append_layout_element(paragraph(endpoint["description"]))

    layout.append_layout_element(paragraph("Example request", 16, DARK, True))
    concrete_path = endpoint["path"].replace("{id}", "SH-0081")
    request_example = (
        f'method = "{endpoint["method"]}"\n'
        f'url = "{spec["base_url"]}{concrete_path}"\n'
        'headers = {"Authorization": "Bearer YOUR_TOKEN"}'
    )
    if endpoint["request"]:
        request_example += "\npayload = " + pformat(endpoint["request"], width=55)
    layout.append_layout_element(CodeSnippet(request_example, font_size=12))

    layout.append_layout_element(paragraph("Example response", 16, DARK, True))
    response_example = "response = " + pformat(endpoint["response"], width=52)
    layout.append_layout_element(CodeSnippet(response_example, font_size=12))

    layout.append_layout_element(paragraph("Expected status codes", 16, DARK, True))
    layout.append_layout_element(table(("Code", "Meaning"), endpoint["statuses"], [1, 5]))
    footer(layout, number)

# The same loop creates a reference page for every endpoint in the specification.
for number, endpoint in enumerate(endpoints, start=2):
    endpoint_page(endpoint, number)

manual.append_file(specification_file.name, specification_file.read_bytes())
PDF.write(manual, HERE / "output.pdf")
assert manual.get_number_of_pages() == 1 + len(endpoints)
