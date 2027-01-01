# ![borb logo](../logo/borb_square_64_64.png) article 29: Welcome every new volunteer with a personalized letter

**Difficulty:** Beginner  
**Other libraries needed:** None (Python standard library only)  
**Time to complete:** 10–15 minutes  
**What you will learn:** CSV input, personalized letters, one page per record, paragraphs, batch generation

## What we are going to build

A small community workshop is welcoming new volunteers. Everyone needs a slightly different letter with their own role, start date and mentor. Reopening a word processor and typing each letter by hand takes time, and it is easy to leave someone else's details behind.

We'll turn a simple list of volunteers into a PDF with one personalized letter per page. The letters have the same appearance and wording, but each contains the correct details from the list. The team can review the combined PDF before deciding how to distribute it. Nothing is sent to anyone by this program.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Keep the supplied `volunteers.csv` beside your Python file. CSV is a simple text format for spreadsheet data: each line represents one record and commas separate its fields. Our file contains a header (`name,role,start_date,mentor`) followed by three fictional volunteers. Open it in a spreadsheet or text editor to see the records before continuing.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Read the volunteer list

Import `csv` to read the spreadsheet data, `Path` to work with file locations, and the borb classes we will use to build and save a document. `Path(__file__).resolve().parent` finds the folder containing this program, so it can locate `volunteers.csv` even if you start Python from another folder. `with ... open(...)` opens the file and closes it automatically when reading is complete. `csv.DictReader` uses the first row as the field names, so we can retrieve a volunteer's name with `volunteer['name']` later instead of remembering a column number. `list(...)` collects all three records for use in the next step.

The comma-separated file is the only input you need to change when another volunteer joins. Keep the header row because the later dictionary lookups depend on those column names.

[`snippet_29_01.py`](snippet_29_01.py)

```python
import csv
from pathlib import Path
from borb.pdf import Document, Page, PDF, Paragraph, HexColor, SingleColumnLayout

folder = Path(__file__).resolve().parent
with (folder / "volunteers.csv").open(encoding="utf-8", newline="") as source:
    volunteers = list(csv.DictReader(source))
```

### Step 2: Make one page for each volunteer

Create a `Document` to hold all the letters. The `for` loop works through the CSV records one at a time; each time around, `volunteer` is one person's details. Make a fresh `Page` and append it to the document. `SingleColumnLayout` organizes the content vertically, from top to bottom. Its four margins leave space between the writing and the outer edges of the page, without you having to decide where each item goes. The next two snippets are indented because we still want their instructions to run once for each volunteer inside this loop.

The layout is created inside the loop, so every volunteer starts with a new blank sheet. Creating the layout just once outside the loop would put the letters onto the same page.

[`snippet_29_02.py`](snippet_29_02.py)

```python
document = Document()
for volunteer in volunteers:
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_top=64, margin_bottom=56,
                                margin_left=60, margin_right=60)
```

### Step 3: Write the letterhead and personal greeting

Each `layout.append_layout_element(...)` adds something to the page in order. A `Paragraph` displays text that can wrap to fit the available space. We use `font`, `font_size` and `HexColor` (six-digit color codes, like those used on websites) to make the name of the workshop and main heading stand out. `margin_bottom` adds space after a paragraph. The `f` before the greeting string tells Python to insert the current volunteer's name in place of the expression inside braces. This means the greeting changes for each record, without rewriting the rest of the letter.

The text containing the person's name changes each time around the loop, but the welcome heading and all style settings stay the same. That's the advantage of using the record rather than copying and editing a letter for each person.

[`snippet_29_03.py`](snippet_29_03.py)

```python
    layout.append_layout_element(Paragraph(
        "CEDAR GROVE  |  COMMUNITY WORKSHOP", font="Helvetica-Bold",
        font_size=11, font_color=HexColor("326B58"), margin_bottom=12,
    ))
    layout.append_layout_element(Paragraph(
        "Welcome to the team", font="Helvetica-Bold",
        font_size=30, font_color=HexColor("163D34"), margin_bottom=20,
    ))
    layout.append_layout_element(Paragraph(
        f"Dear {volunteer['name']},", font_size=14, margin_bottom=10,
    ))
    layout.append_layout_element(Paragraph(
        "Thank you for joining our community workshop. We are delighted "
        "to have you on board and look forward to working together.",
        font_size=13, margin_bottom=20,
    ))
```

### Step 4: Add first-day details and close the letter

The first-day information comes from the current volunteer's record too. The adjacent f-strings join together to form one sentence, and borb wraps the paragraph onto additional lines if needed. `background_color` makes this important information easy to find, and `padding` keeps the wording away from the colored area's edges. Add a short instruction for arrival and a closing message. When the loop finishes this letter, Python moves on to the next CSV record and creates another page using the same design.

Try changing the first-day location in the CSV; the letter's colored information block will update when you rerun the script. Its padding is independent of the margins around the block.

[`snippet_29_04.py`](snippet_29_04.py)

```python
    layout.append_layout_element(Paragraph(
        "YOUR FIRST DAY", font="Helvetica-Bold", font_size=11,
        font_color=HexColor("326B58"), margin_bottom=4,
    ))
    layout.append_layout_element(Paragraph(
        f"You will join us as a {volunteer['role']} on "
        f"{volunteer['start_date']}. Your mentor will be {volunteer['mentor']}.",
        font_size=13,
        background_color=HexColor("E5F0E9"), padding_top=16,
        padding_bottom=16, padding_left=16, padding_right=16,
    ))
    layout.append_layout_element(Paragraph(
        "Please arrive at 10:00 and check in with your mentor at reception. "
        "We will introduce you to the space and explain your first tasks.",
        font_size=13, margin_top=16, margin_bottom=20,
    ))
    layout.append_layout_element(Paragraph("Best wishes,", font_size=13, margin_bottom=4))
    layout.append_layout_element(Paragraph(
        "The Cedar Grove team", font="Helvetica-Bold", font_size=13,
    ))
```

### Step 5: Save all the letters together

This step is no longer indented because it runs once, after all volunteers have their letters. `PDF.write` takes the document we have assembled and the destination file path. Saving inside the loop instead would keep writing an incomplete document after every volunteer, so save only once at the end. `len(volunteers)` gives the number of CSV records, and `output.name` is the filename; we print both as a simple confirmation.

Check the printed count and open the PDF to see one letter per volunteer. If you adapt the example to very long letters, inspect pagination; the sample is intentionally short enough to fit one page per record.

[`snippet_29_05.py`](snippet_29_05.py)

```python
output = folder / "output.pdf"
PDF.write(what=document, where_to=output)
print(f"Saved {len(volunteers)} letters to {output.name}")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf` and browse the three pages: Avery Chen, Morgan Patel and Riley Perez each have a welcome letter with their own role, start date and mentor. Add one fictional volunteer to `volunteers.csv` and run the script again to see an extra page appear. Review the output before using the same workflow with real records. The program writes a local file only; it does not email the letters.

## Take it further

Try changing the letter wording or adding a new field such as `arrival_time` to the CSV, then include that field in the first-day section. Use a similar loop to create personalized thank-you notes or course confirmations. For long letters, inspect the output to make sure each letter fits on a single page. Keep files containing real people's details private.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
