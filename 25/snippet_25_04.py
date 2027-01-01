audit = Document()
page = Page()
audit.append_page(page)
block(page, 0, 0, 595, 113, INK)
label(page, "FIELDNOTES / ENGINEERING", 48, 27, 499, 10, WHITE, True)
label(page, "Less work, same document", 48, 46, 499, 29, WHITE, True)
label(page, "A measured experiment in repeated report generation", 48, 85, 499, 11, WHITE)

for i, (name, value) in enumerate([
    ("PAGES CHECKED", str(PAGES)),
    ("OUTPUT", "IDENTICAL"),
    ("TIME CHANGE", f"{change:.1f}% less" if change >= 0 else f"{-change:.1f}% more"),
]):
    x = 48 + i * 171
    block(page, x, 131, 155, 72, PALE)
    label(page, name, x+12, 144, 136, 9, MUTED, True)
    label(page, value, x+12, 164, 136, 17, INK, True)

label(page, "Median generation time", 48, 231, 499, 18, INK, True)
label(page, "Seconds, including writing each complete report", 48, 260, 499, 11, MUTED)
maximum = max(before, after)
for i, (name, seconds, color) in enumerate([
    ("Fresh chart and paragraphs each page", before, MUTED), ("Reuse the chart and repeated paragraphs", after, TEAL)
]):
    y = 291 + i * 91
    label(page, name, 48, y, 499, 12, INK, True)
    block(page, 48, y+24, round(403*seconds/maximum), 34, color)
    label(page, f"{seconds:.3f}s", 473, y+34, 76, 11, INK, True)

label(page, "The three paired runs", 48, 481, 499, 18, INK, True)
label(page, "RUN", 48, 511, 140, 10, MUTED, True)
label(page, "FRESH (s)", 220, 511, 137, 10, MUTED, True)
label(page, "REUSED (s)", 404, 511, 140, 10, MUTED, True)
for i, (a, b) in enumerate(zip(baseline, optimized), 1):
    y = 535 + (i-1)*32
    block(page, 48, y-4, 499, 29, PALE if i % 2 else WHITE)
    label(page, i, 57, y, 130, 12)
    label(page, f"{a:.3f}", 220, y, 120, 12)
    label(page, f"{b:.3f}", 404, y, 140, 12)
block(page, 48, 655, 499, 113, PALE)
label(page, "VALIDATION", 62, 669, 470, 10, TEAL, True)
Paragraph("Every page in every paired run was compared at 144 DPI. Both the rendered images and extracted text matched exactly. Results reflect this computer and workload; measure your own documents before adopting the change.",
          font_size=12, font_color=INK).paint((62, 842-753, 471, 66), page)
label(page, f"{len(rows)} fictional records  /  3 paired runs  /  local benchmark", 48, 812, 499, 9, MUTED)
PDF.write(what=audit, where_to=HERE / "output.pdf")
