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
- Article 25 compared every page in each of three paired runs at 144 DPI and confirmed matching pixels and extracted text. The saved local experiment measured 1.446s versus 0.716s (50.4% less median time); a new run may produce different timings.
- Article 17 contains the original borb 3D mascot model and a fallback poster. The embedded U3D bytes match the source, but desktop Acrobat interactive playback was not tested.
- Article 20 deliberately generates two regression cases and reports their failures. These are expected demonstration results, not failed tutorial runs.
- All demonstration inputs are fictional or locally reproducible; no paid add-ons or paid online services are used.

## Beginner articles (26–30)

The five beginner examples were executed independently against borb master `29bd3cb1ea2f9fa1de14c5fbfc29a4e86dcffbb2` and the `v3.1.0` release tag. Every example ran successfully with no additional Python libraries required. The output PDFs were opened in pypdf strict mode and rendered; all primary pages were visually inspected. Fresh master runs matched the primary output PDFs in both pixels and text, and the 3.1.0 runs produced the same page counts and text. The saved previews were independently regenerated with `format_picture.py --full-page` and matched.

| Article | Pages | Master rerun | 3.1.0 rerun | Preview match |
| --- | ---: | --- | --- | --- |
| [26](26/README.md) | 1 | Pass | Pass | Pass |
| [27](27/README.md) | 1 | Pass | Pass | Pass |
| [28](28/README.md) | 5 | Pass | Pass | Pass |
| [29](29/README.md) | 3 | Pass | Pass | Pass |
| [30](30/README.md) | 1 | Pass | Pass | Pass |

The beginner examples preserve borb’s default usage-statistics settings and use high-level page layouts rather than manual positioning. All business and personal records are fictional.
