def write_sample(filename, headline, heading_style, body_style):
    document = Document()
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page)
    for value, style in [
        (headline, heading_style),
        ("Practical information for Northline customers.", body_style),
        ("Contact your team for additional details.", body_style),
    ]:
        font, size, color = style
        layout.append_layout_element(
            Chunk(value, font=font, font_size=size, font_color=HexColor(color))
        )
    PDF.write(what=document, where_to=sample_dir / filename)


for sample in samples:
    write_sample(*sample)
