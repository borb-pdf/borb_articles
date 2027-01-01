# ![borb logo](logo/borb_square_64_64.png) borb articles

Learn to solve real problems with Python and borb. Each article starts with a goal, explains the steps in everyday language, and ends with a downloadable PDF. The examples are self-contained and use fictional or reproducible data. The document examples use borb’s page layouts and tables; sample photographs from Unsplash are included locally with their sources credited. None requires a paid borb add-on or a paid service.

## Get started

Use Python 3.10 or later. The complete collection was tested against [borb master at `06c1b8e`](https://github.com/borb-pdf/borb/tree/06c1b8e0a37beb9eabdaf8ceee4abf2054a6bee8). Until the next release includes attachments, sparklines, Mermaid diagrams, table extraction and digital signatures, install that tested revision directly from GitHub:

```bash
git clone https://github.com/borb-pdf/borb_articles.git
cd borb_articles
python -m venv .venv
source .venv/bin/activate
python -m pip install "borb @ git+https://github.com/borb-pdf/borb.git@06c1b8e0a37beb9eabdaf8ceee4abf2054a6bee8"
```

On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1`. (The examples that run Ghostscript expect its executable to be available as `gs`.) If you are starting with articles 26–30, the released borb 3.1.0 package is also sufficient: use `python -m pip install "borb==3.1.0"` instead. Once the new features are included in a release, you can install the released package with `python -m pip install --upgrade borb`. See [borb's license information](https://github.com/borb-pdf/borb#-license) for details on the library's AGPL and commercial licensing.

Each article lists only the extra Python libraries required for its example. Install those before running its code. To install the extra libraries for the complete collection, use `python -m pip install -r requirements-examples.txt`. No API keys or online data services are required. All PDF creation and reading uses borb; the visual comparisons in articles 20 and 25 also need Ghostscript and use Pillow to inspect the rendered PNGs.

## Start here: beginner articles

These five short projects assume only basic Python. You do not need any extra libraries or prior knowledge of PDFs. Each explains the purpose of the code, how the layout fits together, and how to adapt the example to your own data.

| Article | Difficulty | Estimated time |
| --- | --- | --- |
| [26: Generate a simple consulting invoice in Python](26/README.md) | Beginner | 10–15 minutes |
| [27: Turn a spreadsheet into a printable contact directory](27/README.md) | Beginner | 10–15 minutes |
| [28: Assemble a meeting handout from existing PDFs](28/README.md) | Beginner | 10–15 minutes |
| [29: Welcome every new volunteer with a personalized letter](29/README.md) | Beginner | 10–15 minutes |
| [30: Find the right support note in a folder of PDFs](30/README.md) | Beginner | 15–20 minutes |

## Where to go next

- Start with a business document: [26: Consulting invoice](26/README.md), then [03: Quotation generator](03/README.md) and [01: Monthly business review](01/README.md).
- Start with existing PDFs: [28: Meeting handout](28/README.md), then [30: Search support notes](30/README.md), [31: Extract supplier invoices](31/README.md), [02: Evidence pack](02/README.md) and [20: Test document-generation software](20/README.md).
- Build a reusable workflow: [29: Personalized letters](29/README.md), then [04: Event tickets and badges](04/README.md), [06: Product catalog](06/README.md) and [12: Interactive application form](12/README.md) and [32: Digitally sign a delivery record](32/README.md).

Beginner articles assume basic Python. Intermediate articles combine data processing and several layout elements. Advanced articles involve larger multi-stage workflows, writing a custom collector or carefully measuring and verifying output.

## Articles

<!-- INDEX_START -->
| Article | Difficulty | Estimated time |
| --- | --- | --- |
| [01: The automated monthly business review](01/README.md) | Intermediate | 30–45 minutes |
| [02: The self-contained audit evidence pack](02/README.md) | Intermediate | 25–35 minutes |
| [03: A quotation generator for personalized proposals](03/README.md) | Intermediate | 25–35 minutes |
| [04: Running an event with Python](04/README.md) | Intermediate | 25–40 minutes |
| [05: Run a warehouse from one inventory file](05/README.md) | Intermediate | 25–35 minutes |
| [06: A product catalog that never goes out of date](06/README.md) | Intermediate | 30–45 minutes |
| [07: Create certificates that point back to a record](07/README.md) | Intermediate | 20–30 minutes |
| [08: Make the first week easier with an interactive handbook](08/README.md) | Intermediate | 30–45 minutes |
| [09: A conference program that updates itself](09/README.md) | Intermediate | 30–40 minutes |
| [10: A scientific poster from reproducible data](10/README.md) | Intermediate | 35–50 minutes |
| [12: Replace paperwork with a digital application workflow](12/README.md) | Advanced | 35–45 minutes |
| [13: Choose the best supplier from incoming quotations](13/README.md) | Advanced | 40–55 minutes |
| [14: Turn property listings into ready-to-share brochures](14/README.md) | Intermediate | 25–35 minutes |
| [15: Assemble an executive board meeting pack with Python](15/README.md) | Advanced | 45–60 minutes |
| [16: Turn an API specification into a developer handbook](16/README.md) | Intermediate | 25–40 minutes |
| [17: A museum exhibit on a single page](17/README.md) | Intermediate | 20–30 minutes |
| [18: The branding compliance report](18/README.md) | Advanced | 45–60 minutes |
| [20: How to test document-generation software](20/README.md) | Intermediate | 35–45 minutes |
| [21: Mapping business performance across the United States](21/README.md) | Intermediate | 25–35 minutes |
| [22: Building printable Python workbooks](22/README.md) | Intermediate | 25–35 minutes |
| [23: From a photo folder to a photographer's portfolio](23/README.md) | Intermediate | 30–40 minutes |
| [24: A personal cookbook from structured recipes](24/README.md) | Intermediate | 30–40 minutes |
| [25: Making report generation faster without changing a pixel](25/README.md) | Advanced | 30–45 minutes |
| [31: Turn supplier PDF invoices into an exception report](31/README.md) | Intermediate | 25–35 minutes |
| [32: Turn a delivery record into a digitally signed PDF](32/README.md) | Intermediate | 25–35 minutes |
<!-- INDEX_END -->

## Run an article

Open an article's README first. Then, from the article directory:

```bash
cd 01
python main.py
```

The `snippet_XX_YY.py` files correspond to the numbered steps; they are consecutive parts of the same program, not individually executable scripts. The included `main.py` combines them in order so that you can run the complete example. Every article writes `output.pdf` and explains any additional files it creates. Preview images are captured from this PDF, not drawn separately.

## Regenerate a preview

Install [Ghostscript](https://ghostscript.com/) (make sure `gs` is on your PATH) and Pillow (`python -m pip install Pillow`). The included `format_picture.py` is the same script used by the [official borb examples repository](https://github.com/borb-pdf/borb-examples/blob/86999fde943b14071be3c23d41f95fa85eb39d27/format_picture.py), unchanged. It creates a black-framed 512 DPI preview of the first page. For these projects, the `--full-page` flag shows the entire first page instead of just the top half:

```bash
python format_picture.py 01/output.pdf 01/preview.png --full-page
```

The PDF itself contains the remaining pages, if applicable. PDF interaction such as 3D models and forms requires a viewer that supports those features; the preview is a still image.

## Update an article

Edit its numbered snippets and `article.json`, then regenerate the readable README and the runnable program together:

```bash
python make_article.py 01
```

The code blocks in the README use the exact same source as the numbered snippets. This avoids having to maintain two different code examples. After editing, run the example again and regenerate its preview with the command above. Read [the authoring guide](ARTICLE_SPEC.md) for the tutorial conventions. To validate the entire collection, install the example dependencies and Ghostscript and run `python check_articles.py --run`. GitHub Actions runs the same check for changes to the collection.

## Learn more

Check out the [borb library](https://github.com/borb-pdf/borb) and [borb examples](https://github.com/borb-pdf/borb_examples) for the next project.
