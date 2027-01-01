from pathlib import Path

from borb.pdf import (
    Chunk, ChunkWithURL, Document, Heading, HexColor, Page, Paragraph,
    PDF, Shape, Standard14Fonts, TableOfContents,
)

OUTPUT = Path(__file__).resolve().parent
sessions = [
    dict(day="THU / 18 JUNE", time="09:00", title="The art of building simply",
         speaker="Alex Rivera", room="Main hall", track="Keynote",
         details="A practical look at removing complexity before adding new features."),
    dict(day="THU / 18 JUNE", time="10:30", title="A calmer deployment pipeline",
         speaker="Sam Chen", room="Studio A", track="Engineering",
         details="Build a release process that is easy to understand and repeat."),
    dict(day="THU / 18 JUNE", time="13:30", title="Make your data tell a story",
         speaker="Taylor Brooks", room="Studio B", track="Data",
         details="Choose useful charts and turn messy observations into clear decisions."),
    dict(day="FRI / 19 JUNE", time="09:00", title="Designing for real teams",
         speaker="Morgan Lee", room="Main hall", track="Keynote",
         details="Make common tasks easier by learning how people actually work."),
    dict(day="FRI / 19 JUNE", time="11:00", title="Tests that earn their keep",
         speaker="Casey Patel", room="Studio A", track="Engineering",
         details="Start with the problems your users notice and keep tests meaningful."),
    dict(day="FRI / 19 JUNE", time="14:00", title="From prototype to production",
         speaker="Jordan Ellis", room="Studio B", track="Data",
         details="Turn a promising prototype into a small, reliable everyday service."),
]
days = list(dict.fromkeys(session["day"] for session in sessions))

WIDTH, HEIGHT = 595, 842
INK = HexColor("15283F")
BLUE = HexColor("0A7A86")
PALE = HexColor("EAF4F4")
SOFT = HexColor("F1F4F7")
WHITE = HexColor("FFFFFF")
MUTED = HexColor("526273")

def label(page, text, x, top, size=12, color=INK, bold=False, width=510):
    Chunk(text, font="Helvetica-Bold" if bold else "Helvetica",
          font_size=size, font_color=color).paint(
        (x, HEIGHT - top - size - 4, width, size + 4), page
    )

def block(page, x, top, width, height, color):
    Shape([(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
          fill_color=color, stroke_color=None).paint(
        (x, HEIGHT - top - height, width, height), page
    )

def body(page, text, x, top, width, height, size=13):
    Paragraph(text, font_size=size, font_color=INK).paint(
        (x, HEIGHT - top - height, width, height), page
    )

def footer(page, number):
    block(page, 40, 790, 515, 2, BLUE)
    label(page, "SIGNAL / 2026     TECH CONFERENCE", 40, 805, 10, MUTED)
    label(page, f"{number:02}", 530, 805, 10, MUTED, True, 25)

document = Document()

overview = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
document.append_page(overview)
block(overview, 0, 0, WIDTH, 195, INK)
block(overview, 40, 30, 66, 4, BLUE)
label(overview, "SIGNAL", 40, 52, 48, WHITE, True)
label(overview, "The human side of software.", 42, 116, 22, WHITE)
label(overview, "18-19 JUNE 2026  /  FICTIONAL EVENT", 42, 160, 12, WHITE, True)
label(overview, "At a glance", 40, 222, 28, INK, True)
label(overview, "Two days / Six sessions / Three rooms", 40, 262, 12, MUTED)

for index, day in enumerate(days):
    top = 295 + index * 205
    block(overview, 40, top, 515, 32, BLUE)
    label(overview, day, 52, top + 8, 12, WHITE, True)
    for row, session in enumerate(s for s in sessions if s["day"] == day):
        y = top + 38 + row * 47
        block(overview, 40, y, 515, 43, SOFT)
        label(overview, session["time"], 52, y + 13, 14, BLUE, True, 60)
        label(overview, session["title"], 126, y + 7, 13, INK, True, 348)
        label(overview, f'{session["speaker"]}  /  {session["room"]}',
              126, y + 24, 10, MUTED, width=420)

body(overview, "Open the session index on the next page to jump directly to a day's program.",
     40, 726, 515, 50, 12)
footer(overview, 1)

contents = TableOfContents(
    table_of_contents_title="Session index",
    table_of_contents_font_color=BLUE,
    table_of_contents_font_size=26,
)
document.append_page(contents)

for i, day in enumerate(days):
    page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
    document.append_page(page)
    block(page, 0, 0, WIDTH, 16, BLUE)
    label(page, "SIGNAL / SESSION PROGRAM", 40, 35, 11, MUTED, True)
    Heading(day, outline_level=0, font_size=26, font_color=INK).paint(
        (40, HEIGHT - 110, 515, 48), page
    )
    for row, session in enumerate(s for s in sessions if s["day"] == day):
        top = 140 + row * 194
        block(page, 40, top, 515, 175, PALE)
        block(page, 40, top, 7, 175, BLUE)
        label(page, f'{session["time"]}  /  {session["track"].upper()}',
              60, top + 15, 11, BLUE, True)
        Heading(session["title"], outline_level=1, font_size=20,
                font=Standard14Fonts.get("Helvetica-Bold"),
                font_color=INK, padding_top=1, padding_bottom=1).paint(
            (60, HEIGHT - top - 69, 485, 32), page
        )
        label(page, f'{session["speaker"]}  |  {session["room"]}',
              60, top + 72, 12, MUTED, True)
        body(page, session["details"], 60, top + 97, 470, 43)
        ChunkWithURL("Example session resource", "https://example.org/",
                     font_color=BLUE, font_size=11).paint(
            (60, HEIGHT - top - 160, 400, 18), page
        )
    footer(page, i + 3)

# Decorate the index after all headings have been collected.
block(contents, 0, 0, WIDTH, 16, BLUE)
label(contents, "SIGNAL / FIND YOUR SESSION", 40, 35, 11, MUTED, True)
body(contents, "Select a title to open its day\'s program, or browse using the navigation panel.",
     60, 390, 475, 76, 15)
footer(contents, 2)

assert len(days) == 2 and len(sessions) == 6
assert document.get_number_of_pages() == 4
PDF.write(what=document, where_to=OUTPUT / "output.pdf")
print("Created a four-page Signal program from", len(sessions), "sessions.")
