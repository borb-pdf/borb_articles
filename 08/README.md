# ![borb logo](../logo/borb_square_64_64.png) article 08: Make the first week easier with an interactive handbook

**Difficulty:** Intermediate  
**Other libraries needed:** `Pillow`, `mermaidx>=0.11.4,<0.12`  
**Time to complete:** 30–45 minutes  
**What you will learn:** employee onboarding, document navigation, headings, Mermaid flowcharts, fillable form fields, checklists

## What we are going to build

A new colleague starts on Monday. They need a schedule, a clear way to request help, and somewhere to record their first-week progress. Sending a collection of separate documents makes it easy to lose track of the next task.

This example creates a fictional Northline Studio onboarding handbook. It opens with a friendly first-week roadmap, includes a clickable contents page and a simple account-access flowchart, and finishes with a checklist and text field that the reader can fill in using a compatible PDF viewer. The handbook is self-contained and can also be printed.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "Pillow" "mermaidx>=0.11.4,<0.12"
```

Use the GitHub version of borb described in the [setup instructions](../README.md#get-started) until the recently added features in this example are available in a released package.

The company and policies are invented. Mermaid needs the free local rendering package listed above; no online conversion service is used. A viewer with PDF form support (such as desktop Acrobat Reader) is needed to edit and save the checklist; browser preview support varies. This example does not collect or transmit the answers.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Prepare a shared design and a five-page document

We make five pages in their intended order, one of which is a special contents page. Each regular page gets a SingleColumnLayout with the same margins. The color palette, text styles and cell padding keep the handbook consistent without having to measure the position of each item.

The page objects are appended in their final order, including the `TableOfContents` on page two. The `text` and `cell` functions create ordinary paragraphs and table cells while centralizing their style; they also accept overrides so the same helper can make a title, body line or colored notice. The chapter helper attaches a layout to a supplied page and adds a `Heading`, not just a large paragraph, which is why the chapter will appear as a link in the contents.

[`snippet_08_01.py`](snippet_08_01.py)

```python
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
```

### Step 2: Create the welcome roadmap

The first page shows the overall journey before diving into details. Two tables organize the large welcome banner and the numbered milestones. A number cell spans two rows so the title and description can sit next to it.

The roadmap uses two columns and two rows per milestone. With `row_span=2`, one numbered cell extends over the title and supporting description next to it. We add the milestone's three elements consecutively; borb finds the next available cell, including the space already occupied by the spanning number. The same template works for each milestone instead of manually placing three boxes.

[`snippet_08_02.py`](snippet_08_02.py)

```python
layout = page_layout(cover)
hero = FixedColumnWidthTable(number_of_rows=3, number_of_columns=1,
                             background_color=INK)
hero.append_layout_element(cell(text("N O R T H L I N E    S T U D I O", 14, MINT, True), padding=16))
hero.append_layout_element(cell(text("Welcome to your first week.", 38, WHITE, True), padding=16))
hero.append_layout_element(cell(text(
    "A simple plan for finding your feet, getting access and meeting the people who will help you succeed.",
    13, WHITE), padding=16))
layout.append_layout_element(hero.no_borders())
layout.append_layout_element(text("YOUR FIRST-WEEK ROADMAP", 11, TEAL, True))

roadmap = FixedColumnWidthTable(number_of_rows=6, number_of_columns=2,
                                column_widths=[17, 83])
for number, title, detail in [
    ("01", "Get settled", "Meet your buddy, check your schedule and get your equipment."),
    ("02", "Get connected", "Request the accounts you need and confirm the security steps."),
    ("03", "Make a first contribution", "Choose a small task with your buddy and review what you learned."),
]:
    roadmap.append_layout_element(Table.TableCell(
        text(number, 31, TEAL, True), background_color=LIGHT, row_span=2,
        padding_left=10, padding_right=10, padding_top=10, padding_bottom=10))
    roadmap.append_layout_element(cell(text(title, 18, INK, True), LIGHT, 10))
    roadmap.append_layout_element(cell(text(detail, 12), LIGHT, 10))
