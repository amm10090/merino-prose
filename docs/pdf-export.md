# Export Merino Prose to PDF on macOS

On macOS with Typora 2.0.0-beta5 and Merino Prose 1.3.0, you can choose **Merino PDF Light** or **Merino PDF Dark** in **File → Export**. Both produce A4 PDFs with 18 mm margins. After one-time setup, the dark profile also fills the paper to all four edges when you save.

If either name already exists in **Settings → Export and Publish**, leave that profile intact. Create each missing option with **Add Export Option → PDF**.

## Create the light profile

1. Name the new option **Merino PDF Light** and select **A4**. Leave the header and footer empty. Turn off **Read and overwrite settings from YAML front matter** and leave **After Export → Run command** off.
2. Paste the entire layout snippet into **Append Extra Content (HTML)**. On GitHub, use **Raw** to copy the HTML source. [Layout snippet](./pdf-layout.html)
3. Select **Merino Prose** as the document theme and choose **File → Export → Merino PDF Light**.

The snippet sets the actual page margins. To change them, edit the `margin` value in its `@page` rule. To change paper size, keep the profile's paper size and the snippet's `size` value in sync.

## Create the dark profile

1. Name the second option **Merino PDF Dark** with the same paper and document settings. In **Append Extra Content (HTML)**, paste the layout snippet followed by the dark palette snippet. [Layout snippet](./pdf-layout.html) · [Dark palette snippet](./pdf-dark.html)
2. From the repository root, generate the command once. If you already have a Python environment with PyMuPDF, run the last line using that environment's Python.

   ```sh
   python3 -m venv .merino-local-check/pdf-tools &&
   .merino-local-check/pdf-tools/bin/python -m pip install PyMuPDF &&
   .merino-local-check/pdf-tools/bin/python scripts/pdf-dark-paper.py --typora-command
   ```

3. In **Merino PDF Dark → After Export**, turn on **Run command** and paste the printed line into **Command**, including the quotes around `"${outputPath}"`. Turn on **Show command output** to see the resulting path or any error. Generate and paste a fresh command if you move the repository or Python environment. [Typora export guide](https://docs.typora.io/guide/export#after-export)
4. With **Merino Prose** selected, choose **File → Export → Merino PDF Dark** and save to an unused filename. Typora saves the native PDF. The command then saves a sibling named `-dark.pdf` or the first available numbered name such as `-dark-2.pdf`, with the same pagination, selectable text, and links.

The editor can stay in light, dark, or automatic appearance while you pick an export profile. To disable the callback, turn off **Run command** in **Merino PDF Dark**.

## Fill a previously exported PDF manually

Use the same Python environment to fill a PDF from the dark profile. The script reports a collision by default. Use `-o` to set the destination or `--unique` to choose a numbered name automatically.

```sh
.merino-local-check/pdf-tools/bin/python scripts/pdf-dark-paper.py "/path/to/document.pdf"
```
