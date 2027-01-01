report = Document()
page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
report.append_page(page)
block(page, 0, 0, WIDTH, 144, INK)
text(page, "NORTHSTAR / LEARNING WEEK", 40, 27, 13, WHITE, True)
text(page, "Application dashboard", 40, 53, 32, WHITE, True)
text(page, "JUNE 2026  /  DEMO RESPONSES", 40, 108, 11, WHITE)

for i, (title, value) in enumerate([
    ("APPLICATIONS", len(rows)), ("AVAILABLE", ready), ("FOLLOW UP", len(rows) - ready)
]):
    x = 40 + 174 * i
    block(page, x, 172, 164, 95, PALE)
    text(page, title, x + 12, 185, 11, VIOLET, True)
    text(page, str(value), x + 12, 214, 30, INK, True)

text(page, "Who can attend?", 40, 302, 22, INK, True)
block(page, 40, 344, 515, 34, VIOLET)
for label, x in [("Name / team", 52), ("Requested workshop", 253), ("Availability", 450)]:
    text(page, label, x, 354, 10, WHITE, True)
for i, row in enumerate(rows):
    top = 384 + i * 55
    block(page, 40, top, 515, 49, GRAY)
    text(page, row["name"], 52, top + 6, 14, INK, True)
    text(page, row["team"], 52, top + 27, 10, MUTED)
    text(page, row["workshop"], 253, top + 15, 13)
    text(page, "Yes" if row["available"] else "Follow up", 450, top + 15,
         11, VIOLET, True, 95)

text(page, "Confirmed availability by workshop", 40, 628, 20, INK, True)
for i, workshop in enumerate(choices[1:]):
    top = 672 + i * 30
    text(page, workshop, 40, top, 12, INK, False, 180)
    block(page, 225, top + 3, 250, 13, GRAY)
    if demand[workshop]:
        block(page, 225, top + 3, int(250 * demand[workshop] / max(ready, 1)), 13, VIOLET)
    text(page, str(demand[workshop]), 493, top, 12, VIOLET, True, 45)

text(page, "The blank form is on the next page. / CSV attached.", 40, 790, 10, MUTED)
add_application(report, {})
report.append_file("applications.csv", (OUTPUT / "applications.csv").read_bytes())
PDF.write(what=report, where_to=OUTPUT / "output.pdf")
print(f"{len(rows)} responses collected; {ready} available.")
