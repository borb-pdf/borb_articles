# The ordinary image keeps the exhibit visible in readers that ignore 3D.
size = (320, 319)
picture = Image(poster, size=size,
                horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE)

display = FixedColumnWidthTable(2, 1)
display.append_layout_element(Table.TableCell(
    picture, background_color=navy, padding_top=16, padding_bottom=16,
))
display.append_layout_element(Table.TableCell(
    Paragraph("01 / DIGITAL SCULPTURE     |     Click the artwork to explore it in 3D",
              font="Helvetica-Bold", font_size=11, font_color=navy),
    background_color=yellow, padding_left=14, padding_right=14,
    padding_top=9, padding_bottom=9,
))
layout.append_layout_element(display.no_borders())

# Put the interactive model directly over the already positioned still image.
model_box = picture.get_previous_paint_box()
assert model_box is not None
ThreeDAnnotation(
    model=model,
    poster=poster,
    contents="Three-dimensional model of the yellow borb mascot.",
    size=size,
).paint(model_box, page)
