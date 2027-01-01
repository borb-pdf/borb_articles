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
