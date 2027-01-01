def header(page, number, title, subtitle):
    box(page, 0, 0, 595, 113, INK)
    label(page, f"PYTHON LABS  /  WORKBOOK {number}", 23, 10, WHITE, True)
    label(page, title, 42, 27, WHITE, True)
    label(page, subtitle, 82, 11, WHITE)
    label(page, "FIELDNOTES LEARNING SERIES", 811, 9, SLATE, True)
    label(page, f"{number} / 03", 811, 9, SLATE, x=499, width=60)


def new_page(doc, number, title, subtitle):
    page = Page()
    doc.append_page(page)
    header(page, number, title, subtitle)
    return page


workbook = Document()
page = new_page(workbook, "01", "Group expenses with Python", "A practical exercise in dictionaries, loops and reusable functions.")
label(page, "The challenge", 133, 18, TEAL, True)
paragraph(page, "Imagine that your team tracks expenses as a list of purchases. You need one total for each category, not another list of individual purchases. Use a dictionary to keep a running total as you read each row.", 162, 65)

for i, (heading, detail) in enumerate([
    ("01 / INPUT", "category + amount"),
    ("02 / PROCESS", "accumulate totals"),
    ("03 / OUTPUT", "grouped totals"),
]):
    x = 48 + 171 * i
    box(page, x, 232, 155, 57, PAPER)
    label(page, heading, 244, 10, TEAL, True, x+12, 144)
    label(page, detail, 262, 11, INK, False, x+12, 144)
label(page, "Read and run the example", 310, 18, TEAL, True)
code(page, example, 337, 295)
box(page, 48, 621, 499, 76, PAPER)
label(page, "EXPECTED RESULT", 633, 10, TEAL, True, 62, 468)
label(page, str(expected), 654, 13, INK, True, 62, 468)
label(page, "Run:  python expense_lab.py", 678, 10, SLATE, False, 62, 468)
