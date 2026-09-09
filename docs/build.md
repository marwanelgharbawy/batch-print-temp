# Build First Page Printer for Windows

These instructions use PyInstaller as a documented build option. The original executables were made with a pip-installed bundling tool; its exact name and version were not recorded. This recipe is not claimed to reproduce the original binary byte for byte.

## Build

Run the following in PowerShell from the repository root on Windows, using Python with Tkinter:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-build.txt
.\.venv\Scripts\python.exe -m PyInstaller --onefile --windowed --name FirstPagePrinter to_image.py
```

Expected output:

```text
dist/FirstPagePrinter.exe
```

`--onefile` creates a single executable; `--windowed` omits a console window. PyInstaller also creates a spec file and build directory. See the [official usage documentation](https://pyinstaller.org/en/stable/usage.html).

Use a dedicated environment to keep unrelated packages out of the build. The executable bundles Python and native dependencies, so its size will be much larger than the script. The original delivered variants were over 100 MB; a new build's size depends on the selected versions and environment.

## Record and distribute a new build

After building, record the actual dependency versions and executable hash:

```powershell
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m pip freeze | Out-File -Encoding utf8 dist\build-environment.txt
Get-FileHash .\dist\FirstPagePrinter.exe -Algorithm SHA256
```

For a new release, use non-confidential sample PDFs on the intended Windows/printer setup to check launch, page output, and file selection. This release check is separate from the author's successful testing of the original executables.

Keep generated executables out of source commits. A GitHub Release can hold the executable and environment record when a release is ready. No new executable was built or published in this documentation pass.

## If a build fails

- Install the requirements through the same environment's Python used to invoke PyInstaller.
- If the application exits without a useful message, rebuild without `--windowed` and launch the resulting executable from a terminal to inspect the error.
- A recipient still needs a working Windows printer/driver and default printer, even though the executable bundles Python.
