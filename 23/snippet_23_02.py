# Keep images in proportion, even when portrait and landscape photos are mixed.
def photo(item, max_width, max_height):
    path = ASSETS / item["file"]
    with PILImage.open(path) as original:
        ratio = min(max_width / original.width, max_height / original.height)
        size = (max(1, round(original.width * ratio)),
                max(1, round(original.height * ratio)))
    return Image(path, size=size,
                 horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE)
