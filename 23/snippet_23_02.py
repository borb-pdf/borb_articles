# Original synthetic landscape artwork for a fully offline tutorial.
def landscape(item):
    width, height = 1200, 780
    rng = np.random.default_rng(item["seed"])
    y = np.linspace(0, 1, height)[:, None, None]
    sky = np.array(item["sky"], dtype=float)
    water = np.array(item["water"], dtype=float)
    upper = np.array([43, 69, 106], dtype=float)
    pixels = np.broadcast_to(upper + (sky - upper) * np.minimum(y * 2.0, 1), (height, width, 3)).copy()
    pixels[510:] = water + np.linspace(1.0, 0.1, height - 510)[:, None, None] * 25
    source = PILImage.fromarray(np.uint8(np.clip(pixels, 0, 255)), "RGB")
    glow = PILImage.new("RGB", source.size)
    sun = ImageDraw.Draw(glow)
    sx = 410 + 260 * (item["seed"] % 3)
    sun.ellipse((sx-55, 187-55, sx+55, 187+55), fill=(255, 215, 160))
    glow = glow.filter(ImageFilter.GaussianBlur(24))
    source = PILImage.fromarray(np.uint8(np.clip(np.array(source, dtype=float) + np.array(glow) * 0.37, 0, 255)))
    draw = ImageDraw.Draw(source)
    draw.ellipse((sx-29, 158, sx+29, 216), fill=(250, 229, 188))
    # Each closer mountain layer is darker and more distinct.
    for layer in range(5):
        ridge = 278 + layer * 50
        xs = np.arange(0, width + 10, 10)
        ys = ridge + (48 + layer * 9) * np.sin(xs / (150-layer*8) + rng.uniform(0, 6))
        ys += 21 * np.sin(xs / 43 + rng.uniform(0, 6)) + rng.normal(0, 5, len(xs))
        colour = tuple(np.uint8(sky * (0.50 - layer * 0.06) + water * (0.42 + layer * 0.04)))
        draw.polygon(list(zip(xs, ys.astype(int))) + [(width, 510), (0, 510)], fill=colour)
    # A softly distorted version of the landscape makes the lake reflection.
    reflection = source.crop((0, 240, width, 510)).transpose(PILImage.Transpose.FLIP_TOP_BOTTOM)
    reflection = reflection.filter(ImageFilter.GaussianBlur(5))
    source.paste(PILImage.blend(source.crop((0, 510, width, 780)), reflection, 0.32), (0, 510))
    draw = ImageDraw.Draw(source)
    for _ in range(380):
        x = int(rng.integers(0, width))
        yy = int(rng.integers(517, height))
        length = int(rng.integers(5, 65))
        color = tuple(int(v) for v in np.clip(water + rng.uniform(-12, 45), 0, 255))
        draw.line((x, yy, min(width, x + length), yy), fill=color, width=1)
    grain = rng.normal(0, 1.7, (height, width, 1))
    return PILImage.fromarray(np.uint8(np.clip(np.array(source, dtype=float) + grain, 0, 255)))


for item in collection:
    destination = ASSETS / item["file"]
    if not destination.exists():
        landscape(item).save(destination, quality=91)
