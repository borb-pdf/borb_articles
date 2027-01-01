# ![borb logo](../logo/borb_square_64_64.png) article 27: Turn a spreadsheet into a printable contact directory

**Difficulty:** Beginner  
**Other libraries needed:** None (Python standard library only)  
**Time to complete:** 10–15 minutes  
**What you will learn:** CSV input, dictionaries, tables, column widths, margins and padding, PDF generation

## What we are going to build

A growing team keeps names, departments and email addresses in a shared spreadsheet. New starters could use a printed directory, but copying everyone into a document each time the spreadsheet changes is a slow and error-prone job.

We will turn a simple CSV file into a one-page contact directory for the fictional Meridian Studio. The program reads twelve contacts, arranges them in a clear three-column table, and saves a PDF ready to print. When someone changes teams or joins the studio, update the CSV and run the same program again.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Open [contacts.csv](contacts.csv) to see the sample input. Its first row contains the column names, and each of the following rows represents one colleague. A spreadsheet can save this kind of file as CSV (comma-separated values). All names and addresses here are fictional examples; the example.org domain is reserved for examples. Keep your real directory internal and only share contact details you have permission to publish.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Read the spreadsheet

The first two imports come from Python itself, so no additional installation is needed. `csv` reads spreadsheet-style files, and `Path` helps us refer to files on disk. From borb we import the tools that will create the document, arrange its contents and save it.

`__file__` is the path to this Python program. Its parent folder also holds our contacts.csv, so the program will find the input even if it is launched from a different working folder. `with` opens the file and closes it automatically when reading finishes. `encoding="utf-8"` tells Python how to decode its characters; `newline=""` lets the CSV reader handle line endings.

`DictReader` uses each column name from the first line as a dictionary key. The first contact becomes a dictionary with the keys `Name`, `Team` and `Email`; wrapping the reader in `list(...)` collects all the dictionaries so we can count them and loop over them later.

Open contacts.csv before reading this step: the header names are exactly the dictionary keys used later by the table. Adding a contact is just adding one more CSV row.

[`snippet_27_01.py`](snippet_27_01.py)

```python
import csv
from pathlib import Path
from borb.pdf import (
    Document, Page, PDF, SingleColumnLayout, Paragraph,
    FixedColumnWidthTable, Table, HexColor,
)

folder = Path(__file__).resolve().parent
with (folder / "contacts.csv").open(newline="", encoding="utf-8") as file:
    contacts = list(csv.DictReader(file))
```

### Step 2: Create a page and give it a title

A `Document` is the whole PDF, a `Page` is one sheet in it, and `append_page` adds that sheet to the document. `SingleColumnLayout` is a convenient way to place content in a vertical sequence. We set the four page margins to leave empty space around the edge; borb handles the positions for us.

`HexColor` creates a colour from a six-character hexadecimal code, just as on a website. We reuse the same dark navy and teal for a consistent look. A `Paragraph` is a block of text whose font, colour, size and spacing we can customise. Each call to `append_layout_element` adds the next block below the preceding one.

Our title uses a bold, larger font, while the smaller subtitle states the number of people in the directory. The f-string inserts `len(contacts)`, the number of CSV records, directly into the subtitle. We do not have to change the title or count manually when someone is added.

Change one of the color codes to see how easily you can give the directory a new style. The layout itself is responsible for keeping the heading and following table separate.

[`snippet_27_02.py`](snippet_27_02.py)

```python
navy = HexColor("233C46")
teal = HexColor("176F70")

document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(
    page, margin_top=48, margin_bottom=48,
    margin_left=42, margin_right=42,
)
layout.append_layout_element(Paragraph(
    "MERIDIAN STUDIO  /  PEOPLE", font="Helvetica-Bold",
    font_size=11, font_color=teal, margin_bottom=8,
))
layout.append_layout_element(Paragraph(
    "Team contact directory", font="Helvetica-Bold",
    font_size=29, font_color=navy, margin_bottom=6,
))
layout.append_layout_element(Paragraph(
    f"{len(contacts)} contacts  |  Fictional example",
    font_size=12, font_color=teal, margin_bottom=20,
))
```

### Step 3: Put the contact details in a table

`FixedColumnWidthTable` creates a grid. We tell it how many columns we need and how many rows to allow, using one extra row for the column headings. The numbers in `column_widths=[3, 2, 5]` are relative widths: the email column is the widest because email addresses are longer than names or departments. The first loop adds one cell for each of the three headings, in order. A `TableCell` wraps its text and can have its own background, such as our navy header with white text.

The outer loop visits every contact in the CSV; the inner loop visits the three column names. `contact[column]` looks up the current value in the contact dictionary, for example their email address. As we append each new cell, borb fills the current row from left to right and then begins the next row. `enumerate` provides the row index as well as the contact, starting at zero. The expression `index % 2 == 0` is true on even-numbered indices, so we can give alternating rows pale teal and white backgrounds to make the names easy to follow.

`no_borders()` removes the cell outlines. Padding is the blank space inside a cell between the text and its edges. We set all four sides at once, with extra vertical padding so the rows have air around them. Finally we append the completed table below the page title. There are no coordinates to calculate.

The two loops have distinct jobs: the first builds a table header once; the second fills one full row for each person. This is why adding another CSV row changes the table's row count automatically, without adding another hard-coded paragraph.

[`snippet_27_03.py`](snippet_27_03.py)

```python
columns = ["Name", "Team", "Email"]
table = FixedColumnWidthTable(
    number_of_rows=len(contacts) + 1,
    number_of_columns=len(columns), column_widths=[3, 2, 5],
)
for column in columns:
    table.append_layout_element(Table.TableCell(
        Paragraph(column, font="Helvetica-Bold", font_size=12,
                  font_color=HexColor("FFFFFF")),
        background_color=navy,
    ))

for index, contact in enumerate(contacts):
    background = HexColor("EEF5F4") if index % 2 == 0 else HexColor("FFFFFF")
    for column in columns:
        table.append_layout_element(Table.TableCell(
            Paragraph(contact[column], font_size=11, font_color=navy),
            background_color=background,
        ))

table.no_borders().set_padding_on_all_cells(
    padding_bottom=12, padding_left=9, padding_right=9, padding_top=12,
)
layout.append_layout_element(table)
```

### Step 4: Save the directory

A last short paragraph reminds readers where the data came from and how to update it. `PDF.write` takes the document we have assembled and the destination file path. It writes the PDF to output.pdf in the same folder as the program. Unlike a printed copy, the CSV remains editable and is never changed by our script. Running the script again regenerates the directory from the current input.

Open the saved directory and check that all twelve people are shown. For a longer directory, add explicit batches and repeat the header on each new page rather than assuming a single-page table can fit an unlimited contact list.

[`snippet_27_04.py`](snippet_27_04.py)

```python
layout.append_layout_element(Paragraph(
    "To update this directory, edit contacts.csv and run the program again.",
    font_size=10, font_color=teal, margin_top=15,
))
PDF.write(what=document, where_to=folder / "output.pdf")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open [output.pdf](output.pdf). The sample has one page, a header, twelve contacts grouped in the same order as the CSV, and an update note. Verify one name and email address against contacts.csv. Try changing a team name in the input, saving it, and running the program again. The script replaces the PDF, not your CSV. This compact design is intended for a short team directory. For a much larger team, split the data into departments and build a separate table per page.

## Take it further

Add an extension or location column to the CSV, add the field to the `columns` list, and adjust the relative column widths to leave room for it. Or sort contacts by name before adding their rows. Once the directory is correct, consider arranging larger directories into a separate page for each team.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
