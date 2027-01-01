# ![borb logo](../logo/borb_square_64_64.png) article 30: Find the right support note in a folder of PDFs

**Difficulty:** Beginner  
**Other libraries needed:** None (Python standard library only)  
**Time to complete:** 15–20 minutes  
**What you will learn:** PDF reading, text extraction, keyword search, page numbers, tables, folder automation

## What we are going to build

A support team receives dozens of notes in PDF format. When a customer asks about a refund, a team member has to open each document, search for the word and remember which pages to read. A small Python program can do the repetitive search and produce a single review sheet.

We will search four fictional support notes for the word **refund** and see exactly which documents and page numbers contain it. Then we will create a compact PDF summary that a teammate can use to find the original information. The notes are supplied with the example, so there is no need to download any data.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

The [support_notes](support_notes/) folder contains four fictional PDF files: [account-access.pdf](support_notes/account-access.pdf), [delivery.pdf](support_notes/delivery.pdf), [orders.pdf](support_notes/orders.pdf) and [payments.pdf](support_notes/payments.pdf). Open them to see the sample text. The optional [make_inputs.py](make_inputs.py) regenerates this small collection. These PDFs contain ordinary computer-generated text. A scanned photograph of a paper page is different: its words are part of an image, so identifying those words requires text recognition (OCR), which this tutorial does not do.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Locate the PDFs to search

We first import the pieces of Python and borb that we will use. `Path` is part of Python and lets us work with files and folders. `PDF`, `Source`, `GetText` and `Pipeline` help us read documents; the other borb classes will help us create the summary later.

`Path(__file__).resolve().parent` points to the folder containing this script. We set the keyword in one variable so changing the search later only requires editing one line. The `glob("*.pdf")` call finds all files ending in .pdf in the support_notes folder. The asterisk means any filename. We sort the file paths so results appear in a predictable order, and stop with a clear message if our input folder contains no PDFs.

Keeping the keyword separate from the folder path lets you try another search without editing any of the PDF-reading code. The files are the actual sample support notes, not an extracted text index.

[`snippet_30_01.py`](snippet_30_01.py)

```python
from pathlib import Path
from borb.pdf import (
    Document, FixedColumnWidthTable, GetText, HexColor, Page,
    Paragraph, PDF, Pipeline, SingleColumnLayout, Source, Table,
)

folder = Path(__file__).resolve().parent
keyword = "refund"
source_files = sorted((folder / "support_notes").glob("*.pdf"))
if not source_files:
    raise ValueError("No PDF files found in support_notes")
```

### Step 2: Look for the keyword on each page

We start with an empty list called `results`. For each PDF file, `PDF.read(path)` opens the document. If it returns no document, stop rather than incorrectly reporting that the file had no matches.

`Pipeline([Source(), GetText()])` asks borb to read the pages and collect their text. Calling `process(document)` gives us a dictionary: each key is a page index and its value is all the text borb collected from that page. We create a fresh pipeline for each file so text from one document does not carry over to another.

The inner loop examines each page. Converting both the search word and page text with `casefold()` lets us match REFUND, Refund and refund equally. The condition checks whether the keyword appears anywhere in that page's text, even inside another word. Each matching page is recorded once, regardless of how many times the keyword appears. Borb counts pages starting from zero, so we add one to show the page number a person would use in a PDF reader. Finally, we store the filename, total number of pages, and sorted list of matching page numbers together in our results list.

Think of the Pipeline as two connected tasks: Source reads the information from the document, and GetText collects the words. It gives the script collected text, not an image of the pages. Image-only scans need text recognition before this particular search works.

[`snippet_30_02.py`](snippet_30_02.py)

```python
results = []
for path in source_files:
    document = PDF.read(path)
    if document is None:
        raise ValueError(f"Cannot open {path.name}")

    page_text = Pipeline([Source(), GetText()]).process(document)
    matching_pages = []
    for page_index, text in page_text.items():
        if keyword.casefold() in text.casefold():
            matching_pages.append(page_index + 1)

    results.append((path.name, document.get_number_of_pages(), sorted(matching_pages)))
```

### Step 3: Start the summary report

Our source files stay unchanged. `Document()` creates a separate document, `Page()` creates its first page, and `append_page(page)` adds that page to the report.

`SingleColumnLayout` places content down the page, one element after another. Margins leave space around the edge of the page, so we do not need to tell borb the exact coordinates of every item. `HexColor` specifies the colours we will use. A `Paragraph` is a text element with options for the size, colour, typeface and spacing of its text. We add three of them to create our heading and show the search term.

