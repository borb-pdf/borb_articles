# ![borb logo](../logo/borb_square_64_64.png) article 13: Choose the best supplier from incoming quotations

**Difficulty:** Intermediate  
**Other libraries needed:** None (Python standard library only)  
**Time to complete:** 25–35 minutes  
**What you will learn:** text extraction, regular expressions, decision rules, comparison reports, CSV, file attachments

## What we are going to build

A purchasing team has received three offers for 24 docking stations. The price is not the only consideration: the order must arrive on time and meet a minimum warranty requirement. Comparing the files manually makes it easy to miss shipping fees or delivery conditions. This example creates three fictional supplier quotations, reads the actual PDF files and extracts the figures, then produces a compact, decision-ready purchasing report with the supporting documents attached. The costs exclude tax and are purely illustrative.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

The example creates its own quotations, so no external documents are required. The quotations use consistent field labels. Real supplier documents often differ in layout, and scanned documents require additional text recognition, which this example does not attempt.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Set the buying requirements

Start with the exact criteria that every offer must meet. We also create three sample offers so everyone can run the example without private company data.

[`snippet_13_01.py`](snippet_13_01.py)

```python
from pathlib import Path
import csv
import re

from borb.pdf import Chunk, Document, HexColor, Paragraph, Page, PDF, Shape
from borb.pdf.toolkit.pipeline import Pipeline
from borb.pdf.toolkit.source.operator.source import Source
from borb.pdf.toolkit.sink.get_text import GetText

HERE = Path(__file__).resolve().parent
QUOTE_DIR = HERE / "quotes"
QUOTE_DIR.mkdir(exist_ok=True)

# The buyer needs 24 docking stations within 10 working days.
quantity = 24
budget = 3600
deadline = 10
minimum_warranty = 24
offers = [
    dict(name="Northstar Supply", reference="NS-1042", unit=129,
         shipping=45, lead=7, warranty=36),
    dict(name="Beacon Office", reference="BO-3081", unit=118,
         shipping=20, lead=14, warranty=24),
    dict(name="Harbor Systems", reference="HS-5520", unit=136,
         shipping=0, lead=5, warranty=36),
]

NAVY = "162B40"
TEAL = "007F80"
GRAY = "64788A"
PALE = "EAF4F3"
WHITE = "FFFFFF"
INK = "263847"
W, H = 595, 842
```

### Step 2: Produce sample supplier documents

A supplier normally provides a separate file. To recreate that situation, build three simple quotations and save each one. The small drawing and text functions give the files a consistent professional look. They place content using distances from the left and top of the page.

[`snippet_13_02.py`](snippet_13_02.py)

```python
def block(page, x, top, width, height, color):
    Shape(
        coordinates=[(0, 0), (width, 0), (width, height),
                     (0, height), (0, 0)],
        fill_color=HexColor(color),
        stroke_color=None,
    ).paint((x, H - top - height, width, height), page)


def text(page, value, x, top, width, size=12, color=INK, bold=False):
    paragraph = Paragraph(
        value, font_size=size, font_color=HexColor(color),
        font="Helvetica-Bold" if bold else "Helvetica", multiplied_leading=1.3,
    )
    _, height = paragraph.get_size((width, 500))
    paragraph.paint((x, H - top - height, width, height), page)


def page_heading(page, heading, subtitle):
    block(page, 0, 0, W, 120, NAVY)
    text(page, heading, 36, 36, 523, 26, WHITE, True)
    text(page, subtitle, 36, 81, 523, 11, "C4DADC")


for offer in offers:
    quote = Document()
    page = Page(width_in_points=W, height_in_points=H)
    quote.append_page(page)
    page_heading(page, offer["name"], "Supplier quotation | Fictional sample")
    lines = [
        f"Supplier: {offer['name']}",
        f"Reference: {offer['reference']}",
        "Item: USB-C docking station",
        f"Quantity: {quantity}",
        f"Unit price EUR: {offer['unit']}",
        f"Shipping EUR: {offer['shipping']}",
        f"Lead time days: {offer['lead']}",
        f"Warranty months: {offer['warranty']}",
    ]
    for index, line in enumerate(lines):
        text(page, line, 36, 160 + 32 * index, 520, 14)
    PDF.write(quote, QUOTE_DIR / f"{offer['reference']}.pdf")
```

### Step 3: Extract and compare the offers

Read the saved quotations and use their field labels to locate the values. Calculate the complete cost including shipping, and reject any offer that misses a requirement. Sort the remaining offers by price. The checks at the end confirm the example chooses the expected supplier.

[`snippet_13_03.py`](snippet_13_03.py)

