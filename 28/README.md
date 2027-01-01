# ![borb logo](../logo/borb_square_64_64.png) article 28: Assemble a meeting handout from existing PDFs

**Difficulty:** Beginner  
**Other libraries needed:** None (Python standard library only)  
**Time to complete:** 10–15 minutes  
**What you will learn:** read PDFs, merge PDF pages, file paths, cover page, page order

## What we are going to build

A project manager needs to share an agenda, a progress report and a list of decisions before a weekly meeting. Sending three separate documents makes it easy for participants to miss a file or open them in the wrong order.

We'll use Python and borb to assemble the files into one PDF, add a clear cover page and check that all the pages are present. The supplied meeting documents are fictional. You can replace them with your own simple PDFs later.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

The article includes the three sample files in [`inputs`](inputs): [`agenda.pdf`](inputs/agenda.pdf) (one page), [`progress.pdf`](inputs/progress.pdf) (two pages) and [`decisions.pdf`](inputs/decisions.pdf) (one page). They were created specifically for this demonstration, using fictional meeting details. You can optionally recreate them by running `python generate_inputs.py`. Normally you only need to run `main.py`.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Pick the files and their order

`from pathlib import Path` gives us Python's built-in tool for working with file and folder names. The second import brings in the borb classes we will use to create, read and save PDFs.

`__file__` is the path of the Python script; `resolve()` produces its complete path and `.parent` selects the folder containing it. We store that folder in `HERE` so we can find the sample files even when we launch Python from a different directory. Each pair of values in `sections` holds a filename and a more readable title. This list also decides the final document order: agenda first, progress report second and decisions last.

The three sample filenames refer to the included input files. Try switching two items in the list to see that both the cover list and the appended page order change together.

[`snippet_28_01.py`](snippet_28_01.py)

```python
from pathlib import Path
from borb.pdf import Document, HexColor, Page, Paragraph, PDF, SingleColumnLayout

HERE = Path(__file__).resolve().parent
sections = [
    ("agenda.pdf", "Meeting agenda"),
    ("progress.pdf", "Project progress"),
    ("decisions.pdf", "Decisions to make"),
]
```

### Step 2: Create a cover page

A `Document` is borb's in-memory representation of a PDF, which can contain several pages. `Page()` creates one blank page, and `append_page()` adds it to the document.

`SingleColumnLayout` places items from top to bottom on that page, leaving the requested top and bottom margins (empty space between the page edge and its content). With `append_layout_element()`, we add one `Paragraph` at a time: a project name, the main title, the date and a heading. `font_size` controls text size, `Helvetica-Bold` emphasizes important words, and `HexColor` converts a six-digit RGB color code into a color borb can use. The bottom margins create space between paragraphs.

Then `enumerate(sections, start=1)` gives us a running number for each pair in the list. Inside the loop, Python's `f"{number:02d}   {title}"` creates a label such as `01   Meeting agenda`; `02d` means at least two digits, with a leading zero if needed. The pale background and inner spacing (`padding`) turn each label into a readable list entry. Borb handles the positioning, so there are no page coordinates to calculate.

We only build one cover; the original documents do not need to be reconstructed or restyled. Their existing pages will be added next.

[`snippet_28_02.py`](snippet_28_02.py)

```python
handout = Document()
cover = Page()
handout.append_page(cover)
layout = SingleColumnLayout(cover, margin_top=65, margin_bottom=50)
navy = HexColor("17344B")

layout.append_layout_element(Paragraph(
    "NORTHSTAR STUDIO   /   PROJECT MEETING", font="Helvetica-Bold",
    font_size=11, font_color=HexColor("187A7B"), margin_bottom=16,
))
layout.append_layout_element(Paragraph(
    "Weekly meeting handout", font="Helvetica-Bold", font_size=30,
    font_color=navy, margin_bottom=12,
))
layout.append_layout_element(Paragraph(
    "Meeting date: 12 January 2027", font_size=14, margin_bottom=20,
))
layout.append_layout_element(Paragraph(
    "In this handout", font="Helvetica-Bold", font_size=18, font_color=navy,
))
for number, (filename, title) in enumerate(sections, start=1):
    layout.append_layout_element(Paragraph(
        f"{number:02d}   {title}", font_size=15, font_color=navy,
        background_color=HexColor("EAF3F3"), padding_top=12, padding_bottom=12,
        padding_left=12, padding_right=12, margin_bottom=6,
    ))
```

### Step 3: Append every page from every input PDF

`PDF.read()` opens a PDF from the `inputs` subfolder and returns a borb document. The `/` operator joins parts of a file path; for the first iteration, this is the path to `inputs/agenda.pdf`. If the file cannot be opened, `PDF.read()` may return `None`; the `if` statement stops the script with a helpful filename rather than trying to work with a missing document.

We use `get_number_of_pages()` to find out how many pages that PDF contains. `range(count)` gives us their indexes, beginning at zero; `get_page(index)` retrieves each page. `append_page()` places those pages at the end of our new document. This inner loop is important because the progress report has two pages. Appending just its first page would lose part of the report. The outer loop follows the original list, so all source pages appear in the intended order. We also increase `expected_pages` by the number of pages just added, so we know the final page count.

The page count is accumulated rather than guessed. The cover counts as one page, and the input PDFs contribute all their pages, so the included example ends up with five.

[`snippet_28_03.py`](snippet_28_03.py)

```python
expected_pages = 1  # the cover is already present
for filename, title in sections:
    source = PDF.read(HERE / "inputs" / filename)
    if source is None:
        raise ValueError(f"Could not open {filename}")
    count = source.get_number_of_pages()
    for index in range(count):
        handout.append_page(source.get_page(index))
    expected_pages += count
```

### Step 4: Save and check the combined PDF

So far, the new document lives in memory. `PDF.write()` turns it into a file called `output.pdf` next to the script. It does not overwrite the original input PDFs, since those have different file paths.

Open the saved file again with `PDF.read()` and use two assertions (checks that stop the program if their conditions are false): the first makes sure the file is readable, and the second compares its number of pages with the count we calculated. Finally, `print()` reports where the handout was saved and how many pages it contains.

The check deliberately reopens the written file, rather than only testing the document in memory. That verifies the saved file can be read and that the number of pages survived writing.

[`snippet_28_04.py`](snippet_28_04.py)

```python
output = HERE / "output.pdf"
PDF.write(what=handout, where_to=output)

saved = PDF.read(output)
assert saved is not None
assert saved.get_number_of_pages() == expected_pages
print(f"Saved {expected_pages} pages to {output.name}")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

The terminal should say `Saved 5 pages to output.pdf`. Open the output and check the order: the cover, **Meeting agenda**, **Project progress**, **Remaining work**, then **Decisions to make**. This verifies that both pages of the progress report were preserved.

Try changing the order of the pairs in `sections` and rerun the program: both the cover list and the appended page order change together. Running the program again replaces only `output.pdf`; your three inputs stay intact.

## Take it further

Replace the fictional source PDFs and their titles with your own simple meeting documents. Update the cover date and list as needed. This example combines the visible pages; document-level features such as attachments, bookmarks and interactive forms are outside its scope.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
