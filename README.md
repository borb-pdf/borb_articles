# ![borb logo](logo/borb_square_64_64.png) borb articles

Learn to solve real problems with Python and borb. Each article starts with a goal, explains the steps in everyday language, and ends with a downloadable PDF. The examples are self-contained and use fictional or reproducible data. The document examples use borb’s page layouts and tables; sample photographs from Unsplash are included locally with their sources credited. None requires a paid borb add-on or a paid service.

## Get started

Use Python 3.10 or later. These articles were prepared against [borb master at `71a4672`](https://github.com/borb-pdf/borb/tree/71a46722a1ea1f092175c1283e678a219370822e), which includes recent features such as attachments, sparklines and Mermaid diagrams. To reproduce the tested version before those changes are available in a released package, install directly from that revision:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install "borb"
```

On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1`. Once a release includes the features an article uses, you can install the released package with `python -m pip install --upgrade borb` instead. See [borb's license information](https://github.com/borb-pdf/borb#-license) for details on the library's AGPL and commercial licensing.

Each article lists only the extra Python libraries required for its example. Install those before running its code. To install the extra libraries for the complete collection, use `python -m pip install -r requirements-examples.txt`. No API keys or online data services are required.

## Start here: beginner articles

These five short projects assume only basic Python. You do not need any extra libraries or prior knowledge of PDFs. Each explains the purpose of the code, how the layout fits together, and how to adapt the example to your own data.

| Article | Difficulty | Estimated time |
| --- | --- | --- |
| [26: Generate a simple consulting invoice in Python](26/README.md) | Beginner | 10–15 minutes |
| [27: Turn a spreadsheet into a printable contact directory](27/README.md) | Beginner | 10–15 minutes |
| [28: Assemble a meeting handout from existing PDFs](28/README.md) | Beginner | 10–15 minutes |
| [29: Welcome every new volunteer with a personalized letter](29/README.md) | Beginner | 10–15 minutes |
| [30: Find the right support note in a folder of PDFs](30/README.md) | Beginner | 15–20 minutes |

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
| [13: Choose the best supplier from incoming quotations](13/README.md) | Intermediate | 25–35 minutes |
| [14: Turn property listings into ready-to-share brochures](14/README.md) | Intermediate | 25–35 minutes |
| [15: Assemble an executive board meeting pack with Python](15/README.md) | Intermediate | 30–40 minutes |
| [16: Turn an API specification into a developer handbook](16/README.md) | Intermediate | 25–40 minutes |
| [17: A museum exhibit on a single page](17/README.md) | Intermediate | 20–30 minutes |
| [18: The branding compliance report](18/README.md) | Intermediate | 35–45 minutes |
| [20: How to test document-generation software](20/README.md) | Intermediate | 35–45 minutes |
| [21: Mapping business performance across the United States](21/README.md) | Intermediate | 25–35 minutes |
| [22: Building printable Python workbooks](22/README.md) | Intermediate | 25–35 minutes |
| [23: From a photo folder to a photographer's portfolio](23/README.md) | Intermediate | 30–40 minutes |
| [24: A personal cookbook from structured recipes](24/README.md) | Intermediate | 30–40 minutes |
| [25: Making report generation faster without changing a pixel](25/README.md) | Advanced | 30–45 minutes |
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

The code blocks in the README use the exact same source as the numbered snippets. This avoids having to maintain two different code examples. After editing, run the example again and regenerate its preview with the command above.

## Learn more

Check out the [borb library](https://github.com/borb-pdf/borb) and [borb examples](https://github.com/borb-pdf/borb_examples) for the next project.
