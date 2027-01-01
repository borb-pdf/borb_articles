def recipe_photo(recipe):
    # Crop the supplied photograph to a common landscape format.
    path = HERE / "photos" / recipe["photo"]
    with PILImage.open(path) as original:
        picture = ImageOps.fit(original.convert("RGB"), (1000, 430))
    return Image(picture, size=(499, 215))
