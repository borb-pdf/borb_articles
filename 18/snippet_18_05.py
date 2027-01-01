text("What needs fixing?", 42, 537, 515, 22, ink, True)
for index, (filename, issues) in enumerate(findings):
    y = 436 - index * 84
    rectangle(42, y, 511, 73, HexColor("FFFFFF"))
    status_color = orange if issues else green
    rectangle(42, y, 5, 73, status_color)
    text(filename, 56, y + 42, 365, 12, ink, True)
    text("REVIEW" if issues else "PASS", 470, y + 42, 78, 10, status_color, True)
    Paragraph(
        "; ".join(issues) if issues else "All checked text matches the style guide.",
        font_size=11, font_color=muted, multiplied_leading=1.2,
    ).paint((56, y + 5, 482, 34), page)

text("Approved heading", 42, 158, 250, 11, ink, True)
rectangle(42, 116, 35, 35, teal)
text("Helvetica-Bold 24 / #174E67", 86, 126, 205, 10, muted)
text("Approved body", 311, 158, 250, 11, ink, True)
rectangle(311, 116, 35, 35, HexColor("303B44"))
text("Helvetica 12 / #303B44", 355, 126, 198, 10, muted)
Paragraph(
    "Scope: checks printed text in the known company template. "
    "Photographs, diagrams and logos are outside this review.",
    font_size=10, font_color=muted, multiplied_leading=1.2,
).paint((42, 40, 511, 48), page)
