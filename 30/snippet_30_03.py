report = Document()
page = Page()
report.append_page(page)
layout = SingleColumnLayout(page, margin_left=42, margin_right=42,
                            margin_top=48, margin_bottom=42)
ink = HexColor("193F4D")
teal = HexColor("18746B")
layout.append_layout_element(Paragraph("FIELDNOTE SUPPORT / DOCUMENT SEARCH",
    font_size=10, font="Helvetica-Bold", font_color=teal))
layout.append_layout_element(Paragraph("Find the right support note",
    font_size=27, font="Helvetica-Bold", font_color=ink, margin_top=6))
layout.append_layout_element(Paragraph(f'Search term: "{keyword}"', font_size=14))

matching_files = sum(1 for _, _, hits in results if hits)
layout.append_layout_element(Paragraph(
    f"{matching_files} of {len(results)} files contain the search term.",
    font_size=16, background_color=HexColor("E3F0ED"), font_color=teal,
    padding_top=14, padding_bottom=14, padding_left=12, padding_right=12,
    margin_top=10, margin_bottom=12))
