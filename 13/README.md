# ![borb logo](../logo/borb_square_64_64.png) article 13: Choose the best supplier from incoming quotations

**Difficulty:** Advanced  
**Other libraries needed:** None (Python standard library only)  
**Time to complete:** 40–55 minutes  
**What you will learn:** text extraction, regular expressions, decision rules, comparison reports, CSV, file attachments

## What we are going to build

A purchasing team has received three offers for 24 docking stations. The price is not the only consideration: the order must arrive on time and meet a minimum warranty requirement. Comparing the files manually makes it easy to miss shipping fees or delivery conditions. This example creates three fictional supplier quotations, reads the actual PDF files and extracts the figures, then produces a compact, decision-ready purchasing report with the supporting documents attached. The costs exclude tax and are purely illustrative.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Use the GitHub version of borb described in the [setup instructions](../README.md#get-started) until the recently added features in this example are available in a released package.

The example creates its own quotations, so no external documents are required. The quotations use consistent field labels. Real supplier documents often differ in layout, and scanned documents require additional text recognition, which this example does not attempt.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Set the buying requirements

Start with the exact criteria that every offer must meet. We also create three sample offers so everyone can run the example without private company data.

Set the quantity, maximum total price, maximum delivery time and minimum warranty once; these four values express the team's purchasing criteria. Each offer dictionary has a reference, supplier name and comparable numeric fields. The three sample offers deliberately have different trade-offs. This separates deciding what matters from designing the report, and will let the later comparison reject an otherwise low-priced offer.

[`snippet_13_01.py`](snippet_13_01.py)

```python
from pathlib import Path
import csv
import re

from borb.pdf import (
    Document, FixedColumnWidthTable, HexColor, Paragraph, Page, PDF,
    SingleColumnLayout, Table,
)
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
```

### Step 2: Produce sample supplier documents

A supplier normally provides a separate file. To recreate that situation, build three simple quotations and save each one. SingleColumnLayout arranges paragraphs in order; a borderless table creates the banner. Reuse those two ideas in the final report.

The layout helper creates and appends a blank page for whichever document it receives, and the paragraph helper centralizes the color, font and size choices. In the quotation loop each supplier gets a separate Document. Its labeled lines make the sample quotations structured enough to read back with text extraction. Creating three actual input PDFs means our comparison is testing how to recover information from saved documents, not merely comparing the original list of dictionaries.

[`snippet_13_02.py`](snippet_13_02.py)

```python
def new_layout(document):
    page = Page()
    document.append_page(page)
    return SingleColumnLayout(
        page, margin_left=36, margin_right=36,
        margin_top=36, margin_bottom=36,
    )


def paragraph(value, size=12, color=INK, bold=False, **style):
    return Paragraph(
        str(value), font_size=size, font_color=HexColor(color),
        font="Helvetica-Bold" if bold else "Helvetica", **style,
    )


def page_heading(layout, heading, subtitle):
    # A borderless table keeps the two lines together in a banner.
    header = FixedColumnWidthTable(number_of_rows=2, number_of_columns=1)
    for value, size, color, bold in [
        (heading, 26, WHITE, True),
        (subtitle, 11, "C4DADC", False),
    ]:
        header.append_layout_element(Table.TableCell(
            paragraph(value, size, color, bold),
            background_color=HexColor(NAVY),
            padding_left=16, padding_right=16,
            padding_top=10, padding_bottom=10,
        ))
    layout.append_layout_element(header.no_borders())


for offer in offers:
    quote = Document()
    layout = new_layout(quote)
    page_heading(layout, offer["name"], "Supplier quotation | Fictional sample")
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
    for line in lines:
        layout.append_layout_element(paragraph(line, 14, margin_top=20))
    PDF.write(quote, QUOTE_DIR / f"{offer['reference']}.pdf")
```

### Step 3: Extract and compare the offers

Read the saved quotations and use their field labels to locate the values. Calculate the complete cost including shipping, and reject any offer that misses a requirement. Sort the remaining offers by price. The checks at the end confirm the example chooses the expected supplier.

`Pipeline([Source(), GetText()])` reads each page and returns the collected text by page number. Joining the values gives one searchable string. The small `field` helper looks for a label at the start of a line followed by a colon, then extracts the rest of that line; `re.escape` protects the label's punctuation, and the multiline flag lets the match start on any line.

Missing labels and incompatible quantities stop the program. The cost is quantity times unit price plus shipping, and each failed limit adds a reason. Sorting by total first means the first qualified offer is the least expensive among those that meet all requirements.

The assertions are for this fictional sample, not a rule that Northstar must always win. Arbitrary supplier layouts or scanned quotations need a more suitable extraction strategy.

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

Put the recommended supplier at the top, repeat the buying limits, and add a table showing all offers. borb works out the row heights and spacing. Highlight the selected offer so a busy reader can immediately see the result and the trade-offs.

A one-column table makes the recommendation look like a card, with the selected supplier name and amount larger than the surrounding text. The requirements are repeated in a smaller table, ensuring readers can see why price is not the only factor. The comparison fills five columns from each quote's dictionary. Since `winner` is one of the dictionaries in the sorted list, `quote is winner` selects that exact row for a distinct background; other rows alternate subtly. Line breaks in the supplier cell place the reference underneath its name.

[`snippet_13_04.py`](snippet_13_04.py)

```python
def money(value):
    return f"EUR {value:,}"


report = Document()
layout = new_layout(report)
page_heading(layout, "Procurement comparison", "BUYING BRIEF  /  IT EQUIPMENT  /  24 units")

# Highlight the winning supplier in a full-width panel.
recommendation = FixedColumnWidthTable(
    number_of_rows=4, number_of_columns=1,
    border_color=HexColor(TEAL), border_width_left=4,
    margin_top=18, margin_bottom=15,
)
for value, size, color, bold in [
    ("RECOMMENDED SUPPLIER", 10, TEAL, True),
    (winner["name"], 25, NAVY, True),
    (money(winner["total"]), 20, NAVY, True),
    (f"{winner['lead']} working days  |  {winner['warranty']} months warranty",
     11, GRAY, False),
]:
    recommendation.append_layout_element(Table.TableCell(
        paragraph(value, size, color, bold),
        background_color=HexColor(PALE),
        padding_left=14, padding_right=14,
        padding_top=5, padding_bottom=5,
        border_width_top=0, border_width_bottom=0,
        border_width_left=0, border_width_right=0,
    ))
layout.append_layout_element(recommendation)

layout.append_layout_element(paragraph("Purchase requirements", 17, NAVY, True))
limits = FixedColumnWidthTable(
    number_of_rows=2, number_of_columns=3, margin_bottom=18,
)
for values, size, color, bold in [
    (("Maximum budget", "Required delivery", "Minimum warranty"), 10, GRAY, False),
    ((money(budget), f"{deadline} days", f"{minimum_warranty} months"), 14, NAVY, True),
]:
    for value in values:
        limits.append_layout_element(Table.TableCell(
            paragraph(value, size, color, bold),
            background_color=HexColor("F2F5F7"),
            border_color=HexColor(WHITE),
            padding_left=8, padding_right=8,
            padding_top=5, padding_bottom=5,
        ))
layout.append_layout_element(limits)

layout.append_layout_element(paragraph(
    "Compare all received quotations", 17, NAVY, True,
))
comparison = FixedColumnWidthTable(
    number_of_rows=len(quotes) + 1, number_of_columns=5,
    column_widths=[3, 2, 1, 1, 3], margin_bottom=18,
)
for value in ("Supplier", "Landed cost", "Days", "Warranty", "Status"):
    comparison.append_layout_element(Table.TableCell(
        paragraph(value, 10, WHITE, True),
        background_color=HexColor(NAVY),
        padding_left=6, padding_right=6, padding_top=9, padding_bottom=9,
    ))
for index, quote in enumerate(quotes):
    background = PALE if quote is winner else ("F3F6F8" if index % 2 == 0 else WHITE)
    values = (f"{quote['name']}\n{quote['reference']}", money(quote["total"]),
              str(quote["lead"]), f"{quote['warranty']} mo", quote["status"])
    for value in values:
        comparison.append_layout_element(Table.TableCell(
            paragraph(value, 10, TEAL if quote is winner else INK, quote is winner),
            background_color=HexColor(background),
            padding_left=6, padding_right=6, padding_top=12, padding_bottom=12,
        ))
layout.append_layout_element(comparison.no_borders())
```

### Step 5: Explain the decision and preserve the evidence

Explain why the cheapest offer was not selected. Save a CSV copy of the comparison and attach it, together with the original supplier quotations, to the report. That lets the next person inspect the same evidence without looking for files in other folders.

The sorted list's first offer is the cheapest overall; the explanation compares it with the chosen qualifying offer and uses its recorded delivery time to explain the missed deadline in this sample. `DictWriter` creates a spreadsheet-ready version of the comparison. The filenames stored while reading each quote let us find and attach the exact original documents, rather than recreating them from the extracted values. Finally, one `PDF.write` produces a one-page recommendation with all four supporting files recoverable inside it.

[`snippet_13_05.py`](snippet_13_05.py)

```python
layout.append_layout_element(paragraph("Why this supplier?", 17, NAVY, True))
cheapest = quotes[0]
explanation = (
    f"{cheapest['name']} is {money(winner['total'] - cheapest['total'])} cheaper, "
    f"but its {cheapest['lead']}-day lead time misses the deadline. "
    f"{winner['name']} meets every requirement and has the lowest cost among "
    "qualifying quotations."
)
layout.append_layout_element(paragraph(explanation, 12))
layout.append_layout_element(paragraph(
    "Source files: original quotations and comparison.csv are attached.", 10, GRAY,
))
layout.append_layout_element(paragraph(
    "FICTIONAL DEMONSTRATION  /  Costs before tax",
    9, GRAY, border_color=HexColor(TEAL), border_width_top=1, padding_top=8,
))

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
assert report.get_number_of_pages() == 1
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