layout.append_layout_element(roadmap.no_borders())
layout.append_layout_element(text("How to use this handbook", 18, INK, True))
layout.append_layout_element(text(
    "Use the contents on page 2 to jump to a chapter. Fill in the check-in on the last page and save a personal copy.", 12))
footer(layout, 1)
```

### Step 3: Write the first-week plan

The first chapter explains a practical schedule for the week. We use borb’s Heading for the chapter title; the contents page collects these headings and builds links to the right pages. A table with alternating row colors keeps the weekdays and tasks aligned.

Each tuple in `schedule` contains the day, heading and one explanatory sentence. The table must have twice as many rows as the list because each day has a title and detail. The day marker spans both rows. Choosing the background with the index lets both rows of one day share a color and alternate against the next day. The last paragraph is a highlighted tip with padding inside its colored area, not another row of the schedule.

[`snippet_08_03.py`](snippet_08_03.py)

```python
layout = chapter(plan, "Get settled", "A suggested schedule for the first five days")
schedule = [
    ("MON", "Meet your buddy", "Pick up equipment, meet the team and agree on your first week's priorities."),
    ("TUE", "Learn the toolkit", "Walk through the project boards and complete your account setup."),
    ("WED", "Shadow a teammate", "Observe a planning session and ask how work moves through the team."),
    ("THU", "Try a small task", "Choose a low-risk first contribution and get feedback from your buddy."),
    ("FRI", "Reflect together", "Review the checklist, discuss open questions and choose next week's goal."),
]
week = FixedColumnWidthTable(number_of_rows=len(schedule) * 2, number_of_columns=2,
                             column_widths=[18, 82])
for i, (day, title, detail) in enumerate(schedule):
    shade = LIGHT if i % 2 == 0 else WHITE
    week.append_layout_element(Table.TableCell(
        text(day, 15, TEAL, True), background_color=shade, row_span=2,
        padding_left=10, padding_right=10, padding_top=10, padding_bottom=10))
    week.append_layout_element(cell(text(title, 18, INK, True), shade, 8))
    week.append_layout_element(cell(text(detail, 11), shade, 8))
layout.append_layout_element(week.no_borders())
layout.append_layout_element(text("BUDDY TIP / Agree on one short check-in each day; no question is too small.",
                                  11, WHITE, True, background_color=INK,
                                  padding_top=12, padding_bottom=12, padding_left=12, padding_right=12))
footer(layout, 3)
```

### Step 4: Illustrate the access-request process

A flowchart often explains a branching process more quickly than a long written policy. Mermaid lets us express the steps as a few lines of text. Borb renders it locally as part of the page; readers can also follow the plain-language steps below the picture.

Mermaid describes a drawing as text: `A[...]` names a box, braces describe a decision, and arrows connect the steps. `flowchart TD` asks the renderer to lay the flow out from top to bottom. The `Mermaid` layout element uses the diagram text and requested size; there is no need to calculate the positions of the boxes or arrows. The simple request/activate/verify table underneath gives a reader the same process in plain words.

[`snippet_08_04.py`](snippet_08_04.py)

```python
layout = chapter(access, "Get connected", "A simple route from a request to usable access")
layout.append_layout_element(text(
    "Start with your buddy. Request only the accounts needed for your role. Confirm that your access works before beginning a task.", 13))

diagram = """flowchart TD
    A[Agree tools and request access] --> B{Approved?}
    B -->|Yes| C[Activate and verify]
    B -->|No| D[Ask buddy]
    D --> A
"""
layout.append_layout_element(Mermaid(diagram, size=(235, 300),
                                     horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE))
steps = FixedColumnWidthTable(number_of_rows=3, number_of_columns=2,
                              column_widths=[23, 77])
