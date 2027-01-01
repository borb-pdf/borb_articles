expected_pages = 1  # the cover is already present
for filename, title in sections:
    source = PDF.read(HERE / "inputs" / filename)
    if source is None:
        raise ValueError(f"Could not open {filename}")
    count = source.get_number_of_pages()
    for index in range(count):
        handout.append_page(source.get_page(index))
    expected_pages += count
