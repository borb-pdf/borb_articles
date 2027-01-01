from pathlib import Path
import csv

from borb.pdf import (
    Document, FixedColumnWidthTable, Heading, HexColor, Paragraph, Page, PDF,
    ProgressBar, SingleColumnLayout, Table, TableOfContents, UnorderedList,
)

HERE = Path(__file__).resolve().parent
INK = "21354C"
MUTED = "62748A"
ACCENT = "A96836"
PALE = "F4EEE5"
WHITE = "FFFFFF"

meeting_date = "Monday, 15 February 2027"
agenda = [
    ("09:00", "Consent and action register", "Chair", "5 min"),
    ("09:05", "Operating performance", "Finance", "15 min"),
    ("09:20", "Capacity proposal", "Operations", "20 min"),
    ("09:40", "Other business", "All", "10 min"),
]
measures = [
    ("Orders dispatched", 920, 1000, "orders"),
    ("On-time deliveries", 96, 95, "%"),
    ("Customer satisfaction", 89, 90, "%"),
]
costs = [
    ("Packing station", 12000),
    ("Installation", 2200),
    ("Training", 1800),
    ("Contingency", 1600),
]
requested_budget = sum(value for _, value in costs)
assert requested_budget == 17600

def paragraph(value, size=12, color=INK, bold=False, **style):
    return Paragraph(
        str(value), font_size=size, font_color=HexColor(color),
        font="Helvetica-Bold" if bold else "Helvetica", **style,
    )


def new_layout(document, margin_top=40):
    page = Page()
    document.append_page(page)
    return SingleColumnLayout(
        page, margin_left=40, margin_right=40,
        margin_top=margin_top, margin_bottom=40,
    )


def branded_header(layout, section):
    layout.append_layout_element(paragraph(
        "R I D G E W A Y   /   B O A R D", 10, INK, True,
        border_color=HexColor(INK), border_width_top=3,
        padding_top=10, margin_bottom=5,
    ))
    layout.append_layout_element(paragraph(
        section, 10, MUTED, margin_top=5, margin_bottom=15,
    ))


def section_heading(layout, title):
    layout.append_layout_element(Heading(
        title, outline_level=0, font_size=25,
        font_color=HexColor(INK), margin_top=12, margin_bottom=20,
    ))


def footer(layout, number):
    layout.append_layout_element(paragraph(
        f"FICTIONAL BOARD MATERIAL   |   {meeting_date}   |   {number}",
        9, MUTED, margin_top=24, padding_top=8,
        border_color=HexColor(ACCENT), border_width_top=1,
    ))


def table(headers, rows, widths):
    result = FixedColumnWidthTable(
        number_of_rows=len(rows) + 1, number_of_columns=len(headers),
        column_widths=widths, margin_bottom=20,
    )
    for index, row in enumerate([headers] + rows):
        for value in row:
            result.append_layout_element(Table.TableCell(
                paragraph(value, 11, WHITE if index == 0 else INK, index == 0),
                background_color=HexColor(
                    INK if index == 0 else "F0F3F4" if index % 2 else WHITE
                ),
                padding_left=9, padding_right=9, padding_top=9, padding_bottom=9,
            ))
    return result.no_borders()


def panel(lines, background=PALE, padding=8):
    """Build a full-width panel with one row per line of text."""
    result = FixedColumnWidthTable(number_of_rows=len(lines), number_of_columns=1)
    for line in lines:
        result.append_layout_element(Table.TableCell(
            line, background_color=HexColor(background),
            padding_left=16, padding_right=16, padding_top=padding, padding_bottom=padding,
        ))
    return result.no_borders()

# Create a supporting paper as a separate document, as an operations team might.
appendix = Document()
# Reserve a generous top margin for the board pack's appendix heading.
layout = new_layout(appendix, margin_top=150)
layout.append_layout_element(paragraph(
    "OPERATIONS ESTIMATE / SUPPLIER BREAKDOWN", 11, MUTED, True,
))
layout.append_layout_element(paragraph(
    "Indicative estimate for the proposed packing station.", 13,
))
layout.append_layout_element(table(
    ("Cost item", "Amount (EUR)"),
    [(item, f"{value:,}") for item, value in costs], [3, 1],
))
layout.append_layout_element(panel([
    paragraph("Total requested", 12, ACCENT, True),
    paragraph(f"EUR {requested_budget:,}", 25, INK, True),
]))
footer(layout, "A1")
estimate_file = HERE / "capacity_estimate.pdf"
PDF.write(appendix, estimate_file)

csv_file = HERE / "performance.csv"
with csv_file.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["measure", "actual", "target", "unit"])
    writer.writerows(measures)

pack = Document()
cover = new_layout(pack)
cover.append_layout_element(panel([
    paragraph("R I D G E W A Y   L O G I S T I C S", 12, WHITE, True),
    Paragraph("February", font_size=34, font="Times-Roman", font_color=HexColor(WHITE)),
    Paragraph("Board meeting pack", font_size=43, font="Times-Roman",
              font_color=HexColor(WHITE)),
    paragraph(meeting_date, 16, "C5D3DF"),
    paragraph("Board discussion copy  /  Fictional example", 11, "C5D3DF"),
], background=INK, padding=16))

