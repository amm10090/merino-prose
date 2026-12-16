# Merino Prose 验收记录

A restrained, high-clarity light & dark Typora theme crafted for long-form prose and technical writing — layered cool-slate surfaces, hairline geometry, and a single cobalt-blue accent.

## 版本变化

| 版本 | 内容 |
| --- | --- |
| 1.1.0 | 中文正文节奏、六级标题、代码、带交替底色的表格、引用、分隔线与五类提示 |
| 1.2.0 | 密度、标题、代码块、正文字体与窗口布局五组选项，提供经典停靠与卡片式窗口 |
| 1.3.0 | 分层侧栏与当前文件状态、选区和搜索颜色、字体回退与数字表格、明暗导出和压力测试 |

三个版本沿用 `local-preview.merino/merino` 和 Rex Merino 配色，可各自安装。1.3.0 累积前两版的功能。旧 1.0.0 包保留原名并通过原始 SHA-256 校验。

## 实测结果

- **包与主题编译**　安装包各有五个文件，通过 Typora 官方 schema、ZIP 校验及本机 Typora 2.0.0-beta5 编译。1.2.0 与 1.3.0 各编译 108 组选择，校验明暗映射、语法资源和窗口布局。卡片布局五个区域均输出预期属性，经典停靠使用应用默认属性。重复打包的 1.3.0 字节一致，包内四个资源及清单与源文件一致。 [官方 schema](https://docs.typora.io/schema/theme-1.json) · [主题布局文档](https://docs.typora.io/extensions/themes#layout) · [主题投稿规范](https://github.com/typora/typora-extensions/blob/main/CONTRIBUTING.md#contributing-a-theme)
- **macOS 原生应用**　隔离副本从本地包安装 1.0.0，随后通过安装对话框升级至 Merino Prose 1.3.0，安装目录与包内容一致。核对主题设置中的五组选项、明暗外观、编辑保存、卡片侧栏与当前文件状态。用独立设置加载紧凑、强调、扁平、衬线和卡片组合。原生 HTML 记录了 Arial、19 px、2.05 行高及自定义段距覆盖，编辑器按独立配置的正文列宽显示。300 节长文能打开并滚动加载后续段落。隔离验证期间，用户现有 Typora 的设置文件校验值保持一致。经用户授权，之后在其已打开的 Typora 窗口用「从本地文件安装」完成 1.3.0 安装。「扩展」页显示 Merino Prose 1.3.0，已安装文件与安装包一致。
- **浏览器与字体**　用本机 Typora 的 Markdown、主题及导出渲染器生成四种预览。在 1120 和 360 CSS 像素下核对段距与标题、代码样式、宽表内部滚动、长代码、链接、列表、五类提示、数学和 Mermaid。默认浅／深色正文对比度为 15.80:1／16.02:1，抽查的语义文本和代码至少 4.53:1。无额外字体时，浏览器实测西文正文 Helvetica Neue、中文苹方、代码及右对齐数字 Menlo。将 Inter 和 JetBrains Mono 临时加载到验证页面后，西文标题与正文命中 Inter，代码与右对齐数据命中 JetBrains Mono，中文继续使用苹方。数字单元格为 `tabular-nums`，表头保留常规字体。 [浅色预览](./previews/light.html) · [深色预览](./previews/dark.html)
- **PDF**　macOS beta5 原生导出生成四页 A4，宽表末列、长代码末尾及归档标记均可提取。默认与 18 mm 自定义页边的原生探针均出现内容贴边，深色编辑窗口的自动主题也导出了浅色纸面。两份最终浏览器打印 PDF 各四页，使用 A4、16 mm 上下边距与 18 mm 左右边距。文本边界及上述三处末尾标记均通过检查。
- **Word**　本机 CLI 经 Pandoc 成功生成 DOCX，检查了正文、样式和 Mermaid SVG 部件。Pandoc 报告缺少 `rsvg-convert`，SVG 的栅格回退和 Microsoft Word 内的视觉效果未验证。该次 CLI 导出用来验证文件生成，主题内 CSS 无法映射到 Word 样式。

应用管理的搜索匹配和编辑选区按主题颜色变量核对了对比度。侧栏悬停、按下的颜色通过渲染验证，后台自动化未覆盖全部手势、双文档分栏和检查器组合。Windows、Linux 及地区化字体的实际命中仍需相应系统复核。beta5 无界面 WebKit 导出日志报告扩展桥接方法缺失，最终 HTML 预览使用本机主题编译器与导出渲染器，数学 SVG 来自本机 Typora 的原生导出。

## 首页图片

原生截图取自已激活的 macOS Typora，在新窗口打开原创样文《Tidal Field Notes》。两次截图使用同一窗体尺寸、排版和滚动位置，只切换浅色与深色，拍完恢复原外观。编辑图保留完整窗口，首图和对比图裁切相同正文区域后排版。图片没有嵌入字体，也没有使用用户文档作为样张。 [首图](./previews/hero.webp) · [原生编辑窗口](./previews/editor.webp) · [明暗对照](./previews/light-dark.webp)

对照选项可用离线 HTML 查看。经典停靠和卡片式布局请在 Typora 应用内切换。 [紧凑与强调](./previews/compact.html) · [宽松与文章](./previews/article.html)

## 复现

```sh
python3 scripts/package-merino.py
node scripts/check-merino.mjs
shasum -a 256 dist/local-preview.merino-1.3.0.typora-theme
```

`check-merino.mjs` 比较当前包与源文件，并编译 `dist/` 中可用版本的选项矩阵。若应用装在其他位置，将其 `Contents/Resources/Renderer` 作为脚本参数。用 Python 3.11+ 的 `tomllib` 读取解包的 `theme.toml`，再用 JSON Schema 验证器校验官方 schema。核对重打包时，可比较两次构建的 SHA-256。 [官方主题 schema](https://docs.typora.io/schema/theme-1.json)

在 Typora 里打开 [示例 Markdown](./example.md)，选择两种外观与排版组合。用 **文件 → 导出**检查 HTML、PDF 和 Word。对比 [浅色](./previews/light.html) 与 [深色](./previews/dark.html) 在浏览器中的 A4 打印，打开背景图形，检查 `END-OF-READING`、`复核完毕`、`归档完成` 是否完整。仓库收录源文件、离线预览、脚本与当前安装包。历史包和 PDF 样本单独保留在本地。

如需回退，可在 Typora 的「设置 → 扩展」移除当前版本，然后从本地安装保留的旧包，并重新选择 Merino。1.0.0、1.1.0 和 1.2.0 的安装包保存在本地 `dist/`。
