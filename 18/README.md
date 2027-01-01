# ![borb logo](../logo/borb_square_64_64.png) article 18: The branding compliance report

**Difficulty:** Intermediate  
**Other libraries needed:** None (Python standard library only)  
**Time to complete:** 35–45 minutes  
**What you will learn:** text extraction, font checks, colour checks, style guides, automated quality review, CSV export

## What we are going to build

A company has written a set of design rules, but customer-facing documents are produced by several teams. A changed font, an off-brand accent colour or text that has become too small can easily go unnoticed. Instead of asking a designer to open every file, we can check the printed text against a simple set of brand rules.

We will create four sample customer documents for the fictional Northline company, including three deliberate mistakes, read back their text styles, and turn the findings into a clear review sheet for the design team. The report also includes a machine-readable list of the issues, ready for a spreadsheet or follow-up workflow.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

This deliberately simple checker assumes the first line is the heading and all subsequent lines are body text. It checks the font name, effective size and colour of visible text. The same rules do not automatically apply to arbitrary PDFs, logos, diagrams, photographs or complex layouts.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Turn the style guide into rules

We record which font, size and colour should be used for headings and body text. The four fictional documents include a correct example and one mistake in each of the other files, so we have known results to compare against.

[`snippet_18_01.py`](snippet_18_01.py)

```python
from pathlib import Path
import csv
from borb.pdf import (
    Chunk, Document, FixedColumnWidthTable, HexColor, Page, Paragraph, PDF,
    SingleColumnLayout, Table,
)
from borb.pdf import Pipeline, Sink, Source
from borb.pdf.toolkit.source.event.text_event import TextEvent

folder = Path(__file__).resolve().parent
sample_dir = folder / "sample_documents"
sample_dir.mkdir(exist_ok=True)

# The fictional Northline company has a deliberately simple style guide.
brand = {
    "heading": ("Helvetica-Bold", 24, "174E67"),
    "body": ("Helvetica", 12, "303B44"),
}
samples = [
    ("01-welcome.pdf", "Welcome to Northline", brand["heading"], brand["body"]),
    ("02-services.pdf", "Our services", ("Helvetica-Bold", 24, "BD493B"), brand["body"]),
    ("03-pricing.pdf", "Pricing notes", brand["heading"], ("Helvetica", 10, "303B44")),
    ("04-support.pdf", "Support guide", ("Times-Bold", 24, "174E67"), brand["body"]),
]
```

### Step 2: Generate a small collection of customer documents

Each document uses the same three-line template, but can have different heading or body styles. A single-column layout automatically places the lines in order. We save the files separately to reproduce what happens when documents come from different teams.

[`snippet_18_02.py`](snippet_18_02.py)

```python
def write_sample(filename, headline, heading_style, body_style):
    document = Document()
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page)
    for value, style in [
        (headline, heading_style),
        ("Practical information for Northline customers.", body_style),
        ("Contact your team for additional details.", body_style),
    ]:
        font, size, color = style
        layout.append_layout_element(
            Chunk(value, font=font, font_size=size, font_color=HexColor(color))
        )
    PDF.write(what=document, where_to=sample_dir / filename)


for sample in samples:
    write_sample(*sample)
```

### Step 3: Read the actual text appearance and find differences

Rather than checking the input dictionaries, we open the saved documents and ask borb to collect their printed text. For each line, we keep its font, size, colour and position. The highest line identifies the heading in this particular template; the remaining lines use the body rules. Repeated problems are grouped so they appear only once in the report. For colour, we allow a difference of up to two levels in each red, green and blue value because saving a PDF can introduce tiny rounding differences.

[`snippet_18_03.py`](snippet_18_03.py)

```python
class TextStyles(Sink):
    """Collect the appearance of each printed line."""

    def __init__(self):
        super().__init__()
        self.lines = []

    def process(self, event):
        if not isinstance(event, TextEvent) or not event.get_text().strip():
            return
        color = event.get_font_color()
        if color is None:
            return

        self.lines.append({
            "text": event.get_text(),
            "top": event.get_y(),
            "font": str(event.get_font().get("BaseFont", "")),
            "size": round(event.get_font_size()),
            "color": color.to_rgb_color().to_hex_str().lstrip("#").upper(),
        })

    def get_output(self):
        return self.lines


findings = []
for filename, *_ in samples:
    document = PDF.read(sample_dir / filename)
    if document is None:
        raise ValueError(f"Cannot open {filename}")
    lines = Pipeline([Source(), TextStyles()]).process(document)
    if not lines:
        raise ValueError(f"No text found in {filename}")

    # In Northline's template, the uppermost printed line is the heading.
    heading_top = max(line["top"] for line in lines)
    issues = set()
    for line in lines:
        role = "heading" if line["top"] > heading_top - 4 else "body"
        for key, expected in zip(("font", "size", "color"), brand[role]):
            # PDF colour channels can be rounded by one or two RGB levels.
            if key == "color":
                difference = max(
                    abs(int(line[key][i:i+2], 16) - int(expected[i:i+2], 16))
                    for i in (0, 2, 4)
                )
                matches = difference <= 2
            else:
                matches = line[key] == expected
            if not matches:
                issues.add(f"{role.title()} {key}: {line[key]} (expected {expected})")
    findings.append((filename, sorted(issues)))
```

### Step 4: Make the review easy to scan

The summary begins with three large numbers: how many documents were checked, how many passed, and how many need human review. Two tables organize the header and the summary. Their background colours, padding and column widths create the design without having to pick positions for individual items.

