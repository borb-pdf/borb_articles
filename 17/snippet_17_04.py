layout.append_layout_element(
    Chunk("A familiar face, a new angle", font="Times-Bold",
          font_size=23, font_color=ink)
)
layout.append_layout_element(Paragraph(
    exhibit["description"], font_size=13, font_color=ink,
    multiplied_leading=1.25, margin_top=8,
))

layout.append_layout_element(Paragraph(
    "HOW TO EXPLORE", font="Helvetica-Bold", font_size=10, font_color=navy,
    background_color=cream, padding_left=12, padding_right=12,
    padding_top=8, padding_bottom=8, margin_top=16, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    "Open in a compatible desktop PDF reader such as Adobe Acrobat Reader. "
    "If you trust the document, enable 3D content when prompted and click "
    "the model to rotate it. Otherwise, the still image tells the story.",
    font_color=muted, font_size=11, multiplied_leading=1.25, margin_top=8,
))

layout.append_layout_element(ChunkWithURL(
    "Model from the borb project  /  source and licensing",
    "https://github.com/borb-pdf/borb",
    font_size=10, font_color=navy,
))
