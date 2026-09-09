# First Page Batch Printer

A Windows desktop utility that prints only the first page of each selected PDF. Select a batch of files once instead of opening every document to choose its first page.

Built during an internship to address a finance team's repetitive document-printing workflow. The author packaged and tested all three implementations as Windows executables. IT users tried the tool, gave positive feedback, and recommended it to finance. See the [project case study](docs/case-study.md).

## Use the image-based version

**`to_image.py` is the recommended entry point.** It renders each PDF's first page at 300 DPI and submits the image through Windows' printing interface. This avoids relying on the default PDF application's print command.

The author found this approach worked more consistently across the machines tested. The two other implementations worked where the installed PDF reader supported their print workflow.

### Printing a batch

1. Set the intended printer as the Windows default printer and check its paper settings.
2. Launch the application, or run `to_image.py` using the source instructions below.
3. Select the PDFs in the file picker. Use Ctrl or Shift to select multiple files.
4. Choose **Open**. Printing starts immediately, with one first-page print job per selected PDF.
5. Read the completion message and check the printer queue. Individual file failures display an error message.

Canceling file selection submits no jobs. There is no separate preview or printer-selection screen. The completion count records jobs submitted by the application; it does not confirm physical paper output.

## Run from source

Use Windows, a Python installation with Tkinter, and an installed default printer. From the repository folder in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe to_image.py
```

The dependencies are PyMuPDF for PDF rendering, Pillow for image handling, and pywin32 for Windows printing. Tkinter supplies the file picker and message boxes.

`fitz` in the source is supplied by **PyMuPDF**. Do not install the unrelated package named `fitz`; see the [PyMuPDF installation documentation](https://pymupdf.readthedocs.io/en/latest/installation.html).

## Build a Windows executable

See [Build instructions](docs/build.md) for a PyInstaller command that packages `to_image.py` as `FirstPagePrinter.exe`. A bundled executable includes the interpreter and dependencies, so the recipient does not need a separate Python installation.

The originally delivered executables exceeded 100 MB and were intentionally kept out of Git. This repository currently contains source, not a downloadable executable release.

## Implementation alternatives

| Script | Approach | When to use |
|---|---|---|
| **`to_image.py`** | Render first page with PyMuPDF; print via Windows APIs | Preferred version based on the author's machine testing |
| `native_print.py` | Extract first page with PyMuPDF; invoke the PDF application's print action | Alternative when the default PDF reader supports printing this way |
| `native_lightweight.py` | Extract first page with pypdf; invoke the PDF application's print action | Alternative using pypdf instead of PyMuPDF |

For the lightweight alternative, additionally install `pypdf`, then run `native_lightweight.py`. The native PDF variants create temporary one-page PDFs and do not currently remove them automatically.

## How it works

```text
Select PDFs -> read page 1 -> render at 300 DPI
           -> scale to printer DPI -> submit one page to default printer
```

The preferred version preserves the page's physical size using the printer's reported resolution and accounts for hardware margin offsets. It does not automatically fit oversized pages to the loaded paper. Printable margins, paper size, and output quality still depend on the printer and driver.

## Scope and testing

- Windows-only; requires a configured printer and driver.
- Prints the first page only, using the default printer.
- Documents are processed locally; the script contains no upload service. A Windows network printer may transmit jobs through the configured printing infrastructure.
- A password-entry workflow for encrypted PDFs is not implemented.
- A batch runs sequentially; there is no in-app progress or cancel control after selection.
- The author reports successful hands-on testing and IT use. No quantified time or paper savings were collected, and finance adoption was not confirmed.
- The original tested dependency versions and machine/printer matrix were not recorded. Dependency files describe installation requirements, not a recovered lockfile from the delivered build.

This documentation pass preserves the existing printing implementation. It does not represent a new round of physical-printer testing.
