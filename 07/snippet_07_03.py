def certificate(row):
    layout, frame = template()
    for element in (text("This example recognizes", 13, MUTED),
                    text(row["name"], 43, NAVY, "Times-Bold"),
                    text("for completing the course", 13, MUTED),
                    text(row["course"], 23, NAVY, "Helvetica-Bold"),
                    text(f'{row["hours"]} learning hours  |  Completed {row["date"]}', 13)):
        frame.append_layout_element(centered_row(element))

    qr_image = BytesIO()
    segno.make_qr(row["verification_url"]).save(qr_image, kind="png", scale=8, border=4)
    record = FixedColumnWidthTable(number_of_rows=3, number_of_columns=1)
    left = LayoutElement.HorizontalAlignment.LEFT
    for label, size, color, font in (("ACADEMY RECORD", 10, MUTED, "Helvetica-Bold"),
                                     (row["certificate_id"], 16, NAVY, "Helvetica-Bold"),
                                     ("Demo reference only", 10, MUTED, "Helvetica")):
        record.append_layout_element(centered_row(text(label, size, color, font, left), 4))

    code = FixedColumnWidthTable(number_of_rows=2, number_of_columns=1)
    code.append_layout_element(centered_row(Image(qr_image.getvalue(), size=(100, 100),
                                                  horizontal_alignment=CENTER), 2))
    code.append_layout_element(centered_row(text("DEMO QR LINK", 9, MUTED, "Helvetica-Bold"), 2))
    details = FixedColumnWidthTable(number_of_rows=1, number_of_columns=2,
                                    column_widths=[75, 25])
    details.append_layout_element(centered_row(record.no_borders(), 4))
    details.append_layout_element(centered_row(code.no_borders(), 4))
    frame.append_layout_element(centered_row(details.no_borders(), 10))
    frame.append_layout_element(centered_row(text(
        "FICTIONAL SAMPLE / NOT AN OFFICIAL CREDENTIAL", 10, MUTED, "Helvetica-Bold")))
    layout.append_layout_element(frame.no_borders())


for row in roster:
    certificate(row)
