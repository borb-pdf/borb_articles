# ![borb logo](../logo/borb_square_64_64.png) article 22: Building printable Python workbooks

**Difficulty:** Intermediate  
**Other libraries needed:** `Pygments`  
**Time to complete:** 25–35 minutes  
**What you will learn:** educational documents, syntax highlighting, diagrams, code examples, exercises, answer keys

## What we are going to build

A training team wants a workbook that people can print and use without a browser. Manually copying working code into documents is tedious, and answer keys easily go out of sync.

We will build a three-page lesson about grouping expenses using dictionaries and functions. Python will create the runnable student program, test its output, and use the exact same source code in the printed lesson. We will also add a simple diagram, space to write answers, and a separate solution page.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "Pygments"
```

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Write and test the learning example

Keep the lesson's example in one variable. Save it as a real Python file and run the code to check the answers. Using one source for the code and the workbook prevents small differences between what learners read and what they run. The code passed to exec here is our own fixed example, not untrusted input.

[`snippet_22_01.py`](snippet_22_01.py)

```python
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
```

### Step 2: Define the workbook's visual style

Choose a small palette and useful functions for text, coloured blocks and code. borb's CodeSnippet prints readable, highlighted source code so we don't need to colour each word ourselves.

[`snippet_22_02.py`](snippet_22_02.py)

```python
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
```

### Step 3: Lay out the lesson

Use one reusable header on every page. The first page explains the problem, shows a three-step process diagram, presents the actual Python program and displays the expected result.

[`snippet_22_03.py`](snippet_22_03.py)

```python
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
```

### Step 4: Add exercises and the solutions

Build the second page from three exercise descriptions. Give readers space to write and keep the answers on the third page. Finally, save the completed document.

[`snippet_22_04.py`](snippet_22_04.py)

```python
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
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf` to see the lesson, exercise page, and separate solution page. Run `python expense_lab.py` to see the exact example used in the document. Both files are regenerated whenever you run `main.py`.

## Take it further

Create a collection of lesson definitions, each with a tested sample program, exercises and an answer key. Use the same functions to give your entire course a consistent appearance.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
