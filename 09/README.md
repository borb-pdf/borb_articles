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

All names, dates, locations and links describe an invented conference. The resource URLs use example.org as placeholders; they do not represent real conference pages. The sample overview has space for two days and three sessions per day; add more pages for a larger event.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Describe the conference

Represent each talk once, keeping the date, time, title, speaker, room and short description together. Both the schedule and the detailed program will use this list, so they cannot accidentally disagree.

[`snippet_09_01.py`](snippet_09_01.py)

```python
from pathlib import Path

from borb.pdf import (
    Chunk, ChunkWithURL, Document, Heading, HexColor, Page, Paragraph,
    PDF, Shape, Standard14Fonts, TableOfContents,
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

Make a small set of helpers so each page has the same colors, spacing and type. Positions are measured from the top left of an A4 page, making the layout resemble a simple drawing.

[`snippet_09_02.py`](snippet_09_02.py)

```python
WIDTH, HEIGHT = 595, 842
INK = HexColor("15283F")
BLUE = HexColor("0A7A86")
PALE = HexColor("EAF4F4")
SOFT = HexColor("F1F4F7")
WHITE = HexColor("FFFFFF")
MUTED = HexColor("526273")

def label(page, text, x, top, size=12, color=INK, bold=False, width=510):
    Chunk(text, font="Helvetica-Bold" if bold else "Helvetica",
          font_size=size, font_color=color).paint(
        (x, HEIGHT - top - size - 4, width, size + 4), page
    )

def block(page, x, top, width, height, color):
    Shape([(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
          fill_color=color, stroke_color=None).paint(
        (x, HEIGHT - top - height, width, height), page
    )

def body(page, text, x, top, width, height, size=13):
    Paragraph(text, font_size=size, font_color=INK).paint(
        (x, HEIGHT - top - height, width, height), page
    )

def footer(page, number):
    block(page, 40, 790, 515, 2, BLUE)
    label(page, "SIGNAL / 2026     TECH CONFERENCE", 40, 805, 10, MUTED)
    label(page, f"{number:02}", 530, 805, 10, MUTED, True, 25)

document = Document()
```

### Step 3: Build the at-a-glance schedule

Give attendees a quick way to find the next talk. We start with the event identity, then group sessions by day. Each row has a time, title and room so there is no need to read a long description just to get to the right place.

[`snippet_09_03.py`](snippet_09_03.py)

```python
overview = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
document.append_page(overview)
block(overview, 0, 0, WIDTH, 195, INK)
block(overview, 40, 30, 66, 4, BLUE)
label(overview, "SIGNAL", 40, 52, 48, WHITE, True)
label(overview, "The human side of software.", 42, 116, 22, WHITE)
label(overview, "18-19 JUNE 2026  /  FICTIONAL EVENT", 42, 160, 12, WHITE, True)
label(overview, "At a glance", 40, 222, 28, INK, True)
label(overview, "Two days / Six sessions / Three rooms", 40, 262, 12, MUTED)

for index, day in enumerate(days):
    top = 295 + index * 205
    block(overview, 40, top, 515, 32, BLUE)
    label(overview, day, 52, top + 8, 12, WHITE, True)
    for row, session in enumerate(s for s in sessions if s["day"] == day):
        y = top + 38 + row * 47
        block(overview, 40, y, 515, 43, SOFT)
        label(overview, session["time"], 52, y + 13, 14, BLUE, True, 60)
        label(overview, session["title"], 126, y + 7, 13, INK, True, 348)
        label(overview, f'{session["speaker"]}  /  {session["room"]}',
              126, y + 24, 10, MUTED, width=420)

body(overview, "Open the session index on the next page to jump directly to a day's program.",
     40, 726, 515, 50, 12)
footer(overview, 1)
```

### Step 4: Add navigation and detailed session pages

Put an index after the overview. Each day's heading feeds the index and the reader's navigation panel automatically. Add a smaller heading for each session, followed by its description, speaker and track. The resource link is a visible example of where attendees could find more material.

[`snippet_09_04.py`](snippet_09_04.py)

```python
contents = TableOfContents(
    table_of_contents_title="Session index",
    table_of_contents_font_color=BLUE,
    table_of_contents_font_size=26,
)
document.append_page(contents)

for i, day in enumerate(days):
    page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
    document.append_page(page)
    block(page, 0, 0, WIDTH, 16, BLUE)
    label(page, "SIGNAL / SESSION PROGRAM", 40, 35, 11, MUTED, True)
    Heading(day, outline_level=0, font_size=26, font_color=INK).paint(
        (40, HEIGHT - 110, 515, 48), page
    )
    for row, session in enumerate(s for s in sessions if s["day"] == day):
        top = 140 + row * 194
        block(page, 40, top, 515, 175, PALE)
        block(page, 40, top, 7, 175, BLUE)
        label(page, f'{session["time"]}  /  {session["track"].upper()}',
              60, top + 15, 11, BLUE, True)
        Heading(session["title"], outline_level=1, font_size=20,
                font=Standard14Fonts.get("Helvetica-Bold"),
                font_color=INK, padding_top=1, padding_bottom=1).paint(
            (60, HEIGHT - top - 69, 485, 32), page
        )
        label(page, f'{session["speaker"]}  |  {session["room"]}',
              60, top + 72, 12, MUTED, True)
        body(page, session["details"], 60, top + 97, 470, 43)
        ChunkWithURL("Example session resource", "https://example.org/",
                     font_color=BLUE, font_size=11).paint(
            (60, HEIGHT - top - 160, 400, 18), page
        )
    footer(page, i + 3)

# Decorate the index after all headings have been collected.
block(contents, 0, 0, WIDTH, 16, BLUE)
label(contents, "SIGNAL / FIND YOUR SESSION", 40, 35, 11, MUTED, True)
body(contents, "Select a title to open its day\'s program, or browse using the navigation panel.",
     60, 390, 475, 76, 15)
footer(contents, 2)
```

### Step 5: Save and check the program

Save the entire program to one file. Check the expected number of pages, and count the six sessions before writing. If the event grows, the same pieces can be used to add more days.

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
