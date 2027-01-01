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

`dedent` removes the shared leading indentation from the multiline string, which contains a small runnable Python script. Saving that string gives the learner an actual file to run. The empty `namespace` dictionary is where the example's variables and functions are stored after `exec` runs our fixed code. Calling the function through that dictionary checks its results against the expected expense totals, before creating any lesson pages. Never pass user-supplied code to `exec`.

[`snippet_22_01.py`](snippet_22_01.py)

```python
from pathlib import Path
from textwrap import dedent

from borb.pdf import (CodeSnippet, Document, FixedColumnWidthTable, HexColor,
    Page, Paragraph, PDF, SingleColumnLayout, Space, Table)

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

Choose a small palette and reuse the heading and code styles on every page. SingleColumnLayout places content in order, and borb's CodeSnippet prints readable, highlighted source code so we don't need to colour each word or position it ourselves.

The heading and code helpers return different kinds of borb elements: a Paragraph with a shared style and a CodeSnippet that formats Python source using its syntax. The `rule` helper uses a tiny Space inside a colored one-cell table for a separator or writing line. The page helper creates a fresh Page, applies margins, and adds a consistent worksheet title and separator. These helpers return elements or a layout, not rendered page coordinates.

[`snippet_22_02.py`](snippet_22_02.py)

```python
INK = HexColor("182B3A")
TEAL = HexColor("006F73")
PAPER = HexColor("E8F4F2")
SLATE = HexColor("657580")
WHITE = HexColor("FFFFFF")


def heading(value):
    return Paragraph(value, font="Helvetica-Bold", font_size=18,
                     font_color=TEAL, margin_top=16, margin_bottom=8)


def code(value):
    return CodeSnippet(value, font_size=12, padding_left=12, padding_right=12,
                       padding_top=10, padding_bottom=10, margin_bottom=10)


def rule(color, margin_top=0):
    line = FixedColumnWidthTable(1, 1, background_color=color, margin_top=margin_top)
    return line.append_layout_element(Space((1, 1))).no_borders()


def lesson_page(doc, number, title, subtitle):
    page = Page()
    doc.append_page(page)
    layout = SingleColumnLayout(page, margin_top=40, margin_bottom=40,
                                margin_left=48, margin_right=48)
    layout.append_layout_element(Paragraph(f"PYTHON LABS  /  WORKBOOK {number} / 03",
        font_size=10, font="Helvetica-Bold", font_color=TEAL, margin_bottom=6))
    layout.append_layout_element(Paragraph(title, font_size=27, font_color=INK,
        font="Helvetica-Bold", margin_top=6, margin_bottom=8))
    layout.append_layout_element(Paragraph(subtitle, font_size=11,
        font_color=SLATE, margin_bottom=14))
    layout.append_layout_element(rule(TEAL))
    return layout
```

### Step 3: Lay out the lesson

Use one reusable header on every page. The first page explains the problem, uses a table for the three-step process, presents the actual Python program and displays the expected result in a shaded table.

The process diagram is just a two-row, three-column table: first the input/process/output labels, then their descriptions in the corresponding cells. The `code(example)` call displays exactly the same string that we saved and checked in step 1. Its padded area separates it from the surrounding explanations. The expected-result panel is a one-column table with a headline and the answers taken from our earlier calculation.

[`snippet_22_03.py`](snippet_22_03.py)

```python
workbook = Document()
layout = lesson_page(workbook, "01", "Group expenses with Python",
                     "A practical exercise in dictionaries, loops and reusable functions.")
layout.append_layout_element(heading("The challenge"))
layout.append_layout_element(Paragraph(
    "Imagine that your team tracks expenses as a list of purchases. "
    "You need one total for each category, not another list of individual purchases. "
    "Use a dictionary to keep a running total as you read each row.",
    font_color=INK, font_size=12, margin_bottom=12))

process = FixedColumnWidthTable(number_of_rows=2, number_of_columns=3,
                                margin_bottom=8)
