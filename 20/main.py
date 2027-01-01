from pathlib import Path
from dataclasses import dataclass
import csv
import subprocess
from tempfile import TemporaryDirectory
from PIL import Image as PILImage
from borb.pdf import (
    Chunk, Document, FixedColumnWidthTable, GetText, HexColor, Image,
    Page, Paragraph, PDF, Pipeline, SingleColumnLayout, Source, Table,
)

folder = Path(__file__).resolve().parent
reference_dir = folder / "reference"
candidate_dir = folder / "candidate"
reference_dir.mkdir(exist_ok=True)
candidate_dir.mkdir(exist_ok=True)

# This modest, fully synthetic corpus represents three document layouts.
@dataclass(frozen=True)
class Case:
    slug: str
    title: str
    detail: str
    value: str


cases = [
    Case("statement", "Service statement", "Reference ST-1002", "EUR 1,250.00"),
    Case("delivery", "Delivery note", "Reference DN-1003", "24 units"),
    Case("certificate", "Training certificate", "Reference TR-1004", "Completed"),
]

navy = HexColor("233C46")
teal = HexColor("197C80")
paper = HexColor("F0F6F5")
white = HexColor("FFFFFF")
muted = HexColor("526871")


def create_example(case, path, shift=0, value=None):
    document = Document()
    page = Page(width_in_points=390, height_in_points=265)
    document.append_page(page)
    layout = SingleColumnLayout(
        page, margin_left=20, margin_right=20, margin_top=16, margin_bottom=14,
    )
    header = FixedColumnWidthTable(2, 1, background_color=navy)
    header.append_layout_element(Chunk("OPERATIONS / SAMPLE", font_size=10,
                                       font="Helvetica-Bold", font_color=white))
    header.append_layout_element(Chunk(case.title, font="Helvetica-Bold",
                                       font_size=24, font_color=white))
    layout.append_layout_element(header.no_borders().set_padding_on_all_cells(8, 12, 12, 8))
    layout.append_layout_element(Chunk(case.detail, font_size=11, font_color=muted))

    # Increased left padding simulates a layout regression.
    value_panel = FixedColumnWidthTable(2, 1, padding_left=shift)
    value_panel.append_layout_element(Table.TableCell(
        Chunk("RECORDED VALUE", font="Helvetica-Bold", font_size=10, font_color=muted),
        background_color=paper,
    ))
    value_panel.append_layout_element(Table.TableCell(
        Chunk(value if value is not None else case.value,
              font="Helvetica-Bold", font_size=27, font_color=teal),
        background_color=paper,
    ))
    layout.append_layout_element(value_panel.no_borders().set_padding_on_all_cells(8, 12, 12, 8))
    layout.append_layout_element(Chunk("Synthetic quality check", font_size=9, font_color=muted))
    PDF.write(what=document, where_to=path)


for case in cases:
    create_example(case, reference_dir / f"{case.slug}.pdf")
    # Emulate two bugs in the candidate version, not in the reference.
    create_example(
        case, candidate_dir / f"{case.slug}.pdf",
        shift=36 if case.slug == "delivery" else 0,
        value="Incomplete" if case.slug == "certificate" else None,
    )

def extracted_text(path):
    document = PDF.read(path)
    if document is None:
        raise ValueError(f"Cannot open {path}")
    pages = Pipeline([Source(), GetText()]).process(document)
    return [" ".join(value.split()) for value in pages.values()]


def render(path):
    with TemporaryDirectory() as temp:
        target = Path(temp) / "page-%04d.png"
        subprocess.run([
            "gs", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-dQUIET",
            "-sDEVICE=png16m", "-r72",
            "-dTextAlphaBits=4", "-dGraphicsAlphaBits=4",
            f"-sOutputFile={target}", str(path.resolve()),
        ], check=True)
        images = sorted(Path(temp).glob("page-*.png"))
        if len(images) != 1:
            raise ValueError("This small example expects one page per file.")
        with PILImage.open(images[0]) as image:
            return image.convert("RGB")


def compare_pixels(first, second):
    if (first.width, first.height) != (second.width, second.height):
        return 100.0
    before, after = first.tobytes(), second.tobytes()
    changed = sum(
        before[i:i + 3] != after[i:i + 3]
        for i in range(0, len(before), 3)
    )
    return changed / (first.width * first.height) * 100


results = []
pictures = {}
for case in cases:
    reference_path = reference_dir / f"{case.slug}.pdf"
    candidate_path = candidate_dir / f"{case.slug}.pdf"
    reference_text = extracted_text(reference_path)
    candidate_text = extracted_text(candidate_path)
    before, after = render(reference_path), render(candidate_path)
    difference = compare_pixels(before, after)
    results.append({
        "case": case.slug,
        "text_ok": reference_text == candidate_text,
        "pixel_change": difference,
        "visual_ok": difference == 0,
    })
    pictures[case.slug] = (before, after)

