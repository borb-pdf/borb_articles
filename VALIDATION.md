# Verification report

The original 23 articles were executed against borb master `71a46722a1ea1f092175c1283e678a219370822e` on Python 3.12. All produced a readable `output.pdf` in a fresh directory. The primary outputs contain 57 pages, in addition to supporting sample PDFs. Article numbers remain stable; 11 and 19 are not part of this checkout.

Every numbered snippet is included verbatim in its README and the combined `main.py`. All preview files were independently regenerated from the final PDF with the untouched `format_picture.py` from borb-examples commit `86999fde943b14071be3c23d41f95fa85eb39d27`, using `--full-page`, and compared to the included previews. All matched. All primary PDF pages were visually inspected.

## Layout and photography

- Direct `paint()` calls across the examples decreased from 103 to 1. Ordinary layout now uses page layouts, tables, backgrounds, margins, padding and alignment. The one remaining call in article 17 overlays the 3D model on the automatically positioned poster and does not calculate page coordinates.
- Product catalog, property brochures, portfolio and cookbook use 16 genuine, credited Unsplash photographs instead of programmatically drawn illustrations. Images are bundled locally, so the examples run offline. Each article includes source links and photographer credits. Data-driven charts, diagrams, maps and barcodes are retained.

| Article | Pages | Independent rerun | Preview match |
| --- | ---: | --- | --- |
| [01](01/README.md) | 1 | Pass | Pass |
| [02](02/README.md) | 3 | Pass | Pass |
| [03](03/README.md) | 1 | Pass | Pass |
| [04](04/README.md) | 4 | Pass | Pass |
| [05](05/README.md) | 3 | Pass | Pass |
| [06](06/README.md) | 2 | Pass | Pass |
| [07](07/README.md) | 4 | Pass | Pass |
| [08](08/README.md) | 5 | Pass | Pass |
| [09](09/README.md) | 4 | Pass | Pass |
| [10](10/README.md) | 1 | Pass | Pass |
| [12](12/README.md) | 2 | Pass | Pass |
| [13](13/README.md) | 1 | Pass | Pass |
| [14](14/README.md) | 2 | Pass | Pass |
| [15](15/README.md) | 6 | Pass | Pass |
| [16](16/README.md) | 4 | Pass | Pass |
| [17](17/README.md) | 1 | Pass | Pass |
| [18](18/README.md) | 1 | Pass | Pass |
| [20](20/README.md) | 1 | Pass | Pass |
| [21](21/README.md) | 1 | Pass | Pass |
| [22](22/README.md) | 3 | Pass | Pass |
| [23](23/README.md) | 3 | Pass | Pass |
| [24](24/README.md) | 3 | Pass | Pass |
| [25](25/README.md) | 1 | Pass | Pass |

## Additional checks

- Verified quotation totals, inventory quantities, supplier prices and generated CSV records.
- Verified exact attachment bytes and clickable page destinations in the applicable PDFs.
- Verified the submitted values of sample interactive forms, nonoverlapping widget rectangles, and QR/barcode module patterns. Physical scanners and interactive desktop reader behavior were not tested.
- Article 25 compares every page from each of three paired runs at 144 DPI and checks matching pixels and extracted text. See the latest measurements below; a new run may produce different timings.
- Article 17 contains the original borb 3D mascot model and a fallback poster. The embedded U3D bytes match the source, but desktop Acrobat interactive playback was not tested.
- Article 20 deliberately generates two regression cases and reports their failures. These are expected demonstration results, not failed tutorial runs.
- All demonstration inputs are fictional or locally reproducible; no paid add-ons or paid online services are used.

## Beginner articles (26–30)

The five beginner examples were executed independently against borb master `29bd3cb1ea2f9fa1de14c5fbfc29a4e86dcffbb2` and the `v3.1.0` release tag. Every example ran successfully with no additional Python libraries required. The output PDFs were independently opened and rendered; all primary pages were visually inspected. Fresh master runs matched the primary output PDFs in both pixels and text, and the 3.1.0 runs produced the same page counts and text. The saved previews were independently regenerated with `format_picture.py --full-page` and matched.

| Article | Pages | Master rerun | 3.1.0 rerun | Preview match |
| --- | ---: | --- | --- | --- |
| [26](26/README.md) | 1 | Pass | Pass | Pass |
| [27](27/README.md) | 1 | Pass | Pass | Pass |
| [28](28/README.md) | 5 | Pass | Pass | Pass |
| [29](29/README.md) | 3 | Pass | Pass | Pass |
| [30](30/README.md) | 1 | Pass | Pass | Pass |

