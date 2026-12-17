import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { existsSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

// The compiler export is specific to the locally verified Typora build.
const renderer = process.argv[2] ?? "/Applications/Typora.app/Contents/Resources/Renderer";
const { m: compile } = await import(pathToFileURL(join(renderer, "assets/index-Dl31Skgw.js")));
const project = fileURLToPath(new URL("../", import.meta.url));
const theme = "themes/merino";
const previewId = "local-preview.merino";
const manifest = "typora-extension.json";
const current = JSON.parse(readFileSync(join(project, manifest), "utf8"));
const themeFiles = ["merino-dark.json", "merino-light.json", "theme.css", "theme.toml"];
const fonts = [
  "fonts/Inter/InterVariable.woff2",
  "fonts/Inter/InterVariable-Italic.woff2",
  "fonts/JetBrainsMono/JetBrainsMono-Regular.woff2",
  "fonts/JetBrainsMono/JetBrainsMono-Italic.woff2",
];
const releaseFiles = [...fonts, "fonts/Inter/LICENSE.txt", "fonts/JetBrainsMono/OFL.txt"];
const galleryFiles = ["README.md", "cover.webp"];
const choices = {
  density: ["comfortable", "compact", "relaxed"],
  headings: ["minimal", "accented", "article"],
  "code-block": ["card", "flat"],
  "body-font": ["sans", "serif", "system"],
  workbench: ["docked", "cards"],
};
const geometry = { sidebar: "card", titlebar: "bare", editor: "card", split: "card", detail: "card" };
const density = {
  comfortable: ["1.8", "820px", "1em", "0.5em", "1.38em"],
  compact: ["1.62", "780px", "0.72em", "0", "1.02em"],
  relaxed: ["1.94", "860px", "1.25em", "1em", "1.65em"],
};

const previews = ["1.0.0", "1.1.0", "1.2.0", "1.3.0"].map((version) => ({ id: previewId, version }));
for (const { id, version } of [...previews, current]) {
  const archive = join(project, "dist", `${id}-${version}.typora-theme`);
  const isRelease = id !== previewId;
  if (!isRelease && version !== "1.3.0" && !existsSync(archive)) continue;
  const resources = isRelease ? [...themeFiles, ...releaseFiles] : themeFiles;
  const entries = [manifest, ...resources.map((name) => `${theme}/${name}`)];
  if (isRelease) entries.push("LICENSE", "LICENSE-Primer.txt", ...galleryFiles);
  entries.sort();
  const name = version === "1.0.0" ? "Merino" : "Merino Prose";
  execFileSync("unzip", ["-tq", archive]);
  const names = execFileSync("unzip", ["-Z1", archive], { encoding: "utf8" }).trim().split("\n");
  assert.deepEqual(names.sort(), entries, `Unexpected ZIP entries in ${version}`);
  const files = new Map(names.map((entry) => [entry, execFileSync("unzip", ["-p", archive, entry])]));
  const unpack = (entry) => files.get(entry);
  const metadata = JSON.parse(unpack(manifest));
  assert.equal(metadata.id, id);
  assert.equal(metadata.name, name);
  assert.equal(metadata.version, version);
  assert.deepEqual(metadata.tags, ["Theme"]);
  assert.deepEqual(metadata.contributes, { themes: [theme] });
  const manifestKeys = ["id", "name", "version", "description", "tags", "contributes"];
  if (isRelease) {
    manifestKeys.push("author", "keywords");
    for (const entry of entries) {
      const source = galleryFiles.includes(entry) ? join("previews", "gallery", entry) : entry;
      assert.deepEqual(unpack(entry), readFileSync(join(project, source)), entry);
    }
  }
  assert.ok(Object.keys(metadata).every((key) => manifestKeys.includes(key)));

  const apply = (variants) => compile({
    id: `${id}/merino`,
    toml: unpack(`${theme}/theme.toml`).toString(),
    css: unpack(`${theme}/theme.css`).toString(),
    variants,
    resolveUrl: (path) => resources.includes(path) ? path : null,
  });
  const base = apply();
  assert.equal(base.version, version);
  assert.equal(base.name, name);
  if (version !== "1.0.0") assert.equal(base.description, metadata.description);
  assert.equal(base.colorScheme, "auto");
  assert.equal(base.cssPath, "theme.css");
  const expectedOptions = version === "1.0.0" || version === "1.1.0" ? {} : choices;
  assert.deepEqual(Object.fromEntries(base.variants.map((variant) => [variant.id, variant.choices.map(({id}) => id)])), expectedOptions);
  const combinations = Object.entries(expectedOptions).reduce(
    (all, [key, values]) => all.flatMap((selected) => values.map((value) => ({ ...selected, [key]: value }))),
    [{}],
  );
  for (const selected of combinations) {
    const compiled = apply(selected);
    const label = `${version} ${JSON.stringify(selected)}`;
    assert.deepEqual(compiled.warnings, [], label);
    if (isRelease) {
      for (const font of fonts) assert.ok(compiled.css.includes(font), `${label} ${font}`);
    }
    assert.doesNotMatch(compiled.css, /(--[\w-]+):\s*var\(\1\)/, label);
    for (const mode of ["light", "dark"]) {
      const syntax = compiled.syntax[mode];
      assert.equal(syntax.kind, "file", label);
      assert.equal(syntax.path, `merino-${mode}.json`, label);
      const grammar = JSON.parse(unpack(`${theme}/${syntax.path}`));
      assert.equal(grammar.type, mode, label);
      assert.ok(grammar.tokenColors.length > 5, label);
      assert.ok(compiled.css.includes(`(prefers-color-scheme: ${mode})`), label);
    }
    if (selected.workbench) {
      const cards = selected.workbench === "cards";
      for (const [region, style] of Object.entries(geometry)) {
        assert.equal(compiled.attrs[`data-ty-layout-${region}`], cards ? style : undefined, label);
      }
      assert.equal(compiled.attrs["data-ty-chrome-surface"], cards ? "true" : undefined, label);
      assert.equal(compiled.attrs["data-ty-code-block"], selected["code-block"], label);
      const densityTokens = ["--theme-line-height", "--theme-content-width", "--theme-paragraph-spacing", "--ty-blockquote-indent", "--ty-h2-margin-top"];
      for (const [i, token] of densityTokens.entries()) {
        assert.ok(compiled.css.includes(`${token}: ${density[selected.density][i]};`), `${label} ${token}`);
      }
      const font = { serif: "var(--theme-body-serif)", system: "var(--theme-body-system)" }[selected["body-font"]];
      if (font) assert.ok(compiled.css.includes(`--theme-body-font: ${font};`), label);
      if (selected.headings === "article") assert.ok(compiled.css.includes("--ty-h1-align: center;"), label);
      if (selected.headings === "accented") assert.ok(compiled.css.includes("--ty-h1-color: var(--color-link);"), label);
    }
  }
  console.log(`${version}: ${entries.length} files, ${combinations.length} compiled combinations, no warnings`);
}
