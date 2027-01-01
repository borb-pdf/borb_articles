# ![borb logo](../logo/borb_square_64_64.png) article 09: A conference program that updates itself

**Difficulty:** Intermediate  
**Other libraries needed:** None (Python standard library only)  
**Time to complete:** 30–40 minutes  
**What you will learn:** Structured data, Page layouts, Headings, Clickable contents, Hyperlinks, Reusable formatting

## What we are going to build

An organizer has a spreadsheet full of sessions, speakers and rooms. Every time a talk changes, somebody needs to update the schedule, the detailed session descriptions and the page numbers in the program.

Let's generate the complete program from one list of sessions. Our fictional event, Signal Conference, has two days of talks. The result is a polished pocket guide with a schedule at the front, a linked contents page and detailed descriptions organized by day. Change a session and rerun the program rather than manually updating several documents.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Use the GitHub version of borb described in the [setup instructions](../README.md#get-started) until the recently added features in this example are available in a released package.

All names, dates, locations and links describe an invented conference. The resource URLs use example.org as placeholders; they do not represent real conference pages. This example uses a compact overview for two days and three sessions per day. For larger events, split the overview into several tables or pages.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Describe the conference

Represent each talk once, keeping the date, time, title, speaker, room and short description together. Both the schedule and the detailed program will use this list, so they cannot accidentally disagree.

A `dict` holds the time, speaker, room, track and other details for one session. We use a single list for the overview and the detailed timetable rather than entering the same schedule twice. `dict.fromkeys` collects unique day names in their first-seen order; converting its keys to a list gives the order for the following loops. Keep sessions in the intended order within each day.

[`snippet_09_01.py`](snippet_09_01.py)

```python
from pathlib import Path

from borb.pdf import (
    ChunkWithURL, Document, Heading, HexColor, Page, Paragraph,
    PDF, FixedColumnWidthTable, SingleColumnLayout, Table, TableOfContents,
    Standard14Fonts,
)

OUTPUT = Path(__file__).resolve().parent
sessions = [
    dict(day="THU / 18 JUNE", time="09:00", title="The art of building simply",
         speaker="Alex Rivera", room="Main hall", track="Keynote",
         details="A practical look at removing complexity before adding new features."),
    dict(day="THU / 18 JUNE", time="10:30", title="A calmer deployment pipeline",
         speaker="Sam Chen", room="Studio A", track="Engineering",
         details="Build a release process that is easy to understand and repeat."),
    dict(day="THU / 18 JUNE", time="13:30", title="Make your data tell a story",
         speaker="Taylor Brooks", room="Studio B", track="Data",
         details="Choose useful charts and turn messy observations into clear decisions."),
    dict(day="FRI / 19 JUNE", time="09:00", title="Designing for real teams",
         speaker="Morgan Lee", room="Main hall", track="Keynote",
         details="Make common tasks easier by learning how people actually work."),
    dict(day="FRI / 19 JUNE", time="11:00", title="Tests that earn their keep",
         speaker="Casey Patel", room="Studio A", track="Engineering",
         details="Start with the problems your users notice and keep tests meaningful."),
    dict(day="FRI / 19 JUNE", time="14:00", title="From prototype to production",
         speaker="Jordan Ellis", room="Studio B", track="Data",
         details="Turn a promising prototype into a small, reliable everyday service."),
]
days = list(dict.fromkeys(session["day"] for session in sessions))
```

### Step 2: Set a consistent visual style

Choose a consistent palette. A padded table cell lets borb arrange its contents and background automatically, so we can use the same style for the schedule and the session cards without working out their positions.

The text color objects use six-digit RGB values, as on websites. In `cell`, `span` determines how many neighboring columns one cell occupies; the other arguments set its background and internal spacing. Because the helper returns a TableCell rather than immediately painting it, each caller can put it into whichever table it is building. The document is created once for all four pages.

[`snippet_09_02.py`](snippet_09_02.py)

```python
INK = HexColor("15283F")
BLUE = HexColor("0A7A86")
PALE = HexColor("EAF4F4")
SOFT = HexColor("F1F4F7")
WHITE = HexColor("FFFFFF")
MUTED = HexColor("526273")


def cell(element, background=None, span=1, padding=12):
    return Table.TableCell(
        element, background_color=background, column_span=span,
        padding_top=padding, padding_bottom=padding,
        padding_left=12, padding_right=12,
    )


document = Document()
```

### Step 3: Build the at-a-glance schedule

Give attendees a quick way to find the next talk. Start with a title banner, then build one three-column table for each day, spanning all three columns for the date. A single-column page layout arranges the tables in order. Each row has a time, title and room so there is no need to read a long description just to get to the right place.

The banner has one column and three rows so the three text elements are stacked. The overview then filters the session list for each day, allocating a heading row and one row per session. The day heading spans all three columns; the following cells hold the time, title and speaker/room pair. Relative widths give the longest text the most room. Appending the complete table to the page layout places the next day's agenda directly below it.

[`snippet_09_03.py`](snippet_09_03.py)

