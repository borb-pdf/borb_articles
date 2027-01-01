# ![borb logo](../logo/borb_square_64_64.png) article 06: A product catalog that never goes out of date

**Difficulty:** Intermediate  
**Other libraries needed:** `Pillow`  
**Time to complete:** 30–45 minutes  
**What you will learn:** CSV inventory, product photography, grouping and sorting, nested tables, pagination, price and availability

## What we are going to build

Small teams need to share attractive product ranges with buyers. Stock changes frequently, though, and maintaining a manually designed PDF means having to update the same prices and availability in several places.

This example builds the fictional Alder & Coast lifestyle catalog from one inventory file and real sample photos from Unsplash. Borb arranges each product card inside a two-column table and starts a fresh page every four products. The next price or stock update needs only a new CSV.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "Pillow"
```

The brand, products, prices and inventory are fictional. The bundled photos are illustrative only; they are not photographs of Alder & Coast products and do not imply any endorsement. See [photo credits and sources](photos/CREDITS.md). The photos were resized and cropped for this layout and are included so the example can run offline. All prices are shown in euros; no tax or shipping calculation is implied.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Load a product range

We keep the information needed for a card in one place. Prices are stored as whole cents, which avoids rounding surprises. Sorting the input makes the order of the generated catalog stable and predictable.

[`snippet_06_01.py`](snippet_06_01.py)

```python
from pathlib import Path
import csv
from collections import defaultdict

from borb.pdf import (
    Chunk, Document, FixedColumnWidthTable, HexColor, Image, LayoutElement,
    Page, Paragraph, PDF, SingleColumnLayout, Space, Table,
)

HERE = Path(__file__).resolve().parent
with (HERE / "products.csv").open(newline="", encoding="utf-8") as file:
    products = list(csv.DictReader(file))

groups = defaultdict(list)
for item in products:
    item["price_cents"] = int(item["price_cents"])
    item["in_stock"] = int(item["in_stock"])
    assert item["price_cents"] >= 0 and item["in_stock"] >= 0
    groups[item["category"]].append(item)

for items in groups.values():
    items.sort(key=lambda item: item["sku"])

def price(cents):
    euros, remainder = divmod(cents, 100)
    return f"EUR {euros}.{remainder:02d}"
```

### Step 2: Use real product photographs

Each CSV row points to an included photograph. We make an Image of the same size for every product so the cards look consistent. The image files come from Unsplash and the script does not need to draw any artwork or fetch images while it runs.

[`snippet_06_02.py`](snippet_06_02.py)

```python
def product_photo(item):
    # The CSV identifies a real photograph bundled with this example.
    return Image(HERE / item["photo"], size=(220, 133),
                 horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE)
```

### Step 3: Build the layout for a collection page

The catalog uses a dark green heading, generous white space and a compact footer. A page layout arranges the heading and later the product grid one after another. Margins define the amount of white space around the page.

[`snippet_06_03.py`](snippet_06_03.py)

```python
INK = HexColor("233F39")
MUTED = HexColor("62756F")
PALE = HexColor("F4F4ED")
WHITE = HexColor("FFFFFF")
document = Document()


def text(value, size=11, color=INK, bold=False, **style):
    return Paragraph(str(value), font_size=size, font_color=color,
                     font="Helvetica-Bold" if bold else "Helvetica", **style)


def collection_page(category):
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_left=38, margin_right=38,
                                margin_top=38, margin_bottom=38)
    layout.append_layout_element(text("A L D E R   &   C O A S T", 13, MUTED, True))
    layout.append_layout_element(text(f"{category} collection", 32, INK, True))
    layout.append_layout_element(text("TRADE CATALOG / JANUARY 2027 EDITION", 10, MUTED,
                                      margin_top=4, margin_bottom=10))
    return layout
```

### Step 4: Create a reusable product card

Each product card is a small table with a photograph, name, description, stock and price. The picture and description span both columns; the price and availability share the bottom row. Their positions and row heights are calculated by borb.

[`snippet_06_04.py`](snippet_06_04.py)

```python
def product_card(item):
    # One row for the image and a short row for each piece of product information.
    card = FixedColumnWidthTable(number_of_rows=5, number_of_columns=2,
                                 background_color=PALE)
    for element in (product_photo(item), text(item["sku"], 9, MUTED, True),
                    text(item["name"], 16, INK, True), text(item["description"], 11, MUTED)):
        card.append_layout_element(Table.TableCell(
            element, column_span=2, padding_left=8, padding_right=8,
            padding_top=5, padding_bottom=5))
    available = item["in_stock"] > 0
    status = f'{item["in_stock"]} IN STOCK' if available else "OUT OF STOCK"
    card.append_layout_element(Table.TableCell(
        text(status, 9, INK, True), background_color=HexColor("DCEBDF" if available else "F3DFD2"),
        padding_left=8, padding_right=8, padding_top=8, padding_bottom=8))
    card.append_layout_element(Table.TableCell(
        text(price(item["price_cents"]), 12, INK, True,
             text_alignment=LayoutElement.TextAlignment.RIGHT),
        padding_left=5, padding_right=8, padding_top=8, padding_bottom=8))
    return card.no_borders()
```

### Step 5: Paginate automatically and write the catalog

We make room for four products per page and add the cards to a table with two equal-width columns. Cell padding leaves a gap between cards. When a product is added to the CSV, the program creates another page instead of squeezing the new entry into an existing page.

[`snippet_06_05.py`](snippet_06_05.py)

```python
page_number = 0
for category, items in sorted(groups.items()):
    for start in range(0, len(items), 4):
        page_number += 1
        layout = collection_page(category)
        batch = items[start:start + 4]
        grid = FixedColumnWidthTable(number_of_rows=(len(batch) + 1) // 2,
                                     number_of_columns=2)
        for item in batch:
            grid.append_layout_element(Table.TableCell(
                product_card(item), padding_left=6, padding_right=6,
                padding_top=7, padding_bottom=7))
        if len(batch) % 2:
            grid.append_layout_element(Space(size=(1, 1)))
        layout.append_layout_element(grid.no_borders())
        layout.append_layout_element(text(
            f"Sample photos and fictional prices / Stock subject to change / PAGE {page_number:02d}",
            9, MUTED))

PDF.write(what=document, where_to=HERE / "output.pdf")
assert document.get_number_of_pages() == page_number
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Run the script to create `output.pdf`. The first page contains the Desk collection and the second contains Travel; further categories or items produce more pages automatically. The availability labels and prices match `products.csv`. Change a stock value to zero and rerun to see the availability label change.

## Take it further

Replace the bundled sample photos with photographs of your own inventory. Add extra CSV fields for dimensions, color variations or product detail URLs. A larger inventory can use a separate price-list edition with a denser layout.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
