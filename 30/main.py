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

layout.append_layout_element(Paragraph(
    "Open a matching document at the listed page numbers. "
    "This search covers readable text only, not text in scanned images.",
    font_size=11, font_color=ink, margin_top=14))
PDF.write(what=report, where_to=folder / "output.pdf")
print("Saved output.pdf")
