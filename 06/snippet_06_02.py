def illustration(item):
    image = PillowImage.new("RGB", (480, 300), "#E9E8E1")
    draw = ImageDraw.Draw(image)
    color = item["color"]
    dark = "#344B47"
    pale = "#F5F2E8"
    draw.ellipse((118, 231, 366, 260), fill="#D1D1C9")
    kind = item["kind"]
    if kind == "mug":
        draw.ellipse((275, 100, 368, 201), fill=dark)
        draw.ellipse((296, 118, 346, 182), fill="#E9E8E1")
        draw.rounded_rectangle((128, 69, 299, 233), radius=25, fill=color)
        draw.ellipse((129, 58, 299, 95), fill=dark)
        draw.ellipse((149, 66, 279, 87), fill="#AE7B59")
    elif kind == "notebook":
        draw.polygon([(139, 55), (339, 65), (328, 239), (128, 225)], fill=dark)
        draw.polygon([(138, 50), (337, 59), (326, 226), (126, 216)], fill=color)
        draw.line((165, 54, 153, 217), fill=pale, width=5)
        draw.rounded_rectangle((191, 99, 289, 133), radius=6, fill=pale)
    elif kind == "lamp":
        draw.ellipse((150, 220, 330, 247), fill=dark)
        draw.rectangle((231, 103, 250, 230), fill=dark)
        draw.polygon([(160, 70), (320, 70), (349, 154), (131, 154)], fill=color)
        draw.ellipse((131, 142, 349, 169), fill="#F4D5A1")
    elif kind == "tray":
        draw.polygon([(103, 130), (327, 83), (374, 178), (150, 225)], fill=dark)
        draw.polygon([(111, 121), (326, 78), (369, 168), (151, 212)], fill=color)
        draw.polygon([(135, 135), (311, 100), (344, 157), (165, 191)], fill="#F6EDDB")
        draw.line((230, 116, 256, 175), fill=color, width=7)
    elif kind == "bottle":
        draw.rounded_rectangle((176, 80, 304, 232), radius=24, fill=color)
        draw.rounded_rectangle((195, 53, 285, 96), radius=10, fill=dark)
        draw.rounded_rectangle((187, 129, 293, 175), radius=5, fill=pale)
        draw.line((202, 144, 278, 144), fill=dark, width=3)
    elif kind == "bag":
        draw.arc((180, 39, 300, 146), 180, 360, fill=dark, width=13)
        draw.rounded_rectangle((121, 93, 359, 239), radius=30, fill=color)
        draw.rounded_rectangle((174, 151, 304, 221), radius=9, fill="#CED0BE")
        draw.line((174, 159, 304, 159), fill=dark, width=4)
    elif kind == "pouch":
        draw.rounded_rectangle((98, 116, 382, 227), radius=32, fill=color)
        draw.line((121, 137, 359, 137), fill=dark, width=8)
        draw.ellipse((330, 140, 350, 163), outline=dark, width=5)
    elif kind == "organizer":
        draw.rounded_rectangle((136, 63, 345, 238), radius=25, fill=color)
        draw.rounded_rectangle((154, 81, 326, 219), radius=12, outline=dark, width=5)
        for y in (119, 160, 201):
            draw.line((176, y, 305, y), fill=pale, width=5)
    else:
        raise ValueError(f"Unknown product kind: {kind}")
    return image
