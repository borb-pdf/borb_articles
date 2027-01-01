# The delivery note demonstrates why text checks alone are not sufficient.
layout.append_layout_element(
    Chunk("Spot the layout regression", font="Helvetica-Bold", font_size=21, font_color=navy)
)
comparison = FixedColumnWidthTable(2, 2)
for label, color in (("APPROVED", muted), ("CANDIDATE", orange)):
    comparison.append_layout_element(Chunk(label, font="Helvetica-Bold",
                                            font_size=10, font_color=color))

before, after = pictures["delivery"]
for picture in (before, after):
    comparison.append_layout_element(Image(
        picture, size=(240, 163), border_color=HexColor("C7D3D3"),
        border_width_top=1, border_width_bottom=1,
        border_width_left=1, border_width_right=1,
    ))
layout.append_layout_element(comparison.no_borders().set_padding_on_all_cells(5, 6, 6, 5))

layout.append_layout_element(Paragraph(
    "Both delivery notes contain identical words, but the second layout "
    "shifts the recorded-value panel to the right. A separate visual check "
    "captures that change. The certificate also changes a meaningful word.",
    font_color=navy, font_size=12, margin_top=8,
))

layout.append_layout_element(Paragraph(
    "TEST SCOPE  /  Exact comparisons using one pinned rendering environment.",
    font_color=muted, font_size=10, margin_top=12,
))
