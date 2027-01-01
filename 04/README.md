# ![borb logo](../logo/borb_square_64_64.png) article 04: Running an event with Python

**Difficulty:** Intermediate  
**Other libraries needed:** `segno`, `Pillow`  
**Time to complete:** 25–40 minutes  
**What you will learn:** CSV records, QR codes, personalized documents, event tickets, badges, attendee register

## What we are going to build

A small Python meetup needs printable tickets and name badges without maintaining a large ticketing platform. The organizers already have a list of attendees; copying each name into a design file creates work and increases the risk of duplicate or missing ticket numbers.

We'll use a fictional registration CSV to build a batch of personalized printable tickets and badges, plus an attendee register for the check-in desk. Each QR code holds only a unique registration identifier, and the register shows which identifier belongs to which attendee.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "segno" "Pillow"
```

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Read the registration list

Store each attendee’s name, organization and registration ID in a CSV file. A registration number, rather than personal details, goes into the QR code. Check that no two attendees have the same number before generating any tickets.

`DictReader` creates one dictionary for each registration. The list comprehension copies just the registration IDs; converting that list to a set removes duplicates. If the two counts differ the assertion stops before any bad tickets are printed. We find the CSV relative to the script rather than depending on the current working folder. The QR symbol will contain only the ID, not the attendee's name or organization.

[`snippet_04_01.py`](snippet_04_01.py)

```python
import csv
from io import BytesIO
from pathlib import Path
import segno
from borb.pdf import (
    Document, Page, PDF, Paragraph, HexColor, Image, LayoutElement,
    SingleColumnLayout, FixedColumnWidthTable, Table,
)

HERE = Path(__file__).resolve().parent
with (HERE / "attendees.csv").open(newline="", encoding="utf-8") as source:
    attendees = list(csv.DictReader(source))
registration_ids = [row["registration_id"] for row in attendees]
assert len(set(registration_ids)) == len(registration_ids), "Duplicate registration IDs"
assert attendees
```

### Step 2: Design the printable ticket and badge

A consistent set of colors and headings gives the event a recognizable visual identity. Use a two-column table to put details next to a ticket QR code, and a single-column table to group the badge fields. The padding keeps the text away from cut edges. Segno creates each code with a four-module white border around the edge so a scanner can easily distinguish it; borb inserts the resulting image.

The helper `registration_qr` passes the ID to Segno, writes a PNG into a `BytesIO` buffer and hands its bytes to borb's `Image` element. The white border of four modules (one module is a little square) is important for scanning. `ticket` creates a vertical details table, then places that table and the image in two cells of a larger table. `badge` uses another small table with four centered lines. Each helper receives one registration and returns a layout element, rather than drawing anything at a page position.

[`snippet_04_02.py`](snippet_04_02.py)

```python
INK = HexColor("211E3B")
MUTED = HexColor("6A638A")
ACCENT = HexColor("6357C3")
LIGHT = HexColor("EFECFD")
WHITE = HexColor("FFFFFF")


def registration_qr(registration_id):
    png = BytesIO()
    segno.make_qr(registration_id).save(
        png, kind="png", scale=8, border=4, dark="black", light="white",
    )
    return Image(png.getvalue(), size=(97, 97),
                 horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE,
                 vertical_alignment=LayoutElement.VerticalAlignment.MIDDLE)


def ticket(attendee):
    details = FixedColumnWidthTable(number_of_rows=5, number_of_columns=1)
    details.append_layout_element(Paragraph(
        "PYTHON COMMUNITY DAY  /  ADMISSION", font_size=10,
        font="Helvetica-Bold", font_color=ACCENT,
    ))
    details.append_layout_element(Paragraph(
        attendee["name"], font_size=22, font="Helvetica-Bold", font_color=INK,
    ))
    details.append_layout_element(Paragraph(
        attendee["organization"], font_size=11, font_color=MUTED,
    ))
    details.append_layout_element(Paragraph(
        "16 January 2027  |  09:00  |  Main hall", font_size=11, font_color=INK,
    ))
    details.append_layout_element(Paragraph(
        "Registration: " + attendee["registration_id"], font_size=10,
        font="Helvetica-Bold", font_color=ACCENT,
    ))
    details.no_borders().set_padding_on_all_cells(2, 0, 0, 2)

    card = FixedColumnWidthTable(
        number_of_rows=1, number_of_columns=2, column_widths=[3, 1],
        border_color=ACCENT, border_width_left=4, background_color=LIGHT,
        margin_top=10, margin_bottom=10,
    )
    card.append_layout_element(details)
    card.append_layout_element(registration_qr(attendee["registration_id"]))
    return card.no_borders().set_padding_on_all_cells(10, 10, 10, 10)


def badge(attendee):
    card = FixedColumnWidthTable(
        number_of_rows=4, number_of_columns=1, background_color=LIGHT,
        padding_top=10, padding_bottom=10, padding_left=10, padding_right=10,
    )
    card.append_layout_element(Paragraph(
        "PYTHON COMMUNITY DAY", font_size=10, font="Helvetica-Bold", font_color=ACCENT,
    ))
    card.append_layout_element(Paragraph(
        attendee["name"], font_size=22, font="Helvetica-Bold", font_color=INK,
    ))
    card.append_layout_element(Paragraph(
        attendee["organization"], font_size=11, font_color=MUTED,
    ))
    card.append_layout_element(Paragraph(
        "ATTENDEE  |  " + attendee["registration_id"], font_size=9,
        font="Helvetica-Bold", font_color=ACCENT,
    ))
    return card.no_borders().set_padding_on_all_cells(5, 0, 0, 5)