[`snippet_18_04.py`](snippet_18_04.py)

```python
report = Document()
page = Page()
report.append_page(page)
layout = SingleColumnLayout(
    page, margin_top=40, margin_bottom=40, margin_left=42, margin_right=42,
)

ink = HexColor("233C46")
muted = HexColor("526871")
teal = HexColor("174E67")
paper = HexColor("F0F6F7")
white = HexColor("FFFFFF")
green = HexColor("1E7860")
orange = HexColor("AB492D")

header = FixedColumnWidthTable(3, 1, background_color=teal, padding_left=18,
                              padding_right=18, padding_top=14, padding_bottom=14)
header.append_layout_element(Chunk("NORTHLINE  /  DESIGN OPERATIONS",
                                    font="Helvetica-Bold", font_size=11,
                                    font_color=HexColor("C6E2E9")))
header.append_layout_element(Chunk("Brand health check", font="Helvetica-Bold",
                                    font_size=32, font_color=white))
header.append_layout_element(Chunk("A four-document sample audit", font_color=white))
layout.append_layout_element(header.no_borders().set_padding_on_all_cells(4, 0, 0, 4))

passed = sum(not issues for _, issues in findings)
summary = FixedColumnWidthTable(2, 3, background_color=paper, padding_top=8,
                               padding_bottom=8)
for number in (len(findings), passed, len(findings) - passed):
    summary.append_layout_element(
        Chunk(str(number), font="Helvetica-Bold", font_size=34, font_color=teal)
    )
for label in ("FILES CHECKED", "ON BRAND", "NEED REVIEW"):
    summary.append_layout_element(
        Chunk(label, font="Helvetica-Bold", font_size=10, font_color=muted)
    )
layout.append_layout_element(summary.no_borders().set_padding_on_all_cells(6, 16, 16, 6))
```

### Step 5: Explain what a designer needs to fix

For each document, show its status and the differences between the observed and expected values. A three-column table aligns the file names, statuses and findings; wrapping text expands the rows when necessary. A second table lists approved styles using their actual font and colour. We explicitly state that other types of visual content have not been checked.

[`snippet_18_05.py`](snippet_18_05.py)

```python
layout.append_layout_element(
    Chunk("What needs fixing?", font="Helvetica-Bold", font_size=21, font_color=ink)
)
review = FixedColumnWidthTable(1 + len(findings), 3, column_widths=[34, 18, 48])
for label in ("DOCUMENT", "STATUS", "FINDING"):
    review.append_layout_element(Table.TableCell(
        Chunk(label, font="Helvetica-Bold", font_size=10, font_color=white),
        background_color=teal,
    ))
for index, (filename, issues) in enumerate(findings):
    background = paper if index % 2 == 0 else white
    status_color = orange if issues else green
    review.append_layout_element(Table.TableCell(
        Chunk(filename, font="Helvetica-Bold", font_size=11, font_color=ink),
        background_color=background,
    ))
    review.append_layout_element(Table.TableCell(
        Chunk("REVIEW" if issues else "PASS", font="Helvetica-Bold",
              font_size=10, font_color=status_color),
        background_color=background,
    ))
    review.append_layout_element(Table.TableCell(
        Paragraph("; ".join(issues) if issues else "All checked text matches.",
                  font_size=11, font_color=muted),
        background_color=background,
    ))
layout.append_layout_element(review.no_borders().set_padding_on_all_cells(15, 10, 10, 15))

layout.append_layout_element(
    Chunk("Approved styles", font="Helvetica-Bold", font_size=18, font_color=ink)
)
styles = FixedColumnWidthTable(2, 2, background_color=paper)
for role in brand:
    styles.append_layout_element(Chunk(role.upper(), font="Helvetica-Bold",
                                       font_size=10, font_color=muted))
for font, size, color in brand.values():
    styles.append_layout_element(Paragraph(f"{font} {size} / #{color}",
                                           font=font, font_size=12,
                                           font_color=HexColor(color)))
layout.append_layout_element(styles.no_borders().set_padding_on_all_cells(10, 14, 14, 10))
layout.append_layout_element(Paragraph(
    "Scope: checks printed text in the known company template. "
    "Photographs, diagrams and logos are outside this review.",
    font_size=10, font_color=muted,
))
```

### Step 6: Export the findings and verify the checks

Write the issue list to a CSV and attach it to the report. The final assertion checks that the program found exactly the three mistakes we introduced, including the correct document that should pass.

[`snippet_18_06.py`](snippet_18_06.py)

```python
with (folder / "findings.csv").open("w", newline="", encoding="utf-8") as handle:
    writer = csv.writer(handle)
    writer.writerow(["filename", "result", "issues"])
    for filename, issues in findings:
        writer.writerow([filename, "review" if issues else "pass", "; ".join(issues)])

report.append_file("findings.csv", (folder / "findings.csv").read_bytes())
PDF.write(what=report, where_to=folder / "output.pdf")

# Three controlled examples each violate a different rule.
assert [len(issues) for _, issues in findings] == [0, 1, 1, 1], findings
print(f"Reviewed {len(findings)} files: {passed} passed.")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open output.pdf to see the review summary for the four sample files. The first file should pass, while the other three should show a heading colour, a body size and a heading font problem respectively. The same findings appear in findings.csv, attached to the report and saved separately. The sample_documents directory is regenerated on every run.

## Take it further

Try adding a rule for a footer or a legal disclaimer. A larger deployment could compare known document templates against their own different style rules and create a report every time a template is updated.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
