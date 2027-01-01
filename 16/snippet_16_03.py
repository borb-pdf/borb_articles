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
