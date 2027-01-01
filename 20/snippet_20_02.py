navy = HexColor("233C46")
teal = HexColor("197C80")
paper = HexColor("F0F6F5")
white = HexColor("FFFFFF")
muted = HexColor("526871")


def rectangle(page, x, y, w, h, color):
    Shape(
        coordinates=[(0, 0), (w, 0), (w, h), (0, h), (0, 0)],
        fill_color=color,
    ).paint((x, y, w, h), page)


def text(page, value, x, y, w, size=12, color=navy, bold=False):
    Chunk(
        value, font_size=size, font_color=color,
        font="Helvetica-Bold" if bold else "Helvetica",
    ).paint((x, y, w, size + 8), page)


def create_example(case, path, shift=0, value=None):
    document = Document()
    page = Page(width_in_points=390, height_in_points=265)
    document.append_page(page)
    rectangle(page, 0, 0, 390, 265, paper)
    rectangle(page, 0, 180, 390, 85, navy)
    text(page, "OPERATIONS    /    SAMPLE", 20, 230, 350, 10, white, True)
    text(page, case.title, 20, 193, 350, 24, white, True)
    text(page, case.detail, 20, 146, 350, 11, muted)

    rectangle(page, 20 + shift, 40, 350 - shift, 89, white)
    rectangle(page, 20 + shift, 40, 6, 89, teal)
    text(page, "RECORDED VALUE", 32 + shift, 102, 300, 10, muted, True)
    text(page, value if value is not None else case.value,
         32 + shift, 52, 300, 27, teal, True)
    text(page, "Synthetic quality check", 20, 13, 350, 9, muted)
    PDF.write(what=document, where_to=path)


for case in cases:
    create_example(case, reference_dir / f"{case.slug}.pdf")
    # Emulate two bugs in the candidate version, not in the reference.
    create_example(
        case, candidate_dir / f"{case.slug}.pdf",
        shift=36 if case.slug == "delivery" else 0,
        value="Incomplete" if case.slug == "certificate" else None,
    )
