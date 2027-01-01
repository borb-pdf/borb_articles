audit = Document()
page = Page()
audit.append_page(page)
layout = SingleColumnLayout(page, margin_top=42, margin_bottom=42,
                            margin_left=48, margin_right=48)
layout.append_layout_element(Paragraph("FIELDNOTES / ENGINEERING",
    font_size=10, font="Helvetica-Bold", font_color=TEAL, margin_bottom=6))
layout.append_layout_element(Paragraph("Less work, same document", font_size=29,
    font="Helvetica-Bold", font_color=INK, margin_top=6, margin_bottom=6))
layout.append_layout_element(Paragraph(
    "A measured experiment in repeated report generation", font_size=11,
    font_color=MUTED, margin_bottom=18))

metrics = FixedColumnWidthTable(2, 3, margin_bottom=24)
for label in ("PAGES CHECKED", "OUTPUT", "TIME CHANGE"):
    metrics.append_layout_element(Table.TableCell(Paragraph(label, font_size=9,
        font="Helvetica-Bold", font_color=MUTED), background_color=PALE,
        padding_left=10, padding_top=7, padding_bottom=7, border_color=WHITE))
for value in (str(PAGES), "IDENTICAL",
              f"{abs(change):.1f}% {'less' if change >= 0 else 'more'}"):
    metrics.append_layout_element(Table.TableCell(Paragraph(value, font_size=19,
        font="Helvetica-Bold", font_color=INK), background_color=PALE,
        padding_left=10, padding_top=7, padding_bottom=7, border_color=WHITE))
layout.append_layout_element(metrics)

layout.append_layout_element(Paragraph("Median generation time", font_size=18,
    font="Helvetica-Bold", font_color=INK, margin_bottom=7))
layout.append_layout_element(Paragraph("Seconds, including writing each complete report",
    font_size=11, font_color=MUTED, margin_bottom=12))

maximum = max(before, after)
comparison = FixedColumnWidthTable(4, 2, column_widths=[80, 20], margin_bottom=24)
for label, seconds, color in [
    ("Fresh chart and paragraphs each page", before, MUTED),
    ("Reuse the chart and repeated paragraphs", after, TEAL),
]:
    comparison.append_layout_element(Table.TableCell(Paragraph(label, font_size=12,
        font="Helvetica-Bold", font_color=INK), column_span=2))
    comparison.append_layout_element(ProgressBar(value=round(seconds/maximum*1000),
        max_value=1000, size=(380, 28), stroke_color=color, fill_color=PALE))
    comparison.append_layout_element(Paragraph(f"{seconds:.3f}s", font_size=12,
        font="Helvetica-Bold", font_color=INK))
layout.append_layout_element(comparison.no_borders().set_padding_on_all_cells(5, 4, 4, 5))

layout.append_layout_element(Paragraph("The three paired runs", font_size=18,
    font="Helvetica-Bold", font_color=INK, margin_bottom=8))
timings = FixedColumnWidthTable(4, 3, margin_bottom=22)
for label in ("RUN", "FRESH (s)", "REUSED (s)"):
    timings.append_layout_element(Paragraph(label, font_size=10, font="Helvetica-Bold",
                                            font_color=MUTED))
for i, (a, b) in enumerate(zip(baseline, optimized), 1):
    for value in (str(i), f"{a:.3f}", f"{b:.3f}"):
        timings.append_layout_element(Paragraph(value, font_size=12, font_color=INK))
layout.append_layout_element(timings.no_borders().striped(WHITE, PALE)
                             .set_padding_on_all_cells(6, 8, 8, 6))

validation = FixedColumnWidthTable(2, 1, background_color=PALE, margin_bottom=12)
validation.append_layout_element(Paragraph("VALIDATION", font_size=10,
    font="Helvetica-Bold", font_color=TEAL))
validation.append_layout_element(Paragraph(
    "Every page in every paired run was compared at 144 DPI. Both the rendered "
    "images and extracted text matched exactly. Results reflect this computer "
    "and workload; measure your own documents before adopting the change.",
    font_size=12, font_color=INK))
layout.append_layout_element(validation.no_borders().set_padding_on_all_cells(8, 12, 12, 8))
layout.append_layout_element(Paragraph(
    f"{len(rows)} fictional records  /  3 paired runs  /  local benchmark",
    font_size=9, font_color=MUTED))
PDF.write(what=audit, where_to=HERE / "output.pdf")
assert audit.get_number_of_pages() == 1
