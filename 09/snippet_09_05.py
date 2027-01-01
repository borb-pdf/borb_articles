assert len(days) == 2 and len(sessions) == 6
assert document.get_number_of_pages() == 4
PDF.write(what=document, where_to=OUTPUT / "output.pdf")
print("Created a four-page Signal program from", len(sessions), "sessions.")
