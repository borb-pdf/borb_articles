# Load the editable gallery folder, not the sample list in our program.
items = json.loads(manifest.read_text(encoding="utf-8"))
if not items:
    raise ValueError("The portfolio needs at least one entry.")

PAPER = HexColor("F7F2E9")
INK = HexColor("16323A")
MUTED = HexColor("63736F")
ACCENT = HexColor("A86C44")


def rect(page, x, top, width, height, color):
    Shape([(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
          fill_color=color, stroke_color=None).paint((x, 842-top-height, width, height), page)


def text(page, value, top, size=11, color=INK, font="Helvetica", x=48, width=499):
    Chunk(value, font=font, font_size=size, font_color=color).paint((x, 842-top-size, width, size), page)


def photo(page, item, x, top, width, height):
    # Resize within the display area while keeping the original proportions.
    with PILImage.open(ASSETS / item["file"]) as original:
        ratio = min(width / original.width, height / original.height)
        actual_width = max(1, round(original.width * ratio))
        actual_height = max(1, round(original.height * ratio))
        picture = Image(original.convert("RGB"), size=(actual_width, actual_height))
        picture.paint((x + (width-actual_width)//2, 842-top-height + (height-actual_height)//2,
                       actual_width, actual_height), page)
