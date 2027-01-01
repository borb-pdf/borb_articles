def property_illustration(listing):
    # Draw an original miniature architectural scene instead of stock photos.
    image = PILImage.new("RGB", (1200, 620), "#DDEBE6")
    draw = ImageDraw.Draw(image)
    draw.ellipse((825, 35, 1015, 225), fill="#F7E5BC")
    draw.polygon([(0, 315), (235, 190), (470, 340), (745, 172),
                  (1200, 305), (1200, 620), (0, 620)], fill="#AFC9B9")
    draw.polygon([(0, 395), (290, 300), (600, 390), (885, 300),
                  (1200, 365), (1200, 620), (0, 620)], fill="#A0BAA5")
    draw.rectangle((0, 450, 1200, 620), fill="#B5C39F")
    draw.polygon([(0, 620), (1200, 620), (920, 480), (210, 480)],
                 fill="#9BAA8B")
    draw.polygon([(575, 620), (730, 620), (690, 480), (630, 480)],
                 fill="#E1D2AC")
    # House: west elevation, shaded side and pitched roof.
    draw.polygon([(275, 230), (740, 230), (740, 490), (275, 490)],
                 fill=listing["wall"])
    draw.polygon([(740, 230), (940, 310), (940, 490), (740, 490)],
                 fill="#BCAF92")
    draw.polygon([(220, 244), (505, 95), (795, 244)], fill=listing["roof"])
    draw.polygon([(505, 95), (735, 180), (980, 326), (795, 244)],
                 fill="#58685D")
    draw.rectangle((275, 465, 740, 490), fill="#AD9E7C")
    if listing["beds"] == 4:
        draw.rectangle((400, 196, 625, 339), fill=listing["wall"])
        draw.polygon([(374, 204), (512, 132), (649, 204)], fill=listing["roof"])
        window_positions = [(419, 216), (539, 216), (315, 343), (520, 343)]
    else:
        window_positions = [(315, 280), (485, 280)]
    for x, y in window_positions:
        draw.rectangle((x, y, x + 90, y + 85), fill="#F7F1DC")
        draw.rectangle((x + 7, y + 7, x + 83, y + 78), fill="#6C9495")
        draw.polygon([(x + 7, y + 7), (x + 33, y + 7),
                      (x + 83, y + 57), (x + 83, y + 78)],
                     fill="#A7C6C1")
        draw.rectangle((x + 43, y + 7, x + 48, y + 78), fill="#F7F1DC")
        draw.rectangle((x - 3, y + 85, x + 93, y + 90), fill="#A49171")
    draw.rectangle((625, 358, 704, 490), fill="#6B5744")
    draw.rectangle((636, 369, 693, 417), fill="#8CACAF")
    draw.ellipse((688, 435, 696, 443), fill="#D6B87D")
    draw.polygon([(785, 340), (894, 382), (894, 450), (785, 450)],
                 fill="#6C9495")
    for x, base, scale in [(118, 503, 90), (1030, 492, 115), (1125, 502, 60)]:
        draw.rectangle((x - 8, base - scale, x + 8, base), fill="#6F6248")
        draw.ellipse((x - scale, base - 2 * scale, x + scale, base - 30),
                     fill="#567C67")
        draw.ellipse((x - scale // 2, base - 2 * scale,
                      x + scale, base - scale // 2), fill="#6F9476")
    return image
