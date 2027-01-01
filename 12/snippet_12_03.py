blank = Document()
add_application(blank)
PDF.write(what=blank, where_to=OUTPUT / "application.pdf")

for i, response in enumerate(samples, 1):
    answers = {**response, "available": "Yes" if response["available"] else "No"}
    completed = Document()
    add_application(completed, answers)
    PDF.write(what=completed, where_to=RESPONSES / f"response-{i:02}.pdf")
