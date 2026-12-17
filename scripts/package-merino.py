"""Build a deterministic, themes-only Typora ZIP from the Merino sources."""

import argparse
import json
import re
from pathlib import Path
from tempfile import NamedTemporaryFile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

project = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--source", type=Path, default=project, help="unpacked theme extension to package")
source = parser.parse_args().source.resolve()
manifest = source / "typora-extension.json"
metadata = json.loads(manifest.read_text(encoding="utf-8"))
version = metadata["version"]
theme_dir = "themes/merino"
if (
    metadata.get("id") not in {"local-preview.merino", "amm10090.merino"}
    or metadata.get("name") != "Merino Prose"
    or metadata.get("tags") != ["Theme"]
    or metadata.get("contributes") != {"themes": [theme_dir]}
    or set(metadata) - {"id", "name", "version", "description", "author", "keywords", "tags", "contributes"}
    or not re.fullmatch(r"\d+\.\d+\.\d+", version)
):
    raise SystemExit("Expected a themes-only Merino Prose manifest with a release version.")

theme_files = ["merino-dark.json", "merino-light.json", "theme.css", "theme.toml"]
paths = {manifest.name: manifest}
if metadata["id"] == "amm10090.merino":
    theme_files.extend([
        "fonts/Inter/InterVariable.woff2",
        "fonts/Inter/InterVariable-Italic.woff2",
        "fonts/Inter/LICENSE.txt",
        "fonts/JetBrainsMono/JetBrainsMono-Regular.woff2",
        "fonts/JetBrainsMono/JetBrainsMono-Italic.woff2",
        "fonts/JetBrainsMono/OFL.txt",
    ])
    gallery = source / "previews" / "gallery"
    if not gallery.is_dir():
        gallery = source
    paths.update({name: source / name for name in ("LICENSE", "LICENSE-Primer.txt")})
    paths.update({name: gallery / name for name in ("README.md", "cover.webp")})
paths.update({f"{theme_dir}/{name}": source / theme_dir / name for name in theme_files})
files = {entry: paths[entry].read_bytes() for entry in sorted(paths)}

# Python 3.9 on macOS can package the fixed set of resources. The full TOML
# schema and compiled theme are validated separately.
header = files[f"{theme_dir}/theme.toml"].decode("utf-8").split("[vars]", 1)[0]
if not re.search(rf'^version\s*=\s*"{re.escape(version)}"\s*$', header, re.MULTILINE):
    raise SystemExit("theme.toml and typora-extension.json must have the same version.")

output = project / "dist" / f"{metadata['id']}-{version}.typora-theme"
output.parent.mkdir(exist_ok=True)
with NamedTemporaryFile(dir=output.parent, suffix=".tmp", delete=False) as staging:
    staging_path = Path(staging.name)
    try:
        with ZipFile(staging, "w") as archive:
            for name, content in files.items():
                entry = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, content, compress_type=ZIP_DEFLATED, compresslevel=9)
        staging.close()
        staging_path.chmod(0o644)
        staging_path.replace(output)
    finally:
        staging_path.unlink(missing_ok=True)
print(output)
