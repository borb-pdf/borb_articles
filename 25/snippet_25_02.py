def note_element(value):
    return Paragraph(value, font_size=10, font_color=INK)


def summary_chart(data):
    # The same report-wide summary is shown on every page.
    names = ["Ready", "Follow-up", "Scheduled"]
    counts = [sum(state == name for _, _, state in data) for name in names]
    fig, ax = plt.subplots(figsize=(3.4, 1.0), dpi=150)
    ax.barh(names[::-1], counts[::-1], color=["#8AB4BC", "#657888", "#137F82"])
    ax.set_xlim(0, max(counts) * 1.1 + 1)
    ax.tick_params(axis="both", labelsize=7, length=0)
    ax.spines[["top", "right", "left", "bottom"]].set_visible(False)
    fig.subplots_adjust(left=.25, right=.95, top=.97, bottom=.18)
    chart = Chart(plt, size=(244, 72))
    plt.close(fig)
    return chart


def generate_report(destination, reuse, data=rows):
    document = Document()
    repeated_notes = {}
    shared_chart = summary_chart(data) if reuse else None
    for first in range(0, len(data), ROWS_PER_PAGE):
        page = Page()
        document.append_page(page)
        layout = SingleColumnLayout(page, margin_top=36, margin_bottom=36,
                                    margin_left=48, margin_right=48)
        layout.append_layout_element(Paragraph("FIELDNOTES / OPERATIONS",
            font="Helvetica-Bold", font_size=10, font_color=TEAL, margin_bottom=5))
        layout.append_layout_element(Paragraph("Operations status register",
            font="Helvetica-Bold", font_size=25, font_color=INK, margin_top=5,
            margin_bottom=12))

        overview = FixedColumnWidthTable(1, 2, column_widths=[45, 55], margin_bottom=10)
        summary = FixedColumnWidthTable(2, 1)
        summary.append_layout_element(Paragraph(f"{len(data)} records",
            font_size=20, font="Helvetica-Bold", font_color=INK))
        summary.append_layout_element(Paragraph("Report-wide status counts",
            font_size=10, font_color=MUTED))
        overview.append_layout_element(summary.no_borders().set_padding_on_all_cells(2, 0, 0, 2))
        overview.append_layout_element(shared_chart if shared_chart is not None
                                       else summary_chart(data))
        layout.append_layout_element(overview.no_borders().set_padding_on_all_cells(4, 4, 4, 4))

        records = data[first:first + ROWS_PER_PAGE]
        table = FixedColumnWidthTable(len(records) + 1, 3,
                                      column_widths=[20, 17, 63], margin_bottom=10)
        for label in ("RECORD", "STATUS", "REVIEW NOTE"):
            table.append_layout_element(Paragraph(label, font="Helvetica-Bold",
                font_size=9, font_color=MUTED))
        for reference, note, state in records:
            table.append_layout_element(Paragraph(reference, font_size=10,
                font="Helvetica-Bold", font_color=INK))
            table.append_layout_element(Paragraph(state, font_size=10, font_color=MUTED))
            if reuse:
                # The note always has the same text, style and available width.
                if note not in repeated_notes:
                    repeated_notes[note] = note_element(note)
                paragraph = repeated_notes[note]
            else:
                paragraph = note_element(note)
            table.append_layout_element(paragraph)
        layout.append_layout_element(table.no_borders().striped(WHITE, PALE)
                                     .set_padding_on_all_cells(6, 5, 5, 6))
        layout.append_layout_element(Paragraph(f"PAGE {first//ROWS_PER_PAGE+1:02d}",
            font_size=9, font_color=MUTED))

    assert document.get_number_of_pages() == (len(data) + ROWS_PER_PAGE - 1) // ROWS_PER_PAGE
    PDF.write(what=document, where_to=destination)
