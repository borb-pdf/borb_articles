results = []
for path in source_files:
    document = PDF.read(path)
    if document is None:
        raise ValueError(f"Cannot open {path.name}")

    page_text = Pipeline([Source(), GetText()]).process(document)
    matching_pages = []
    for page_index, text in page_text.items():
        if keyword.casefold() in text.casefold():
            matching_pages.append(page_index + 1)

    results.append((path.name, document.get_number_of_pages(), sorted(matching_pages)))