# Ensure our testing example can recognise the deliberately introduced bugs.
assert [(r["text_ok"], r["visual_ok"]) for r in results] == [
    (True, True), (True, False), (False, False)
], results

report = Document()
page = Page()
report.append_page(page)
layout = SingleColumnLayout(
    page, margin_top=36, margin_bottom=36, margin_left=42, margin_right=42,
)
green = HexColor("18765D")
orange = HexColor("AD4B33")

header = FixedColumnWidthTable(3, 1, background_color=navy,
                               padding_left=16, padding_right=16,
                               padding_top=10, padding_bottom=10)
header.append_layout_element(Chunk("DOCUMENT QA  /  REGRESSION CHECK",
                                    font_size=11, font="Helvetica-Bold", font_color=white))
header.append_layout_element(Chunk("Did the documents change?",
                                    font_size=29, font="Helvetica-Bold", font_color=white))
header.append_layout_element(Chunk("Examples generated from a fixed, synthetic test collection",
                                    font_size=11, font_color=white))
layout.append_layout_element(header.no_borders().set_padding_on_all_cells(4, 0, 0, 4))

summary = FixedColumnWidthTable(2, 3, background_color=paper)
for number in (len(results), sum(r["text_ok"] for r in results),
               sum(r["visual_ok"] for r in results)):
    summary.append_layout_element(Chunk(str(number), font="Helvetica-Bold",
                                         font_size=32, font_color=teal))
for label in ("TEST CASES", "TEXT PASSES", "VISUAL PASSES"):
    summary.append_layout_element(Chunk(label, font="Helvetica-Bold",
                                         font_size=10, font_color=muted))
layout.append_layout_element(summary.no_borders().set_padding_on_all_cells(6, 14, 14, 6))

checks = FixedColumnWidthTable(1 + len(results), 4, column_widths=[39, 20, 20, 21])
for label in ("CASE", "TEXT", "LOOK", "PIXELS"):
    checks.append_layout_element(Table.TableCell(
        Chunk(label, font="Helvetica-Bold", font_size=10, font_color=white),
        background_color=navy,
    ))
for index, result in enumerate(results):
    background = paper if index % 2 == 0 else white
    checks.append_layout_element(Table.TableCell(
        Chunk(result["case"].capitalize(), font="Helvetica-Bold",
              font_size=12, font_color=navy), background_color=background,
    ))
    for ok in (result["text_ok"], result["visual_ok"]):
        checks.append_layout_element(Table.TableCell(
            Chunk("PASS" if ok else "FAIL", font="Helvetica-Bold",
                  font_size=11, font_color=green if ok else orange),
            background_color=background,
        ))
    checks.append_layout_element(Table.TableCell(
        Chunk(f'{result["pixel_change"]:.2f}%', font_size=12, font_color=navy),
        background_color=background,
    ))
layout.append_layout_element(checks.no_borders().set_padding_on_all_cells(9, 10, 10, 9))

# The delivery note demonstrates why text checks alone are not sufficient.
layout.append_layout_element(
    Chunk("Spot the layout regression", font="Helvetica-Bold", font_size=21, font_color=navy)
)
comparison = FixedColumnWidthTable(2, 2)
for label, color in (("APPROVED", muted), ("CANDIDATE", orange)):
    comparison.append_layout_element(Chunk(label, font="Helvetica-Bold",
                                            font_size=10, font_color=color))

before, after = pictures["delivery"]
for picture in (before, after):
    comparison.append_layout_element(Image(
        picture, size=(240, 163), border_color=HexColor("C7D3D3"),
        border_width_top=1, border_width_bottom=1,
        border_width_left=1, border_width_right=1,
    ))
layout.append_layout_element(comparison.no_borders().set_padding_on_all_cells(5, 6, 6, 5))

layout.append_layout_element(Paragraph(
    "Both delivery notes contain identical words, but the second layout "
    "shifts the recorded-value panel to the right. A separate visual check "
    "captures that change. The certificate also changes a meaningful word.",
    font_color=navy, font_size=12, margin_top=8,
))

layout.append_layout_element(Paragraph(
    "TEST SCOPE  /  Exact comparisons using the same rendering settings.",
    font_color=muted, font_size=10, margin_top=12,
))

csv_path = folder / "test-results.csv"
with csv_path.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(results[0]))
    writer.writeheader()
    writer.writerows(results)

report.append_file(csv_path.name, csv_path.read_bytes())
PDF.write(what=report, where_to=folder / "output.pdf")
print("Detected the intended text and layout regressions.")
print(f"Results saved in {csv_path.name} and output.pdf")
