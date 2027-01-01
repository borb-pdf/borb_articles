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
