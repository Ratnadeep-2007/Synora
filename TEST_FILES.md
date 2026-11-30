# Fixed-source test files

- Run `test_all_sources.bat` here.
- PDF reference: `ClearDesk_Expected_Notes_and_Canvas_Reference.pdf` (also under `output/pdf/`).
- Fixed inputs: `fixtures/fixed_sources/`.
- Test results and Excalidraw exports: `artifacts/fixed_sources_test/`.
- Latest saved result: `artifacts/fixed_sources_test/latest/REPORT.md`.
- Runner source and PDF generator: `scripts/test_all_sources.py` and `scripts/build_cleardesk_reference_pdf.py`.

Future test fixtures and reports are written into this folder. The launcher invokes the supported application implementation in the sibling `Synora` checkout; application code and its database have not been migrated. Run `..\Synora\test_all_sources.bat --no-open` only if intentionally using its default output directory instead.

Historical reports/logs retain their original runtime/database paths as audit evidence. The PDF is an expected-content reference, not a passing-test certificate. Latest saved run can differ from earlier passing runs.
