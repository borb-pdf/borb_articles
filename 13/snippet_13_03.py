def read_offer(path):
    document = PDF.read(path)
    if document is None:
        raise ValueError(f"Unable to read {path.name}")
    pages = Pipeline([Source(), GetText()]).process(document)
    content = "\n".join(pages.values())

    def field(label):
        match = re.search(rf"^{re.escape(label)}:\s*(.+)$", content, re.M)
        if match is None:
            raise ValueError(f"{path.name}: field {label!r} is missing")
        return match.group(1).strip()

    result = {
        "name": field("Supplier"),
        "reference": field("Reference"),
        "quantity": int(field("Quantity")),
        "unit": int(field("Unit price EUR")),
        "shipping": int(field("Shipping EUR")),
        "lead": int(field("Lead time days")),
        "warranty": int(field("Warranty months")),
        "filename": path.name,
    }
    if field("Item") != "USB-C docking station" or result["quantity"] != quantity:
        raise ValueError(f"{path.name}: incompatible quotation")
    return result


# The comparison below uses the PDF files, not the original dictionaries.
quotes = [read_offer(path) for path in sorted(QUOTE_DIR.glob("*.pdf"))]
for quote in quotes:
    quote["total"] = quote["unit"] * quote["quantity"] + quote["shipping"]
    reasons = []
    if quote["total"] > budget:
        reasons.append("Over budget")
    if quote["lead"] > deadline:
        reasons.append("Delivery too late")
    if quote["warranty"] < minimum_warranty:
        reasons.append("Warranty too short")
    quote["status"] = ", ".join(reasons) or "Meets requirements"

quotes.sort(key=lambda quote: quote["total"])
qualified = [q for q in quotes if q["status"] == "Meets requirements"]
winner = qualified[0] if qualified else None
assert winner is not None
assert winner["name"] == "Northstar Supply"
assert winner["total"] == 3141
