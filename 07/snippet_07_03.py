def certificate(row):
    page = template()
    text(page, "This example recognizes", 60, 190, 722, 13, MUTED)
    text(page, row["name"], 60, 218, 722, 43, NAVY, "Times-Bold")
    rect(page, 188, 280, 466, 1, GOLD)
    text(page, "for completing the course", 60, 301, 722, 13, MUTED)
    text(page, row["course"], 60, 325, 722, 23, NAVY, "Helvetica-Bold")
    text(page, f'{row["hours"]} learning hours  |  Completed {row["date"]}',
         60, 368, 722, 13)
    text(page, "ACADEMY RECORD", 66, 438, 215, 10, MUTED, "Helvetica-Bold", False)
    text(page, row["certificate_id"], 66, 460, 250, 16, NAVY, "Helvetica-Bold", False)
    text(page, "Demo reference only", 66, 487, 250, 10, MUTED, center=False)
    rect(page, 668, 418, 106, 106, WHITE)
    qr_image = BytesIO()
    segno.make_qr(row["verification_url"]).save(qr_image, kind="png", scale=8, border=4)
    Image(qr_image.getvalue(), size=(106, 106)).paint(box(418, 668, 106, 106), page)
    text(page, "DEMO QR LINK", 655, 529, 132, 9, MUTED, "Helvetica-Bold")
    text(page, "FICTIONAL SAMPLE  /  NOT AN OFFICIAL CREDENTIAL",
         140, 542, 500, 10, MUTED, "Helvetica-Bold")

for row in roster:
    certificate(row)