```

### Step 3: Generate the personalized tickets

Place up to four tickets on each sheet by appending them to a SingleColumnLayout. Create a new page for each batch. The ticket design stays the same while names and QR codes change.

`event_sheet` creates and appends a blank page, gives it a new layout, and adds a shared title and subtitle. In the outer loop, `range(0, len(attendees), 4)` advances by four registrations each time. The slice `attendees[start:start + 4]` supplies at most four, even for an incomplete final batch. The inner loop builds one ticket for each registration and appends it below the preceding ticket. For six attendees this produces two ticket pages, with four and two tickets.

[`snippet_04_03.py`](snippet_04_03.py)

```python
document = Document()


def event_sheet(title, subtitle):
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_top=32, margin_bottom=30,
                               margin_left=34, margin_right=34)
    layout.append_layout_element(Paragraph(
        title, font="Helvetica-Bold", font_size=30, font_color=INK,
        margin_bottom=5,
    ))
    layout.append_layout_element(Paragraph(
        subtitle, font="Helvetica-Bold", font_size=10, font_color=ACCENT,
        margin_top=5, margin_bottom=10,
    ))
    return layout


for start in range(0, len(attendees), 4):
    layout = event_sheet("Community Day", "DEMO EVENT  |  PRINT AND CUT THE TICKETS")
    for attendee in attendees[start:start + 4]:
        layout.append_layout_element(ticket(attendee))
    layout.append_layout_element(Paragraph(
        "Scan the ID at check-in and look it up in the attendee register.",
        font_size=10, font_color=MUTED, margin_top=8,
    ))
```

### Step 4: Create matching name badges

Reuse the same registration records to build a two-column grid of name badges. The table keeps badges side by side and the padding leaves space to cut them out. Keeping tickets and badges tied to a single list ensures the identifiers and spelling agree.

The same slicing idea now uses batches of eight. Each batch needs two columns and `(len(batch) + 1) // 2` rows, rounding up for an odd number of badges. The first badge occupies the left cell, the next the right. An empty paragraph fills an unused final cell. The card width and row height follow the table's layout, while its padding and borders provide separation for cutting.

[`snippet_04_04.py`](snippet_04_04.py)

```python
for start in range(0, len(attendees), 8):
    layout = event_sheet(
        "Name badges", "DEMO EVENT  |  PRINT, CUT AND INSERT INTO BADGE HOLDERS",
    )
    batch = attendees[start:start + 8]
    grid = FixedColumnWidthTable(number_of_rows=(len(batch) + 1) // 2,
                                 number_of_columns=2, margin_top=10)
    for attendee in batch:
        grid.append_layout_element(badge(attendee))
    if len(batch) % 2:
        grid.append_layout_element(Paragraph(" "))

    grid.no_borders().set_padding_on_all_cells(8, 8, 8, 8)
    layout.append_layout_element(grid)
```

### Step 5: Build a check-in register and save the event pack

Create a register table sorted by attendee name, with the registration ID and an empty check-in field. A volunteer can scan an ID and locate the matching person or check them in manually. This simple workflow does not claim that a QR code alone prevents ticket reuse: volunteers must update the register when someone enters.

`sorted(..., key=lambda a: a["name"])` creates a name-ordered list without modifying the original registration list. We allocate one row per attendee plus headings, and add four entries from each record, leaving the last for a volunteer's mark. The register uses batches of 21 to leave room for the page header and note. The page-count formula rounds up each of the three batch counts separately, so a failed assertion reveals an unexpected extra or missing page.

[`snippet_04_05.py`](snippet_04_05.py)

```python
ordered = sorted(attendees, key=lambda a: a["name"])
for start in range(0, len(ordered), 21):
    layout = event_sheet("Check-in register", "16 JANUARY 2027  |  ORGANIZER COPY")
    batch = ordered[start:start + 21]
    register = FixedColumnWidthTable(
        number_of_rows=len(batch) + 1, number_of_columns=4,
        column_widths=[4, 4, 2, 1],
    )
    for title in ("ATTENDEE", "ORGANIZATION", "ID", "IN"):
        register.append_layout_element(Table.TableCell(
            Paragraph(title, font_size=9, font="Helvetica-Bold", font_color=WHITE),
            background_color=ACCENT,
        ))
    for index, attendee in enumerate(batch):
        values = (attendee["name"], attendee["organization"],
                  attendee["registration_id"], "[  ]")
        for value in values:
            register.append_layout_element(Table.TableCell(
                Paragraph(value, font_size=10, font_color=INK),
                background_color=LIGHT if index % 2 == 0 else HexColor("F8F7FD"),
            ))
    register.no_borders().set_padding_on_all_cells(6, 8, 8, 6)
    layout.append_layout_element(register)
    layout.append_layout_element(Paragraph(
        "Check each attendee in once. This is not a real ticketing or access-control system.",
        font_size=10, font_color=MUTED,
    ))

output = HERE / "output.pdf"
PDF.write(what=document, where_to=output)
expected_pages = (len(attendees) + 3) // 4 + (len(attendees) + 7) // 8 + (len(attendees) + 20) // 21
assert document.get_number_of_pages() == expected_pages
print(f"Created {len(attendees)} tickets, {len(attendees)} badges and a register.")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf`: the first two pages are tickets, the third page is badges, and the final page is the register. Use a phone camera or QR scanner to see the fictional registration ID stored by a ticket. Keep the register for the demo check-in process. Running the program again regenerates the same ticket set.

## Take it further

Export the attendee register as a separate PDF for volunteers. Extend the registration data with session selections, dietary preferences where appropriate, or different badge styles for speakers and staff. For a real event, collect the minimum personal data needed and protect check-in records.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