for title in ("01 / INPUT", "02 / PROCESS", "03 / OUTPUT"):
    process.append_layout_element(Table.TableCell(
        Paragraph(title, font_size=10, font="Helvetica-Bold", font_color=TEAL),
        background_color=PAPER, padding_left=10, padding_top=5, padding_bottom=5, border_color=WHITE))
for detail in ("category + amount", "accumulate totals", "grouped totals"):
    process.append_layout_element(Table.TableCell(
        Paragraph(detail, font_size=11, font_color=INK),
        background_color=PAPER, padding_left=10, padding_top=5, padding_bottom=5, border_color=WHITE))
layout.append_layout_element(process)
layout.append_layout_element(heading("Read and run the example"))
layout.append_layout_element(code(example))

result = FixedColumnWidthTable(number_of_rows=3, number_of_columns=1,
                               background_color=PAPER)
for value, size, color, font in [
    ("EXPECTED RESULT", 10, TEAL, "Helvetica-Bold"),
    (str(expected), 13, INK, "Helvetica-Bold"),
    ("Run: python expense_lab.py", 10, SLATE, "Helvetica"),
]:
    result.append_layout_element(Paragraph(value, font_size=size, font_color=color,
                                           font=font))
layout.append_layout_element(result.no_borders().set_padding_on_all_cells(6, 12, 12, 6))
```

### Step 4: Add exercises and the solutions

Build the second page from three exercise descriptions. A tiny one-cell table with a background colour serves as a writing line, without drawing anything by hand. Keep the answers on the third page. Finally, save the completed document.

For each exercise, append its title and instructions, then use a loop to add four empty writing lines. Each rule is laid out under the previous one with a top margin leaving room for handwriting. A separate page keeps the answer key away from the student's exercises; its tuples contain the exercise name, code solution and explanatory wording. The final check confirms that the lesson, exercises and answer key form three distinct pages.

[`snippet_22_04.py`](snippet_22_04.py)

```python
layout = lesson_page(workbook, "02", "Try it yourself",
                     "Three challenges. Write your own code before reading the solutions.")
exercises = [
    ("1. Add a new expense", "The team buys another train ticket costing 7. Add the row to expenses. What is the new train total?"),
    ("2. Filter the rows", "Create a list containing only expenses with an amount greater than 10. Run totals_by_category on that list and check the new totals."),
    ("3. Find the biggest category", "Use the dictionary returned by totals_by_category to find the category with the largest total. Return the name and the amount."),
]
for title, problem in exercises:
    layout.append_layout_element(heading(title))
    layout.append_layout_element(Paragraph(problem, font_size=12, font_color=INK,
                                           margin_bottom=12))
    for _ in range(4):
        layout.append_layout_element(rule(HexColor("D6E0E2"), margin_top=18))

layout = lesson_page(workbook, "03", "Check your answers",
                     "Compare the result and the approach, not the exact wording.")
for title, solution, explanation in [
    ("1. Adding a row",
     'expenses.append(("train", 7))\nprint(totals_by_category(expenses)["train"])',
     "The result is 27. The loop adds the new ticket to the train total, which was 20."),
    ("2. Filtering purchases",
     'large = [row for row in expenses if row[1] > 10]\nprint(totals_by_category(large))',
     "The result is {'train': 12, 'lunch': 32}. Only the two lunches and the first train ticket cost more than 10."),
    ("3. The biggest category",
     'totals = totals_by_category(expenses)\ncategory = max(totals, key=totals.get)\nprint(category, totals[category])',
     "The result is lunch 32. Pass totals.get to max so Python compares each category's amount rather than its name."),
]:
    layout.append_layout_element(heading(title))
    layout.append_layout_element(code(solution))
    layout.append_layout_element(Paragraph(explanation, font_size=12, font_color=INK,
                                          margin_bottom=8))
PDF.write(what=workbook, where_to=HERE / "output.pdf")
assert workbook.get_number_of_pages() == 3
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
