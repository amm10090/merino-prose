# Export Merino Prose to PDF on macOS

Typora 2.0.0-beta5 can export light A4 PDFs with 18 mm margins directly from **File → Export**. A separate dark profile uses the same pagination and colors the content. After export, a local script fills the transparent page margins and blank areas so the dark color reaches all four edges.

## Create the light profile

1. Open **Settings → Export and Publish → Add Export Option**, add another **PDF** profile, and name it **Merino PDF Light**.
2. Select **A4**. Leave the header and footer empty and turn off **Read and overwrite settings from YAML front matter**.
3. Paste the entire [layout snippet](./pdf-layout.html) into **Append Extra Content (HTML)**. On GitHub, open the file's **Raw** view to copy the source. The snippet sets 18 mm margins on all pages and wraps wide tables and code.
4. Select **Merino Prose** as the document theme and choose **File → Export → Merino PDF Light**.

The snippet sets the actual page margins. To change them, edit the `margin` value in its `@page` rule. To change paper size, keep the profile's paper size and the snippet's `size` value in sync.

## Create the dark profile

1. Add a second PDF profile named **Merino PDF Dark** with the same paper and document settings. Paste the [layout snippet](./pdf-layout.html) followed by the [dark palette snippet](./pdf-dark.html) into the same **Append Extra Content (HTML)** field.
2. With **Merino Prose** selected, choose **File → Export → Merino PDF Dark** and save the PDF.
3. Run the paper-fill script on that PDF. It creates a separate `-dark.pdf` next to the input and preserves its native pagination, selectable text, and links.

Set up the script once from the repository root with Python and pip.

```sh
python3 -m venv .merino-local-check/pdf-tools
.merino-local-check/pdf-tools/bin/python -m pip install PyMuPDF
```

For each dark export, pass the PDF you just saved.

```sh
.merino-local-check/pdf-tools/bin/python scripts/pdf-dark-paper.py "/path/to/document.pdf"
```

You can drag the exported PDF into Terminal to enter its path. Use `-o` to choose a different output filename. The script leaves existing files in place.

These profiles work with the installed Merino Prose 1.3.0 package. Keep your standard **PDF** profile for other exports. The editor can stay in light, dark, or automatic appearance while you pick an export profile. [Typora export guide](https://docs.typora.io/guide/export)
