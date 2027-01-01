def endpoint_page(endpoint, number):
    page = Page(width_in_points=W, height_in_points=H)
    manual.append_page(page)
    block(page, 0, 0, W, 9, DARK)
    text(page, f"{spec['name']} API  /  ENDPOINT REFERENCE",
         40, 29, 515, 10, MUTED, True)

    # A navigation entry is added automatically when we render the heading.
    Heading(
        endpoint["title"], outline_level=0, font_size=25,
        font_color=HexColor(DARK),
    ).paint((40, H - 55 - 48, 515, 48), page)

    block(page, 40, 118, 515, 43, PALE)
    text(page, endpoint["method"], 52, 132, 80, 14, TEAL, True)
    text(page, endpoint["path"], 139, 132, 404, 14, DARK,
         font="Courier-Bold")
    text(page, endpoint["description"], 40, 180, 515, 12)

    text(page, "Example request", 40, 245, 515, 16, DARK, True)
    concrete_path = endpoint["path"].replace("{id}", "SH-0081")
    request_example = (
        f'method = "{endpoint["method"]}"\n'
        f'url = "{spec["base_url"]}{concrete_path}"\n'
        'headers = {"Authorization": "Bearer YOUR_TOKEN"}'
    )
    if endpoint["request"]:
        request_example += "\npayload = " + pformat(endpoint["request"], width=55)

    bottom = place(page, CodeSnippet(request_example, font_size=10),
                   40, 275, 515)
    text(page, "Example response", 40, bottom + 23, 515, 16, DARK, True)
    response_example = "response = " + pformat(endpoint["response"], width=52)
    bottom = place(page, CodeSnippet(response_example, font_size=10),
                   40, bottom + 52, 515)
    text(page, "Expected status codes", 40, bottom + 23, 515, 16, DARK, True)
    status_bottom = place(
        page, table(("Code", "Meaning"), endpoint["statuses"], [82, 433]),
        40, bottom + 52, 515,
    )
    assert status_bottom < 775, f"Endpoint page too long: {endpoint['title']}"
    footer(page, number)