```python
def read_offer(path):
    document = PDF.read(path)
    if document is None:
        raise ValueError(f"Unable to read {path.name}")
    pages = Pipeline([Source(), GetText()]).process(document)
    content = "\n".join(pages.values())

    def field(label):
        match = re.search(rf"^{re.escape(label)}:\s*(.+)$", content, re.M)
        if match is None:
            raise ValueError(f"{path.name}: field {label!r} is missing")
        return match.group(1).strip()

    result = {
        "name": field("Supplier"),
        "reference": field("Reference"),
        "quantity": int(field("Quantity")),
        "unit": int(field("Unit price EUR")),
        "shipping": int(field("Shipping EUR")),
        "lead": int(field("Lead time days")),
        "warranty": int(field("Warranty months")),
        "filename": path.name,
    }
    if field("Item") != "USB-C docking station" or result["quantity"] != quantity:
        raise ValueError(f"{path.name}: incompatible quotation")
    return result


# The comparison below uses the PDF files, not the original dictionaries.
quotes = [read_offer(path) for path in sorted(QUOTE_DIR.glob("*.pdf"))]
for quote in quotes:
    quote["total"] = quote["unit"] * quote["quantity"] + quote["shipping"]
    reasons = []
    if quote["total"] > budget:
        reasons.append("Over budget")
    if quote["lead"] > deadline:
        reasons.append("Delivery too late")
    if quote["warranty"] < minimum_warranty:
        reasons.append("Warranty too short")
    quote["status"] = ", ".join(reasons) or "Meets requirements"

quotes.sort(key=lambda quote: quote["total"])
qualified = [q for q in quotes if q["status"] == "Meets requirements"]
winner = qualified[0] if qualified else None
assert winner is not None
assert winner["name"] == "Northstar Supply"
assert winner["total"] == 3141
```

### Step 4: Design a decision-ready report

Put the recommended supplier at the top, repeat the buying limits, and add a table showing all offers. Highlight the selected offer so a busy reader can immediately see the result and the trade-offs.

[`snippet_13_04.py`](snippet_13_04.py)

```python
def money(value):
    return f"EUR {value:,}"


report = Document()
page = Page(width_in_points=W, height_in_points=H)
report.append_page(page)
page_heading(page, "Procurement comparison", "BUYING BRIEF  /  IT EQUIPMENT  /  24 units")

# Make the recommendation readable before showing all the details.
block(page, 36, 141, 523, 131, PALE)
block(page, 36, 141, 5, 131, TEAL)
text(page, "RECOMMENDED SUPPLIER", 56, 156, 479, 10, TEAL, True)
text(page, winner["name"], 56, 176, 479, 25, NAVY, True)
text(page, money(winner["total"]), 56, 211, 210, 19, NAVY, True)
text(page, f"{winner['lead']} working days  |  {winner['warranty']} months warranty",
     56, 240, 475, 11, GRAY)

text(page, "Purchase requirements", 36, 297, 523, 17, NAVY, True)
for x, label, value in [(36, "Maximum budget", money(budget)),
                        (218, "Required delivery", f"{deadline} days"),
                        (400, "Minimum warranty", f"{minimum_warranty} months")]:
    block(page, x, 326, 159, 57, "F2F5F7")
    text(page, label, x + 10, 334, 139, 10, GRAY)
    text(page, value, x + 10, 351, 139, 14, NAVY, True)

text(page, "Compare all received quotations", 36, 404, 523, 17, NAVY, True)
headers = ("Supplier", "Landed cost", "Days", "Warranty", "Status")
xs = (46, 221, 316, 368, 434)
widths = (165, 85, 42, 60, 113)
block(page, 36, 435, 523, 34, NAVY)
for x, label, width in zip(xs, headers, widths):
    text(page, label, x, 445, width, 10, WHITE, True)

for index, quote in enumerate(quotes):
    top = 469 + index * 52
    background = PALE if quote is winner else ("F3F6F8" if index % 2 == 0 else WHITE)
    block(page, 36, top, 523, 52, background)
    values = (quote["name"], money(quote["total"]), str(quote["lead"]),
              f"{quote['warranty']} mo", quote["status"])
    for x, value, width in zip(xs, values, widths):
        text(page, value, x, top + 8, width, 10,
             TEAL if quote is winner else INK, quote is winner)
    text(page, quote["reference"], xs[0], top + 27, widths[0], 9, GRAY)
```

### Step 5: Explain the decision and preserve the evidence

Explain why the cheapest offer was not selected. Save a CSV copy of the comparison and attach it, together with the original supplier quotations, to the report. That lets the next person inspect the same evidence without looking for files in other folders.

[`snippet_13_05.py`](snippet_13_05.py)

```python
text(page, "Why this supplier?", 36, 648, 523, 17, NAVY, True)
cheapest = quotes[0]
explanation = (
    f"{cheapest['name']} is {money(winner['total'] - cheapest['total'])} cheaper, "
    f"but its {cheapest['lead']}-day lead time misses the deadline. "
    f"{winner['name']} meets every requirement and has the lowest cost among "
    "qualifying quotations."
)
text(page, explanation, 36, 675, 523, 12)
text(page, "Source files: original quotations and comparison.csv are attached.",
     36, 742, 523, 10, GRAY)
block(page, 36, 777, 523, 2, TEAL)
text(page, "FICTIONAL DEMONSTRATION  /  Costs before tax  /  01",
     36, 788, 523, 9, GRAY)

columns = ["name", "reference", "quantity", "unit", "shipping",
           "total", "lead", "warranty", "status", "filename"]
with (HERE / "comparison.csv").open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(quotes)

for quote in quotes:
    path = QUOTE_DIR / quote["filename"]
    report.append_file(path.name, path.read_bytes())
report.append_file("comparison.csv", (HERE / "comparison.csv").read_bytes())
PDF.write(report, HERE / "output.pdf")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open output.pdf to see the recommendation and comparison, or open comparison.csv to reuse the extracted figures. The three fictional source documents are in quotes/ and are also attached to the report. Running the program again regenerates these files.

## Take it further

Try a different budget, change delivery dates, or introduce other criteria such as payment terms. For production use, adapt the extraction rules to the different document formats used by your real suppliers and flag missing information for human review.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
