document = Document()
page = Page()
document.append_page(page)
block(page, 0, 0, 595, 113, NAVY)
text(page, "FIELDNOTES / COMMERCIAL INTELLIGENCE", 48, 26, 500, 10, WHITE, True)
text(page, "US sales pulse", 48, 46, 500, 30, WHITE, True)
text(page, "Q2 2026  |  Fictional sales dataset", 48, 86, 500, 11, WHITE)

for i, (label, value) in enumerate([
    ("REVENUE", f"USD {current_total:,}k"),
    ("QUARTERLY CHANGE", f"{growth:+.1f}%"),
    ("STATES TRACKED", str(len(sales))),
]):
    x = 48 + i * 172
    block(page, x, 127, 155, 64, PALE)
    text(page, label, x + 12, 139, 138, 9, MUTED, True)
    text(page, value, x + 12, 156, 140, 21, NAVY, True)

text(page, "Where revenue is concentrated", 48, 210, 499, 18, NAVY, True)
region_map.paint((48, 842 - 501, 499, 267), page)
for i, (_, color, label) in enumerate(bands):
    x = 48 + 127 * i
    block(page, x, 503, 12, 12, color)
    text(page, label, x + 17, 504, 114, 9, MUTED)
text(page, "Grey = no data   |   Amounts in USD thousands", 48, 526, 499, 9, MUTED)
