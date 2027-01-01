PDF.write(what=document, where_to=HERE / "output.pdf")
assert document.get_number_of_pages() == len(roster)

fields = ["certificate_id", "name", "course", "hours", "date", "verification_url"]
with (HERE / "manifest.csv").open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(roster)

print(f"Created {len(roster)} certificates and the matching manifest.")