The beginner examples preserve borb’s default usage-statistics settings and use high-level page layouts rather than manual positioning. All business and personal records are fictional.

## Collection review and explanatory revision

The 28 articles use the same structure and numbered source snippets. Every step now explains the important expressions and borb calls in code order, with examples of how input data becomes the finished document. Articles 13, 15 and 18 are classified as Advanced because of their longer multi-stage workflows. The beginner articles remain free of additional Python dependencies.

- All PDF reading, creation, form handling, and text extraction in the examples uses borb. Article 12 generates its sample filled forms and reads back their four named values with borb. Four responses are recovered, three available and one requiring follow-up. Some static renderers do not display the initial values of interactive fields.
- Article 20 uses Ghostscript 10.05.1 to render the single-page reference and candidate documents at 72 DPI. The unchanged statement passes both checks. The delivery note retains its text but changes 4.32% of pixels; the certificate changes text and 1.96% of pixels. The percentages depend on the rendering environment.
- Article 25 uses borb for text extraction and Ghostscript 10.05.1 at 144 DPI for image comparison. All 30 pairs of pages matched exactly. The saved experiment measured 1.326s versus 0.603s (54.6% lower median generation time); these are local measurements, not guaranteed improvements.
- Article 01's preview has been refreshed from its current saved PDF. The PDFs and previews for updated examples were regenerated as needed using the same preview script.
- The complete collection had previously passed a clean rerun against `29bd3cb1ea2f9fa1de14c5fbfc29a4e86dcffbb2`; 15 of 28 examples also ran against the published 3.1.0 release. The other 13 need recent features, so the repository setup now explains how to install the tested GitHub revision. The five beginner exercises all work with the released package.
- The article checker now checks the explanations against the source metadata, rejects undeclared imports and accepts only reviewed non-PDF helper libraries. The workflow installs the tested borb revision, Ghostscript and the example requirements, then runs the full collection and regenerates previews in temporary directories.
- After the revision, a fresh Python 3.12 environment was built with only the tested borb revision and the declared requirements. `python check_articles.py --run` completed all 28 articles, including rendering each preview in a temporary directory. Article 25's independent rerun again matched every page and measured a 55.6% lower median generation time. The new form values and both updated CSV attachments were independently read back with borb. No broken relative Markdown links were found.

## Refresh after the list alignment improvement

The pinned borb source and article workflow now use master `db9d14e3e3a8ec47b79435a76affbd9d88d0541e`. All 28 article programs were rerun against that revision during the collection review, producing 68 pages. Articles 10, 15 and 21 were subsequently regenerated from that revision and their previews recreated with the unchanged full-page preview script.

Article 15's revised cover has smaller, vertically aligned bullets, with no change to the text placement or indentation. Comparing the old and new six-page packs at 144 DPI shows differences confined to the three bullet glyphs on the first page; pages 2–6 are pixel-identical. Borb now extracts each bullet on the same line as its accompanying text. Both attached supporting files match the freshly generated originals byte for byte. All three refreshed examples retain their original page counts and text (ignoring whitespace).

## Table extraction and digital signatures (31–32)

The repository setup and CI now use borb master `06c1b8e0a37beb9eabdaf8ceee4abf2054a6bee8`. All 30 article programs, including the 28 existing examples, were run with the declared dependencies installed in a fresh Python 3.12 environment. The article checker regenerated full-page previews using the unchanged formatter. Article 25 compared all 30 paired pages successfully; timing results vary between runs. Cryptography is the only additional dependency, used for the disposable demonstration signing credential in article 32.

- **31:** The two ruled sample invoices yielded five rows across two pages, preserving each merged four-column title. The borderless invoice was queued for manual review rather than counted as zero-value data. Printed amounts totaled EUR 216.50 against EUR 213.50 recalculated, with one EUR 3.00 discrepancy. Both CSV files and their source row references were checked against the sample PDFs. The report is one page.
- **32:** The unsigned and signed one-page delivery records both contain the same 44-unit acceptance data and rendered identically at 144 DPI. Poppler's `pdfsig` reported a valid SHA-256 signature covering the entire signed document and an unknown certificate issuer, as expected for the self-signed demonstration. The unsigned file had no signatures; modifying a signed byte caused a digest mismatch. A quantity discrepancy prevented signing. No private key or PKCS#12 credential is stored in the repository. Desktop Acrobat was not tested.

The two new previews were visually inspected, and both articles use the same numbered snippet and README format as the existing collection.
