blank = Document()
add_application(blank, {})
PDF.write(what=blank, where_to=OUTPUT / "application.pdf")

for i, response in enumerate(samples, 1):
    writer = PdfWriter(clone_from=OUTPUT / "application.pdf")
    answers = {**response, "available": "Yes" if response["available"] else "No"}
    writer.update_page_form_field_values(writer.pages[0], answers, auto_regenerate=False)
    with (RESPONSES / f"response-{i:02}.pdf").open("wb") as file:
        writer.write(file)
