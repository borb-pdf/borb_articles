line_items = []
reviews = []
for path in invoice_paths:
    try:
        document = PDF.read(where_from=path)
    except (OSError, ValueError, NotImplementedError, ImportError):
        reviews.append((path.name, "Unreadable or unsupported PDF"))
        continue
    if document is None:
        reviews.append((path.name, "Unreadable PDF"))
        continue

    tables = Pipeline([Source(), GetTables()]).process(document)
    matches = []
    for page_index, page_tables in tables.items():
        for table in page_tables:
            rows = invoice_rows(table)
            if rows is not None:
                matches.append((page_index + 1, rows))
    if len(matches) != 1:
        reviews.append((path.name, "No matching grid" if not matches else "Multiple matching grids"))
        continue

    page_number, rows = matches[0]
    invoice_items = []
    try:
        for source_row, (item, quantity, unit, amount) in enumerate(rows, start=3):
            count, unit_price, printed = int(quantity), Decimal(unit), Decimal(amount)
            if (not item or count <= 0 or not unit_price.is_finite() or not printed.is_finite()
                    or unit_price < 0 or printed < 0
                    or unit_price != unit_price.quantize(cent)
                    or printed != printed.quantize(cent)):
                raise ValueError("Invalid invoice values")
            calculated = (count * unit_price).quantize(cent)
            difference = printed - calculated
            invoice_items.append({
                "file": path.name, "page": page_number, "source_row": source_row, "item": item,
                "quantity": count, "unit_eur": unit_price, "printed_eur": printed,
                "calculated_eur": calculated, "difference_eur": difference,
            })
    except (ValueError, InvalidOperation):
        reviews.append((path.name, "Invalid line item values"))
        continue
    line_items.extend(invoice_items)
    if any(line["difference_eur"] != 0 for line in invoice_items):
        reviews.append((path.name, "Amount mismatch"))
