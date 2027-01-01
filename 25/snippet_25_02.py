def block(page, x, top, width, height, color):
    Shape([(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
          fill_color=color, stroke_color=None).paint((x, 842-top-height, width, height), page)


def label(page, value, x, top, width, size=11, color=INK, bold=False):
    Chunk(str(value), font_size=size, font_color=color,
          font="Helvetica-Bold" if bold else "Helvetica").paint((x, 842-top-size, width, size), page)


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
    chart = Chart(plt, size=(272, 80))
    plt.close(fig)
    return chart


def generate_report(destination, reuse, data=rows):
    document = Document()
    repeated_notes = {}
    shared_chart = summary_chart(data) if reuse else None
    for first in range(0, len(data), ROWS_PER_PAGE):
        page = Page()
        document.append_page(page)
        block(page, 0, 0, 595, 96, INK)
        label(page, "FIELDNOTES / OPERATIONS", 48, 24, 499, 10, WHITE, True)
        label(page, "Operations status register", 48, 44, 499, 25, WHITE, True)
        label(page, "REGISTER OVERVIEW", 48, 113, 237, 9, MUTED, True)
        label(page, f"{len(data)} records", 48, 133, 237, 20, INK, True)
        label(page, "Report-wide status counts", 48, 163, 237, 10, MUTED)
        chart = shared_chart if shared_chart is not None else summary_chart(data)
        chart.paint((276, 842-194, 272, 80), page)
        label(page, "RECORD", 48, 205, 111, 9, MUTED, True)
        label(page, "STATUS", 161, 205, 79, 9, MUTED, True)
        label(page, "REVIEW NOTE", 249, 205, 297, 9, MUTED, True)
        for i, (reference, note, state) in enumerate(data[first:first+ROWS_PER_PAGE]):
            top = 225 + i * 46
            if i % 2 == 0:
                block(page, 42, top-4, 511, 44, PALE)
            label(page, reference, 48, top, 111, 10, INK, True)
            label(page, state, 161, top, 79, 10, MUTED)
            if reuse:
                # Identical note text and styling always have the same box size.
                if note not in repeated_notes:
                    repeated_notes[note] = note_element(note)
                paragraph = repeated_notes[note]
            else:
                paragraph = note_element(note)
            paragraph.paint((249, 842-top-39, 297, 39), page)
        label(page, f"PAGE {first//ROWS_PER_PAGE+1:02d}", 48, 812, 499, 9, MUTED)
    PDF.write(what=document, where_to=destination)
