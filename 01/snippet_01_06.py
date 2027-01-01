box(page, 0, 788, W, 54, INK)
label(page, "Source data: sales.csv is included as a file attachment.", 34, 807, 527, 11, "FFFFFF")
document.append_file(sales_file.name, sales_file.read_bytes())
output = HERE / "output.pdf"
PDF.write(what=document, where_to=output)
reopened = PDF.read(output)
assert reopened is not None
assert reopened.get_files()[sales_file.name] == sales_file.read_bytes()
print(f"Wrote {output.name}; verified attached source data.")
