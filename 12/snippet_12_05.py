report = Document()
page = Page()
report.append_page(page)
layout = SingleColumnLayout(page, margin_top=40, margin_bottom=40)
layout.append_layout_element(title_banner(
    "Application dashboard", "JUNE 2026  /  DEMO RESPONSES",
))

metrics = FixedColumnWidthTable(2, 3)
for title in ("APPLICATIONS", "AVAILABLE", "FOLLOW UP"):
    metrics.append_layout_element(Table.TableCell(
        Paragraph(title, font_size=11, font="Helvetica-Bold", font_color=VIOLET),
        background_color=PALE, padding_left=12, padding_top=9, padding_bottom=9,
    ))
for value in (len(rows), ready, len(rows) - ready):
    metrics.append_layout_element(Table.TableCell(
        Paragraph(str(value), font_size=32, font="Helvetica-Bold", font_color=INK),
        background_color=PALE, padding_left=12, padding_top=9, padding_bottom=9,
    ))
layout.append_layout_element(metrics.no_borders())

layout.append_layout_element(Paragraph(
    "Who can attend?", font_size=22, font="Helvetica-Bold", font_color=INK,
    margin_bottom=8,
))
table = FixedColumnWidthTable(len(rows) + 1, 3, column_widths=[37, 39, 24])
for title in ("Name / team", "Requested workshop", "Availability"):
    table.append_layout_element(Table.TableCell(
        Paragraph(title, font_size=11, font="Helvetica-Bold", font_color=WHITE),
        background_color=VIOLET,
    ))
for row in rows:
    for value in (f'{row["name"]} / {row["team"]}', row["workshop"],
                  "Yes" if row["available"] else "Follow up"):
        table.append_layout_element(Table.TableCell(
            Paragraph(value, font_size=11, font_color=INK), background_color=GRAY,
        ))
layout.append_layout_element(table.no_borders().set_padding_on_all_cells(10, 10, 10, 10))

layout.append_layout_element(Paragraph(
    "Confirmed availability by workshop", font_size=20,
    font="Helvetica-Bold", font_color=INK, margin_bottom=6,
))
demand_table = FixedColumnWidthTable(3, 3, column_widths=[38, 50, 12])
for workshop in choices[1:]:
    demand_table.append_layout_element(Paragraph(workshop, font_color=INK, font_size=12))
    demand_table.append_layout_element(ProgressBar(
        value=demand[workshop], max_value=max(ready, 1), size=(195, 13),
        stroke_color=VIOLET, fill_color=GRAY,
    ))
    demand_table.append_layout_element(Paragraph(
        str(demand[workshop]), font_color=VIOLET, font_size=12, font="Helvetica-Bold",
    ))
layout.append_layout_element(demand_table.no_borders().set_padding_on_all_cells(6, 6, 6, 6))
layout.append_layout_element(Paragraph(
    "The blank form is on the next page. / CSV attached.",
    font_color=MUTED, font_size=10,
))
add_application(report)
report.append_file("applications.csv", (OUTPUT / "applications.csv").read_bytes())
PDF.write(what=report, where_to=OUTPUT / "output.pdf")
assert report.get_number_of_pages() == 2
print(f"{len(rows)} responses collected; {ready} available.")
