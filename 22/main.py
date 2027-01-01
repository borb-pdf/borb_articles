from pathlib import Path
from textwrap import dedent

from borb.pdf import Chunk, CodeSnippet, Document, HexColor, Page, Paragraph, PDF, Shape

HERE = Path(__file__).resolve().parent
# The code that students will see and run in the workbook.
example = dedent('''
    expenses = [
        ("coffee", 4), ("train", 12),
        ("lunch", 18), ("train", 8),
        ("coffee", 5), ("lunch", 14),
    ]

    def totals_by_category(rows):
        totals = {}
        for category, amount in rows:
            totals[category] = totals.get(category, 0) + amount
        return totals

    print(totals_by_category(expenses))
''').strip()
(HERE / "expense_lab.py").write_text(example + "\n", encoding="utf-8")
namespace = {}
exec(example, namespace)
expected = namespace["totals_by_category"](namespace["expenses"])
assert expected == {"coffee": 9, "train": 20, "lunch": 32}

INK = HexColor("182B3A")
TEAL = HexColor("006F73")
PAPER = HexColor("E8F4F2")
SLATE = HexColor("657580")
WHITE = HexColor("FFFFFF")


def box(page, x, top, width, height, color):
    Shape([(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
          fill_color=color, stroke_color=None).paint((x, 842-top-height, width, height), page)


def label(page, value, top, size=12, color=INK, bold=False, x=48, width=499):
    return Chunk(value, font="Helvetica-Bold" if bold else "Helvetica",
                 font_size=size, font_color=color).paint((x, 842-top-size, width, size), page)


def paragraph(page, value, top, height, x=48, width=499):
    Paragraph(value, font_size=12, font_color=INK).paint((x, 842-top-height, width, height), page)


def code(page, value, top, height):
    CodeSnippet(value, font_size=13, padding_left=12, padding_right=12,
                padding_top=10, padding_bottom=10).paint((48, 842-top-height, 499, height), page)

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

page = new_page(workbook, "02", "Try it yourself", "Three challenges. Write your own code before reading the solutions.")
exercises = [
    ("1. Add a new expense", "The team buys another train ticket costing 7. Add the row to expenses. What is the new train total?"),
    ("2. Filter the rows", "Create a list containing only expenses with an amount greater than 10. Run totals_by_category on that list and check the new totals."),
    ("3. Find the biggest category", "Use the dictionary returned by totals_by_category to find the category with the largest total. Return the name and the amount."),
]
for i, (title, problem) in enumerate(exercises):
    top = 136 + i * 207
    label(page, title, top, 18, TEAL, True)
    paragraph(page, problem, top + 32, 52)
    for line in range(4):
        box(page, 48, top + 94 + line * 20, 499, 1, HexColor("D6E0E2"))

page = new_page(workbook, "03", "Check your answers", "Compare the result and the approach, not the exact wording.")
label(page, "1. Adding a row", 135, 18, TEAL, True)
code(page, 'expenses.append(("train", 7))\nprint(totals_by_category(expenses)["train"])', 165, 79)
paragraph(page, "The result is 27. The loop adds the new ticket to the train total, which was 20.", 249, 35)
label(page, "2. Filtering purchases", 295, 18, TEAL, True)
code(page, 'large = [row for row in expenses if row[1] > 10]\nprint(totals_by_category(large))', 325, 79)
paragraph(page, "The result is {'train': 12, 'lunch': 32}. Only the two lunches and the first train ticket cost more than 10.", 410, 45)
label(page, "3. The biggest category", 474, 18, TEAL, True)
code(page, 'totals = totals_by_category(expenses)\ncategory = max(totals, key=totals.get)\nprint(category, totals[category])', 504, 100)
paragraph(page, "The result is lunch 32. Pass totals.get to max so Python compares each category's amount rather than its name.", 610, 60)
PDF.write(what=workbook, where_to=HERE / "output.pdf")