```python
overview = Page()
document.append_page(overview)
layout = SingleColumnLayout(overview, margin_top=40, margin_bottom=40)
banner = FixedColumnWidthTable(3, 1, background_color=INK)
banner.append_layout_element(cell(Paragraph(
    "18-19 JUNE 2026  /  FICTIONAL EVENT",
    font_size=11, font="Helvetica-Bold", font_color=WHITE,
)))
banner.append_layout_element(cell(Paragraph(
    "SIGNAL", font_size=44, font="Helvetica-Bold", font_color=WHITE,
)))
banner.append_layout_element(cell(Paragraph(
    "The human side of software.", font_size=20, font_color=WHITE,
)))
layout.append_layout_element(banner.no_borders())
layout.append_layout_element(Paragraph(
    "At a glance", font_size=25, font="Helvetica-Bold", font_color=INK,
    margin_top=20, margin_bottom=6,
))
layout.append_layout_element(Paragraph(
    "Two days / Six sessions / Three rooms", font_size=12, font_color=MUTED,
))
for day in days:
    agenda = [session for session in sessions if session["day"] == day]
    table = FixedColumnWidthTable(
        len(agenda) + 1, 3, column_widths=[15, 52, 33],
    )
    table.append_layout_element(cell(Paragraph(
        day, font_size=12, font="Helvetica-Bold", font_color=WHITE,
    ), BLUE, span=3))
    for session in agenda:
        table.append_layout_element(cell(Paragraph(
            session["time"], font_size=13, font="Helvetica-Bold", font_color=BLUE,
        ), SOFT, padding=16))
        table.append_layout_element(cell(Paragraph(
            session["title"], font_size=12, font="Helvetica-Bold", font_color=INK,
        ), SOFT, padding=16))
        table.append_layout_element(cell(Paragraph(
            f'{session["speaker"]} / {session["room"]}',
            font_size=10, font_color=MUTED,
        ), SOFT, padding=16))
    layout.append_layout_element(table.no_borders())

layout.append_layout_element(Paragraph(
    "Open the session index on the next page to jump directly to a day's program.",
    font_size=12, font_color=MUTED,
))
```

### Step 4: Add navigation and detailed session pages

Put an index after the overview. Each day's heading feeds the index and the reader's navigation panel automatically. Add a smaller heading for each session in a padded card, followed by its description, speaker and track. The resource link is a visible example of where attendees could find more material.

The contents page comes after the overview and before the day-specific pages. `Heading(..., outline_level=0)` creates a top-level navigation entry; session headings at level 1 become its children. Each session is a five-row card, with its last row containing a `ChunkWithURL`: the first argument is the displayed label and the second is the destination. The linked text behaves like an ordinary layout element and opens the supplied example address in a supporting viewer. Replace the illustrative address with actual session resources for a real event.

[`snippet_09_04.py`](snippet_09_04.py)

```python
contents = TableOfContents(
    table_of_contents_title="Session index",
    table_of_contents_font_color=BLUE,
    table_of_contents_font_size=26,
)
document.append_page(contents)

for day in days:
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_top=40, margin_bottom=40)
    layout.append_layout_element(Paragraph(
        "SIGNAL  /  SESSION PROGRAM", font_size=11,
        font="Helvetica-Bold", font_color=BLUE, margin_bottom=8,
    ))
    layout.append_layout_element(Heading(
        day, outline_level=0, font_size=26, font_color=INK,
        margin_top=8, margin_bottom=16,
    ))

    for session in (s for s in sessions if s["day"] == day):
        card = FixedColumnWidthTable(5, 1, background_color=PALE, margin_bottom=16)
        card.append_layout_element(cell(Paragraph(
            f'{session["time"]}  /  {session["track"].upper()}',
            font_color=BLUE, font="Helvetica-Bold", font_size=11,
        ), padding=10))
        card.append_layout_element(cell(Heading(
            session["title"], outline_level=1, font_size=20,
            font=Standard14Fonts.get("Helvetica-Bold"), font_color=INK,
        ), padding=8))
        card.append_layout_element(cell(Paragraph(
            f'{session["speaker"]}  |  {session["room"]}',
            font_size=12, font_color=MUTED,
        ), padding=8))
        card.append_layout_element(cell(Paragraph(
            session["details"], font_size=13, font_color=INK,
        ), padding=8))
        card.append_layout_element(cell(ChunkWithURL(
            "Example session resource", "https://example.org/",
            font_color=BLUE, font_size=11,
        ), padding=8))
        layout.append_layout_element(card.no_borders())
```

### Step 5: Save and check the program

Save the entire program to one file. Check the expected number of pages, and count the six sessions before writing. If the event grows, the same pieces can be used to add more days.

The assertions deliberately describe the included two-day, six-session example; the full document has one overview, one index and two detailed pages. Appended Heading elements have already supplied the entries for the contents page. Saving once writes the whole program including its clickable index. If you increase the event length, adjust the assertions and pagination instead of assuming every day's schedule fits on one page.

[`snippet_09_05.py`](snippet_09_05.py)

```python
assert len(days) == 2 and len(sessions) == 6
assert document.get_number_of_pages() == 4
PDF.write(what=document, where_to=OUTPUT / "output.pdf")
print("Created a four-page Signal program from", len(sessions), "sessions.")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf`. The first page contains the compact schedule. On page two, click a day or its session title to jump to that day's detailed program (your PDF reader needs to support links). The headings also appear in the reader's navigation panel. Change a session in the first snippet, then run the program again.

## Take it further

Replace the session list with a CSV export from your actual schedule, add room maps, or create one program for each conference track.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