cover.append_layout_element(paragraph(
    "Decision at a glance", 22, INK, True, margin_top=32, margin_bottom=15,
))
cover.append_layout_element(panel([
    paragraph("CAPACITY PROPOSAL", 10, ACCENT, True),
    paragraph(f"EUR {requested_budget:,}", 28, INK, True),
    paragraph("Requested investment in one additional packing station.", 12),
]))
cover.append_layout_element(paragraph(
    "What to read before the meeting", 17, INK, True, margin_top=28, margin_bottom=12,
))
reading_list = UnorderedList()
for item in [
    "Agenda and open actions",
    "Operating performance against targets",
    "Capacity proposal and supporting cost estimate",
]:
    reading_list.append_layout_element(paragraph(item, 13, padding_top=5, padding_bottom=5))
cover.append_layout_element(reading_list)
cover.append_layout_element(paragraph(
    "Turn the page for a clickable contents list.", 10, MUTED,
    margin_top=24, border_color=HexColor(ACCENT), border_width_top=1, padding_top=8,
))

contents = TableOfContents(
    table_of_contents_title="Meeting contents",
    table_of_contents_font_size=16,
    table_of_contents_font_color=HexColor(INK),
)
pack.append_page(contents)

layout = new_layout(pack)
branded_header(layout, "MEETING AGENDA")
section_heading(layout, "Meeting agenda")
layout.append_layout_element(table(
    ("Time", "Topic", "Owner", "Duration"), agenda, [1, 4, 2, 1],
))
layout.append_layout_element(paragraph(
    "Open action register", 18, INK, True, margin_top=22,
))
for action, owner, due in [
    ("Confirm inventory count", "Operations", "19 Feb"),
    ("Prepare training schedule", "People team", "26 Feb"),
]:
    layout.append_layout_element(panel([
        paragraph(action, 14, INK, True),
        paragraph(f"Owner: {owner}  |  Due: {due}", 11, MUTED),
    ]))
footer(layout, "03")

layout = new_layout(pack)
branded_header(layout, "PERFORMANCE SUMMARY")
section_heading(layout, "Operating performance")
for label, actual, target, unit in measures:
    status_color = "36786E" if actual >= target else ACCENT
    # The progress bar fills to the target, even when actual results exceed it.
    card = FixedColumnWidthTable(
        number_of_rows=3, number_of_columns=2, column_widths=[3, 2],
        margin_bottom=18,
    )
    for element, span in [
        (paragraph(label, 14, INK, True), 2),
        (paragraph(f"{actual} {unit}", 24, INK, True), 1),
        (ProgressBar(
            value=min(actual, target), max_value=target, size=(178, 13),
            stroke_color=HexColor(status_color), fill_color=HexColor("DFE5E7"),
        ), 1),
        (paragraph(f"Target: {target} {unit}", 11, MUTED), 1),
        (paragraph("Target met" if actual >= target else "Below target",
                   10, status_color, True), 1),
    ]:
        card.append_layout_element(Table.TableCell(
            element, column_span=span, background_color=HexColor("F0F3F4"),
            padding_top=8, padding_bottom=8, padding_left=14, padding_right=14,
        ))
    layout.append_layout_element(card.no_borders())
layout.append_layout_element(paragraph(
    "The raw numbers are attached as performance.csv, so they can be checked.",
    11, MUTED,
))
footer(layout, "04")

layout = new_layout(pack)
branded_header(layout, "DECISION PAPER")
section_heading(layout, "Capacity proposal")
layout.append_layout_element(paragraph("Why now?", 18, INK, True))
layout.append_layout_element(paragraph(
    "The dispatch team is operating below its monthly volume target. "
    "A second packing station would let two teams prepare orders in parallel.",
    13,
))
layout.append_layout_element(panel([
    paragraph("PROPOSED SPENDING LIMIT", 10, ACCENT, True),
    paragraph(f"EUR {requested_budget:,}", 30, INK, True),
    paragraph("Includes equipment, installation, training and contingency.", 11),
]))
layout.append_layout_element(paragraph(
    "Requested decision", 18, INK, True, margin_top=26,
))
layout.append_layout_element(paragraph(
    "Approve the spending limit in principle, subject to a final "
    "supplier quotation and the usual purchasing review.", 13,
))
layout.append_layout_element(paragraph(
    "Supporting cost estimate follows.", 12, MUTED, True,
))
footer(layout, "05")

# Read the original supporting paper and add its pages to the pack.
supporting_document = PDF.read(estimate_file)
assert supporting_document is not None
pack.append_document(supporting_document)
last_page = pack.get_page(pack.get_number_of_pages() - 1)
# Use the top margin reserved in the original paper for the new heading.
appendix_heading = SingleColumnLayout(
    last_page, margin_left=40, margin_right=40, margin_top=40, margin_bottom=40,
)
branded_header(appendix_heading, "APPENDIX")
section_heading(appendix_heading, "Appendix: cost estimate")

pack.append_file(estimate_file.name, estimate_file.read_bytes())
pack.append_file(csv_file.name, csv_file.read_bytes())
contents.refresh(pack)
PDF.write(pack, HERE / "output.pdf")
assert pack.get_number_of_pages() == 6
