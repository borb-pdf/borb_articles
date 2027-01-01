# ![borb logo](../logo/borb_square_64_64.png) article 26: Generate a simple consulting invoice in Python

**Difficulty:** Beginner  
**Other libraries needed:** None (Python standard library only)  
**Time to complete:** 10–15 minutes  
**What you will learn:** lists and tuples, automatic page layout, tables, calculating totals, PDF generation

## What we are going to build

A small consulting business often needs to prepare an invoice for a few hours of work. Rather than copying the previous invoice and adding up the prices by hand, we can describe the work in Python and let the program create the document for us.

We'll make a one-page invoice with a company name, client name, reference, service table and calculated amount due. All names, prices and details are fictional. You can change just the records at the start of the program to make another invoice, while keeping the same design.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

This example assumes only basic Python. You do not need to know how PDF documents work. To keep the arithmetic straightforward, all hourly rates are whole euros, and the example does not calculate tax or attempt to meet local invoice requirements.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Describe what we are charging for

The first two imports provide the tools we will need. `Path` helps us choose where to save the finished file. From borb, we import building blocks for a document: `Document` holds the pages, `Page` represents one sheet of paper, `Paragraph` adds text, and `SingleColumnLayout` and `FixedColumnWidthTable` arrange that text for us. `HexColor` chooses colors, `LayoutElement` gives us alignment options, and `PDF` saves the result.

The invoice data is ordinary Python. A string holds the client name and another holds an invoice reference. `services` is a list of three items. Each item is a tuple containing the description, number of hours and hourly rate in euros, in that order. Keeping these records together means we only have to change one list when our work changes.

For instance, you can change the invoice reference or add a fourth service tuple without changing the layout code. The table size will be calculated from the new list.

[`snippet_26_01.py`](snippet_26_01.py)

```python
from pathlib import Path
from borb.pdf import (
    Document, Page, PDF, Paragraph, SingleColumnLayout,
    FixedColumnWidthTable, HexColor, LayoutElement,
)

client = "Maple Lane Studio"
invoice_number = "INV-001"
services = [
    ("Website consultation", 3, 80),
    ("Content review", 2, 65),
    ("Training session", 1, 120),
]
```

### Step 2: Create a page and add the invoice heading

Think of `Document()` as an empty collection of pages. We make a `Page()` and add it to the document with `append_page`. Then we connect a `SingleColumnLayout` to that page. It places each new element below the last, within the page margins, so there is no need to calculate positions.

`Paragraph` takes the text to show. The optional `font`, `font_size` and `font_color` settings control how it looks. `margin_bottom` adds space after a paragraph. The colors are written as six hexadecimal digits, the same format as web colors (without the `#`). We save them in variables so the rest of the invoice can use the same palette. The strings starting with `f` insert our client name and invoice reference into the surrounding text. This way, the headings update automatically when we change the data.

The title and subtitle use different font sizes and colors, but they are all the same kind of layout element. Experiment with changing the title size: the next paragraph will move to accommodate its new height.

[`snippet_26_02.py`](snippet_26_02.py)

```python
document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(page)
navy = HexColor("17394D")
teal = HexColor("177D7C")

layout.append_layout_element(Paragraph(
    "NORTHSTAR CONSULTING", font="Helvetica-Bold", font_size=12,
    font_color=teal, margin_bottom=10,
))
layout.append_layout_element(Paragraph(
    "Invoice", font="Helvetica-Bold", font_size=36, font_color=navy,
))
layout.append_layout_element(Paragraph(
    f"{invoice_number}   |   01 January 2027", font_size=11, margin_bottom=24,
))
layout.append_layout_element(Paragraph(
    f"Bill to: {client}", font_size=16, font_color=navy, margin_bottom=18,
))
```

### Step 3: List the services and calculate what the client owes

The invoice needs four columns: a description, hours, rate and amount. `len(services)` gives the number of service records. Adding one makes room for a header row. The column widths `[10, 3, 4, 5]` are proportions rather than fixed measurements: the description gets ten parts, hours three, the rate four and the amount five. Borb divides the available space for us.

