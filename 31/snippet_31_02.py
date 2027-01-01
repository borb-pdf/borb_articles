def invoice_rows(table):
    # The first row is a single merged title covering all four columns.
    if table["number_of_columns"] != 4 or table["number_of_rows"] < 3:
        return None
    cells = {(cell["row"], cell["column"]): cell for cell in table["cells"]}
    heading = cells.get((0, 0))
    if (heading is None or heading["text"] != "INVOICE ITEMS"
            or heading["row_span"] != 1 or heading["column_span"] != 4):
        return None

    row_count = table["number_of_rows"]
    if len(cells) != 1 + (row_count - 1) * 4:
        return None
    rows = []
    for row in range(1, row_count):
        values = []
        for column in range(4):
            cell = cells.get((row, column))
            if cell is None or cell["row_span"] != 1 or cell["column_span"] != 1:
                return None
            values.append(cell["text"])
        rows.append(tuple(values))
    if rows[0] != expected_headers:
        return None
    return rows[1:]