for title, detail in [
    ("Request", "Ask your buddy which tools your role actually needs."),
    ("Activate", "Use the invitation from the approved account owner."),
    ("Verify", "Check that you can open the shared project and report any issue."),
]:
    steps.append_layout_element(cell(text(title, 13, TEAL, True), LIGHT))
    steps.append_layout_element(cell(text(detail, 11), LIGHT))
layout.append_layout_element(steps.no_borders())
footer(layout, 4)
```

### Step 5: Add the first-week check-in and save the handbook

The form fields and text are ordinary layout elements, so we add them to the checklist table and page layout just like paragraphs. Each status menu and text field receives its own name. Choose Open, Done or Need help for each milestone. After adding the chapters, we refresh the contents to ensure it has all the headings and save the complete handbook.

`TextBox` provides a place to type a name or priority, while `DropDownList` offers three allowed responses for each milestone.

Each `field_name` is distinct, so a reader can store separate answers even though the fields look similar. Giving both the value and default value as Open makes the initial selection explicit. They are elements like the other contents; the checklist table places each control next to its label.

After the last chapter, refreshing the contents brings all headings up to date before we write the five pages.

[`snippet_08_05.py`](snippet_08_05.py)

```python
layout = chapter(checkin, "First-week check-in", "Complete with your buddy before the Friday review")
layout.append_layout_element(text("Your name", 13, INK, True, margin_bottom=4))
layout.append_layout_element(TextBox(field_name="employee_name", font_size=12,
                                     padding_top=5, padding_bottom=5,
                                     border_color=TEAL, background_color=WHITE))
layout.append_layout_element(text("Milestones", 19, INK, True))
milestones = [
    ("buddy", "Met my buddy and agreed on a check-in schedule"),
    ("equipment", "Received the equipment needed for my role"),
    ("access", "Requested and confirmed account access"),
    ("planning", "Attended a team planning session"),
    ("first_task", "Completed or agreed on a first contribution"),
]
checklist = FixedColumnWidthTable(number_of_rows=len(milestones) + 1,
                                  number_of_columns=2, column_widths=[72, 28])
checklist.append_layout_element(cell(text("MILESTONE", 10, WHITE, True), TEAL))
checklist.append_layout_element(cell(text("CHOOSE STATUS", 10, WHITE, True), TEAL))
for name, label in milestones:
    checklist.append_layout_element(cell(text(label, 12), LIGHT))
    checklist.append_layout_element(cell(DropDownList(
        options=["Open", "Done", "Need help"], field_name=name,
        value="Open", default_value="Open", font_size=11,
        border_color=TEAL, background_color=WHITE,
        padding_top=5, padding_bottom=5), LIGHT))
layout.append_layout_element(checklist.no_borders())
layout.append_layout_element(text("Next week's priority", 15, INK, True, margin_bottom=4))
layout.append_layout_element(TextBox(field_name="next_priority", font_size=12,
                                     padding_top=5, padding_bottom=5,
                                     border_color=TEAL, background_color=WHITE))
layout.append_layout_element(text(
    "Save your completed copy for your check-in, or print this page and fill it in by hand. Keep feedback and personal details in your organization's approved channels.",
    12, GREY))
footer(layout, 5)

# The contents page gathers the chapter headings and links automatically.
contents.refresh(document)
PDF.write(what=document, where_to=HERE / "output.pdf")
assert document.get_number_of_pages() == 5
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf`. Page 1 is the welcome roadmap, page 2 lists the chapter titles and their navigation links, pages 3 and 4 explain the plan and access workflow, and page 5 is the first-week check-in. Try clicking the contents entries and, in a compatible PDF viewer, choosing a milestone status and filling the name and next-priority fields. Print the last page if you prefer a paper checklist.

## Take it further

Read the first-week milestones from a real onboarding schedule. Add role-specific chapters and use the same style for each department. Keep confidential HR data out of a distributed handbook; provide a separate secure channel for feedback.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
