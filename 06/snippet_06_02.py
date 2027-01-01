def product_photo(item):
    # The CSV identifies a real photograph bundled with this example.
    return Image(HERE / item["photo"], size=(220, 133),
                 horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE)
