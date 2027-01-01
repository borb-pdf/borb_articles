text("A familiar face, a new angle", 40, 275, 515, 23, ink, "Times-Bold")
Paragraph(
    exhibit["description"],
    font_size=13,
    font_color=ink,
    multiplied_leading=1.25,
).paint((40, 176, 515, 85), page)

text("HOW TO EXPLORE", 40, 147, 515, 10, muted, "Helvetica-Bold")
Paragraph(
    "Open in a compatible desktop PDF reader such as Adobe Acrobat Reader. "
    "If you trust the document, enable 3D content when prompted and click "
    "the model to rotate it. Otherwise, the still image tells the story.",
    font_color=muted,
    font_size=11,
    multiplied_leading=1.25,
).paint((40, 59, 515, 80), page)

ChunkWithURL(
    "Model from the borb project  /  source and licensing",
    "https://github.com/borb-pdf/borb",
    font_size=10,
    font_color=navy,
).paint((40, 27, 515, 20), page)