The `sum` expression counts one for each file whose list of matching pages is not empty. We show that count in a coloured introductory panel. Padding adds room inside the panel, between its edge and text; margins leave room outside it, separating it from the surrounding elements.

The count of files containing a match is distinct from the count of matching pages. A file with two matching pages still counts as just one matching file in this headline figure.

[`snippet_30_03.py`](snippet_30_03.py)

```python
report = Document()
page = Page()
report.append_page(page)
layout = SingleColumnLayout(page, margin_left=42, margin_right=42,
                            margin_top=48, margin_bottom=42)
ink = HexColor("193F4D")
teal = HexColor("18746B")
layout.append_layout_element(Paragraph("FIELDNOTE SUPPORT / DOCUMENT SEARCH",
    font_size=10, font="Helvetica-Bold", font_color=teal))
layout.append_layout_element(Paragraph("Find the right support note",
    font_size=27, font="Helvetica-Bold", font_color=ink, margin_top=6))
layout.append_layout_element(Paragraph(f'Search term: "{keyword}"', font_size=14))

matching_files = sum(1 for _, _, hits in results if hits)
layout.append_layout_element(Paragraph(
    f"{matching_files} of {len(results)} files contain the search term.",
    font_size=16, background_color=HexColor("E3F0ED"), font_color=teal,
    padding_top=14, padding_bottom=14, padding_left=12, padding_right=12,
    margin_top=10, margin_bottom=12))
```

### Step 4: Put the search results into a table

A table helps someone compare the files without opening each PDF. The `FixedColumnWidthTable` has three columns and one row for every result, plus one row for the headings. The relative widths 5, 2 and 3 give the filename half of the table's width, the page count a fifth and the matching page numbers the rest.

The first loop adds the three heading cells in order. Each `Table.TableCell` wraps its text in a cell with a dark background so the headings stand out. The second loop unpacks each result into a filename, page count and list of matching pages. If the list is not empty, `join` turns its numbers into readable text separated by commas, such as 1, 2. Otherwise we show No match. The small inner loop adds all three values as text to the table, filling the next row. We add padding inside each cell and then place the whole table in the layout.

The filename is the first value in each row, and the page numbers are already sorted by the search step. This makes it easy to open a matching note directly in a viewer and jump to a listed page.

[`snippet_30_04.py`](snippet_30_04.py)

```python
table = FixedColumnWidthTable(1 + len(results), 3, column_widths=[5, 2, 3])
for heading in ("DOCUMENT", "TOTAL PAGES", "MATCHING PAGES"):
    table.append_layout_element(Table.TableCell(
        Paragraph(heading, font_size=10, font="Helvetica-Bold",
                  font_color=HexColor("FFFFFF")), background_color=ink))
for filename, page_count, hits in results:
    matching = ", ".join(str(number) for number in hits) if hits else "No match"
    for value in (filename, str(page_count), matching):
        table.append_layout_element(Paragraph(value, font_size=12))
table.set_padding_on_all_cells(10, 10, 10, 10)
layout.append_layout_element(table)
```

### Step 5: Save the summary and open the results

We add a short note explaining how to use the report and reminding readers of its limits. `PDF.write` saves our new report as output.pdf alongside the script; the PDF files in support_notes are still exactly as they were. The final print statement confirms where to find the result.

With the supplied keyword refund, the orders and payments notes match, while the remaining notes are listed as No match. Try changing the keyword and rerunning; the result table and headline count regenerate from the actual saved PDFs.

[`snippet_30_05.py`](snippet_30_05.py)

```python
layout.append_layout_element(Paragraph(
    "Open a matching document at the listed page numbers. "
    "This search covers readable text only, not text in scanned images.",
    font_size=11, font_color=ink, margin_top=14))
PDF.write(what=report, where_to=folder / "output.pdf")
print("Saved output.pdf")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open output.pdf. The default word refund should match two of the four supplied files: pages 1 and 2 of orders.pdf and page 2 of payments.pdf. Both account-access.pdf and delivery.pdf should show No match. Change the keyword to another non-empty search term such as parcel, then run the program again. The report is regenerated with the new results; none of the original PDFs are modified.

## Take it further

For a real support workflow, try adding another text-based PDF to support_notes, searching for a longer phrase, or passing the keyword as a command-line argument. You could also export the same results to CSV for someone working in a spreadsheet. Avoid sharing reports containing customer information without the appropriate permissions. Larger folders may need a report with more than one page.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
