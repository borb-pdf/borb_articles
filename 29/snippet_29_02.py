document = Document()
for volunteer in volunteers:
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_top=64, margin_bottom=56,
                                margin_left=60, margin_right=60)
