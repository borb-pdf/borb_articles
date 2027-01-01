layout.append_layout_element(
    Chunk("What needs fixing?", font="Helvetica-Bold", font_size=21, font_color=ink)
)
review = FixedColumnWidthTable(1 + len(findings), 3, column_widths=[34, 18, 48])
for label in ("DOCUMENT", "STATUS", "FINDING"):
    review.append_layout_element(Table.TableCell(
        Chunk(label, font="Helvetica-Bold", font_size=10, font_color=white),
        background_color=teal,
    ))
for index, (filename, issues) in enumerate(findings):
    background = paper if index % 2 == 0 else white
    status_color = orange if issues else green
    review.append_layout_element(Table.TableCell(
        Chunk(filename, font="Helvetica-Bold", font_size=11, font_color=ink),
        background_color=background,
    ))
    review.append_layout_element(Table.TableCell(
        Chunk("REVIEW" if issues else "PASS", font="Helvetica-Bold",
              font_size=10, font_color=status_color),
        background_color=background,
    ))
    review.append_layout_element(Table.TableCell(
        Paragraph("; ".join(issues) if issues else "All checked text matches.",
                  font_size=11, font_color=muted),
        background_color=background,
    ))
layout.append_layout_element(review.no_borders().set_padding_on_all_cells(15, 10, 10, 15))

layout.append_layout_element(
    Chunk("Approved styles", font="Helvetica-Bold", font_size=18, font_color=ink)
)
styles = FixedColumnWidthTable(2, 2, background_color=paper)
for role in brand:
    styles.append_layout_element(Chunk(role.upper(), font="Helvetica-Bold",
                                       font_size=10, font_color=muted))
for font, size, color in brand.values():
    styles.append_layout_element(Paragraph(f"{font} {size} / #{color}",
                                           font=font, font_size=12,
                                           font_color=HexColor(color)))
layout.append_layout_element(styles.no_borders().set_padding_on_all_cells(10, 14, 14, 10))
layout.append_layout_element(Paragraph(
    "Scope: checks printed text in the known company template. "
    "Photographs, diagrams and logos are outside this review.",
    font_size=10, font_color=muted,
))
