for filename, data in files.items():
    document.append_file(filename, data)
output = HERE / "output.pdf"
PDF.write(what=document, where_to=output)
restored = PDF.read(output)
assert restored is not None and restored.get_number_of_pages() == 3
saved_files = restored.get_files()
assert saved_files == files
for filename, data in saved_files.items():
    assert hashlib.sha256(data).hexdigest() == checksums[filename]
print("Saved and checked three attached evidence files.")
