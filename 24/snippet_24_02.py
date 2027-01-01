import math
import random


def illustrate(kind):
    # Flat, original food illustrations suitable for a recipe book.
    rng = random.Random(12 + len(kind))
    image = PILImage.new("RGB", (1000, 410), "#C5CCB0")
    draw = ImageDraw.Draw(image)
    for y in range(0, 410, 28):
        draw.line((0, y, 1000, y), fill="#B8C0A2", width=2)
    draw.ellipse((358, 36, 684, 382), fill="#9DA588")
    draw.ellipse((334, 19, 666, 351), fill="#FCF5E9", outline="#D6C9A6", width=4)
    draw.ellipse((363, 48, 637, 322), fill="#F0E7D7", outline="#D4BD91", width=3)
    if kind == "oats":
        draw.ellipse((378, 63, 622, 307), fill="#E7D1A5")
    for _ in range(90):
        angle = rng.uniform(0, 2 * math.pi)
        radius = 111 * math.sqrt(rng.random())
        x, y = 500 + radius * math.cos(angle), 185 + radius * math.sin(angle)
        if kind == "pasta":
            c = rng.choice(["#E7B758", "#F4CF79", "#DCA443", "#FBE199"])
            if rng.random() < 0.18:
                c = "#C84639"
            draw.rounded_rectangle((x-11, y-7, x+12, y+7), radius=5, fill=c)
            if c != "#C84639":
                draw.line((x-7, y-3, x+8, y-3), fill="#C79541", width=2)
        elif kind == "bowl":
            c = rng.choice(["#D9B875", "#EFCE8D", "#5A9162", "#B6CF83", "#D35A3D", "#E5994B"])
            draw.ellipse((x-11, y-11, x+11, y+11), fill=c)
        else:
            if rng.random() < .32:
                c = rng.choice(["#3D567F", "#4E6190", "#B8484C", "#E56967"])
                draw.ellipse((x-9, y-9, x+9, y+9), fill=c)
                draw.ellipse((x-3, y-5, x+1, y-1), fill="#E8B7AD")
            else:
                draw.ellipse((x-8, y-3, x+8, y+3), fill="#D3B690")
    if kind != "oats":
        for x, y in [(450, 160), (548, 218), (510, 99)]:
            draw.ellipse((x-13, y-27, x+12, y+15), fill="#437E4B")
            draw.line((x, y-19, x, y+13), fill="#77A267", width=2)
    # Simple cutlery and napkin frame the dish.
    draw.rounded_rectangle((95, 92, 250, 316), radius=12, fill="#E6D7BC")
    draw.line((171, 106, 171, 296), fill="#A89472", width=4)
    draw.rounded_rectangle((765, 100, 782, 318), radius=7, fill="#E4DDCE")
    for x in (751, 763, 775, 787):
        draw.line((x, 65, x, 114), fill="#E4DDCE", width=7)
    return image
