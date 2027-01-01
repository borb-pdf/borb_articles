output = HERE / "output.pdf"
PDF.write(what=handout, where_to=output)

saved = PDF.read(output)
assert saved is not None
assert saved.get_number_of_pages() == expected_pages
print(f"Saved {expected_pages} pages to {output.name}")
