# Verification report

All 25 runnable examples were executed against borb master `71a46722a1ea1f092175c1283e678a219370822e` on Python 3.12. All 25 produced a readable `output.pdf` in a fresh directory. The primary outputs contain 62 pages in total, in addition to the supporting sample PDFs.

Every numbered snippet is included verbatim in its README and in the combined `main.py`. All preview files were independently regenerated from the final PDF with the untouched `format_picture.py` from borb-examples commit `86999fde943b14071be3c23d41f95fa85eb39d27`, using `--full-page`, and compared to the included previews. All matched. The actual PDF previews were visually inspected.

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
| [11](11/README.md) | 1 | Pass | Pass |
| [12](12/README.md) | 2 | Pass | Pass |
| [13](13/README.md) | 1 | Pass | Pass |
| [14](14/README.md) | 2 | Pass | Pass |
| [15](15/README.md) | 6 | Pass | Pass |
| [16](16/README.md) | 4 | Pass | Pass |
| [17](17/README.md) | 1 | Pass | Pass |
| [18](18/README.md) | 1 | Pass | Pass |
| [19](19/README.md) | 4 | Pass | Pass |
| [20](20/README.md) | 1 | Pass | Pass |
| [21](21/README.md) | 1 | Pass | Pass |
| [22](22/README.md) | 3 | Pass | Pass |
| [23](23/README.md) | 3 | Pass | Pass |
| [24](24/README.md) | 3 | Pass | Pass |
| [25](25/README.md) | 1 | Pass | Pass |

## Additional checks

- Verified quotation totals, extracted invoice totals, inventory quantities, and generated CSV records.
- Verified exact attachment bytes and clickable page destinations in the applicable PDFs.
- Verified the submitted values of the sample interactive forms and confirmed QR/barcode data; reader/scanner behavior outside the local test environment may vary.
- Article 25 compared every page in each of three paired runs at 144 DPI and confirmed matching pixels and extracted text. The saved local experiment measured 1.382s versus 0.614s (a 55.6% reduction); a new run may produce different timings.
- Article 17 contains the original borb 3D mascot model and a fallback poster. The embedded U3D bytes match the source, but desktop Acrobat interactive playback was not tested.
- Article 20 deliberately generates two regression cases and reports their failures. These are expected demonstration results, not failed tutorial runs.
- All demonstration inputs are fictional or locally reproducible; no paid add-ons or paid online services are used.
