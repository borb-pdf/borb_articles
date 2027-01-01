navy = HexColor("233C46")
teal = HexColor("197C80")
paper = HexColor("F0F6F5")
white = HexColor("FFFFFF")
muted = HexColor("526871")


def create_example(case, path, shift=0, value=None):
    document = Document()
    page = Page(width_in_points=390, height_in_points=265)
    document.append_page(page)
    layout = SingleColumnLayout(
        page, margin_left=20, margin_right=20, margin_top=16, margin_bottom=14,
    )
    header = FixedColumnWidthTable(2, 1, background_color=navy)
    header.append_layout_element(Chunk("OPERATIONS / SAMPLE", font_size=10,
                                       font="Helvetica-Bold", font_color=white))
    header.append_layout_element(Chunk(case.title, font="Helvetica-Bold",
                                       font_size=24, font_color=white))
    layout.append_layout_element(header.no_borders().set_padding_on_all_cells(8, 12, 12, 8))
    layout.append_layout_element(Chunk(case.detail, font_size=11, font_color=muted))

    # Increased left padding simulates a layout regression.
    value_panel = FixedColumnWidthTable(2, 1, padding_left=shift)
    value_panel.append_layout_element(Table.TableCell(
        Chunk("RECORDED VALUE", font="Helvetica-Bold", font_size=10, font_color=muted),
        background_color=paper,
    ))
    value_panel.append_layout_element(Table.TableCell(
        Chunk(value if value is not None else case.value,
              font="Helvetica-Bold", font_size=27, font_color=teal),
        background_color=paper,
    ))
    layout.append_layout_element(value_panel.no_borders().set_padding_on_all_cells(8, 12, 12, 8))
    layout.append_layout_element(Chunk("Synthetic quality check", font_size=9, font_color=muted))
    PDF.write(what=document, where_to=path)


for case in cases:
    create_example(case, reference_dir / f"{case.slug}.pdf")
    # Emulate two bugs in the candidate version, not in the reference.
    create_example(
        case, candidate_dir / f"{case.slug}.pdf",
        shift=36 if case.slug == "delivery" else 0,
        value="Incomplete" if case.slug == "certificate" else None,
    )
