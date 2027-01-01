from pathlib import Path
from borb.pdf import (
    Document, DropDownList, FixedColumnWidthTable, Heading, HexColor,
    LayoutElement, Mermaid, Page, Paragraph, PDF, SingleColumnLayout, Table,
    TableOfContents, TextBox,
)

HERE = Path(__file__).resolve().parent
INK = HexColor("203B4C")
TEAL = HexColor("087D78")
LIGHT = HexColor("E9F4F2")
GREY = HexColor("687A83")
WHITE = HexColor("FFFFFF")
MINT = HexColor("B6E5DD")

document = Document()
cover = Page()
contents = TableOfContents(table_of_contents_title="Your first-week handbook",
                          table_of_contents_font_color=TEAL,
                          table_of_contents_font_size=25)
plan = Page()
access = Page()
checkin = Page()
for page in (cover, contents, plan, access, checkin):
    document.append_page(page)


def text(value, size=12, color=INK, bold=False, **style):
    return Paragraph(str(value), font_size=size, font_color=color,
                     font="Helvetica-Bold" if bold else "Helvetica", **style)


def cell(element, shade=None, padding=10):
    return Table.TableCell(element, background_color=shade,
                           padding_left=padding, padding_right=padding,
                           padding_top=padding, padding_bottom=padding)


def page_layout(page):
    return SingleColumnLayout(page, margin_top=40, margin_bottom=40,
                              margin_left=40, margin_right=40)


def chapter(page, title, subtitle):
    layout = page_layout(page)
    layout.append_layout_element(text("NORTHLINE STUDIO / START HERE", 10, TEAL, True))
    layout.append_layout_element(Heading(title, font_size=26, font_color=INK, outline_level=0))
    layout.append_layout_element(text(subtitle, 13, TEAL,
                                      border_color=TEAL, border_width_bottom=1, padding_bottom=12))
    return layout


def footer(layout, number):
    layout.append_layout_element(text(
        f"NORTHLINE STUDIO / TEAM HANDBOOK / FICTIONAL EXAMPLE / PAGE {number}", 9, GREY))
