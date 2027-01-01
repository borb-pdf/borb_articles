output = folder / "output.pdf"
PDF.write(what=document, where_to=output)
print(f"Saved {len(volunteers)} letters to {output.name}")