We start by adding the four header cells. Then the outer loop goes through each service tuple and gives its three values separate names. Multiplying hours by rate gives the amount for that line; `total += amount` adds this to the running total. The inner loop adds all four values to the table, one cell at a time, left to right. We turn the hours into text with `str`, and `:.2f` displays prices with two digits after the decimal point.

Finally, `no_borders()` removes the grid lines, `striped()` gives alternating rows a light background, and `set_padding_on_all_cells()` gives each cell some breathing room. Padding creates space inside each cell, between the text and the edge; the margin creates space outside an element, separating it from its neighbors. The named arguments tell us exactly which side receives each value. The table is then added to the same page layout as the headings.

Try changing one service from two hours to three. Multiplication changes that single line amount, `total += amount` updates the overall invoice, and the same formatted values appear in both places. The table width proportions remain unchanged.

[`snippet_26_03.py`](snippet_26_03.py)

```python
table = FixedColumnWidthTable(
    number_of_rows=len(services) + 1, number_of_columns=4,
    column_widths=[10, 3, 4, 5], margin_bottom=20,
)
for title in ("Service", "Hours", "Rate (EUR)", "Amount (EUR)"):
    table.append_layout_element(Paragraph(title, font="Helvetica-Bold", font_color=navy))

total = 0
for service, hours, rate in services:
    amount = hours * rate
    total += amount
    for value in (service, str(hours), f"{rate:.2f}", f"{amount:.2f}"):
        table.append_layout_element(Paragraph(value))

table.no_borders().striped(even_row_color=HexColor("EDF4F5"))
table.set_padding_on_all_cells(
    padding_bottom=10, padding_left=8, padding_right=8, padding_top=10,
)
layout.append_layout_element(table)
```

### Step 4: Show the total and save the invoice

The final amount is now stored in `total`, ready to display in one large paragraph. `horizontal_alignment=LayoutElement.HorizontalAlignment.RIGHT` places the amount on the right, where invoice totals are easy to find. We add two more paragraphs for a friendly closing and a note making it clear that this is just a fictional example.

`Path(__file__).resolve().parent` finds the directory containing the Python script, so the file is saved next to it even if we start the program in a different directory. `PDF.write` takes the document we have built (`what`) and the destination file (`where_to`). The last line prints a short confirmation in the terminal, using the same total that appears in the document.

Run the script again after changing a rate. The saved PDF is replaced, while the Python data remains your editable source. The invoice omits tax and payment-processing rules because this is an example of layout and arithmetic.

[`snippet_26_04.py`](snippet_26_04.py)

```python
layout.append_layout_element(Paragraph(
    f"Amount due: EUR {total:.2f}", font="Helvetica-Bold", font_size=24,
    font_color=navy, horizontal_alignment=LayoutElement.HorizontalAlignment.RIGHT,
    margin_bottom=30,
))
layout.append_layout_element(Paragraph(
    "Thank you for working with Northstar Consulting!", font_color=teal,
))
layout.append_layout_element(Paragraph(
    "Fictional example. No tax calculation is included.", font_size=10,
    margin_top=12, font_color=HexColor("667784"),
))
output = Path(__file__).resolve().parent / "output.pdf"
PDF.write(what=document, where_to=output)
print(f"Saved {invoice_number}: EUR {total:.2f}")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf` in a PDF reader. There should be three service rows: EUR 240.00, EUR 130.00 and EUR 120.00. Adding them gives the EUR 490.00 amount due printed at the end of the invoice. To create another example, change the client name, reference and services in `main.py` (or in the first snippet, then rebuild the article). Run the script again to replace the example PDF.

## Take it further

Try changing the number of hours for a service, adding a fourth row or updating the company colors. The table and total will adapt automatically for a short list. For a larger business project, read the service records from a CSV file and add the appropriate invoice details for your situation.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
