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
- **PDF**　macOS beta5 的两个独立导出配置均经原生菜单验证。浅色配置直接生成 18 mm 边距的 A4 PDF。深色配置可在保存时调用本地工具，将全页深色成品另存到同一目录。 [PDF 使用指南](./docs/pdf-export.md)
- **Word**　本机 CLI 经 Pandoc 成功生成 DOCX，检查了正文、样式和 Mermaid SVG 部件。Pandoc 报告缺少 `rsvg-convert`，SVG 的栅格回退和 Microsoft Word 内的视觉效果未验证。该次 CLI 导出用来验证文件生成，主题内 CSS 无法映射到 Word 样式。

应用管理的搜索匹配和编辑选区按主题颜色变量核对了对比度。侧栏悬停、按下的颜色通过渲染验证，后台自动化未覆盖全部手势、双文档分栏和检查器组合。Windows、Linux 及地区化字体的实际命中仍需相应系统复核。beta5 无界面 WebKit 导出日志报告扩展桥接方法缺失，最终 HTML 预览使用本机主题编译器与导出渲染器，数学 SVG 来自本机 Typora 的原生导出。

## macOS 原生 PDF 对照

2026-12-16 在 Apple Silicon 上用 Typora 2.0.0-beta5、Merino Prose 1.3.0 和隔离设置复测。主要入口是 **文件 → 导出**。比较 [项目样文](./example.md) 和 [中英双语样文](./docs/pdf-probe.md) 时采用 A4、无页眉页脚、无 YAML；切换外观和主题经过菜单，18 mm 配置在设置窗口核对了四个毫米值。压力样文在相同深色 Merino 窗口、相同菜单路径下复现两次。原用户配置文件的 SHA-256 在测试前后相同。

| 条件 | 中英样文 | 项目样文 |
| --- | --- | --- |
| Merino 深色，原生默认 | 2 页，白纸，左边 0.0 mm | 两次均为 3 页，白纸，左边 0.0 mm |
| Merino 深色，显式 16 mm | 与默认正文几何相同 | — |
| Merino 浅色／深色，显式 18 mm | 均为 2 页，纸面 `#ffffff`，正文 `#1f2328`，左边 0.0 mm | 均为 3 页，色值相同，左边 0.0 mm |
| 内置 GitHub 浅色，显式 18 mm | 2 页，白纸，左边 0.0 mm | 3 页，白纸，左边 0.0 mm |
| 内置 Night 深色，显式 18 mm | 2 页，首页纸面 `#353b40`，末页有白底，左边 0.0 mm | 4 页，末页大面积白底，左边 0.0 mm |
| Merino PDF Light，CSS 18 mm | 2 页，白纸，可见内容四边最小 18.0 mm | 4 页，白纸，可见内容四边最小 18.0 mm |
| Merino PDF Dark，CSS 18 mm，再补纸底 | 2 页，深纸，可见内容四边最小 18.0 mm | 4 页，深纸，可见内容四边最小 18.0 mm |

- **浅色纸面**　beta5 的 PDF 主题导出分支只对声明 `color-scheme = "dark"` 的主题生成深色外观，Merino 的 `auto` 在该分支回落为浅色。原生 PDF 页面的实测前景和内置 Night 对照与此一致。编辑器选择深色或自动时仍可保留 Merino 的单主题明暗联动。
- **内容贴边**　内置主题和无宽表、无代码的双语样文均会贴左。双语样文的原生默认、显式 16 mm 和显式 18 mm 正文边界均为左／上／右／下最小 **0.0／0.8／1.7／0.8 mm**。独立 18 mm 标记配置正常输出页眉和页脚，排除两者后正文坐标与空白页眉页脚的对照相同。另一组仅切换 YAML 开关，独立页眉标记由每页零次变为一次；正式预设关闭该开关。beta5 生成的 PDF 样式默认包含 `@page { margin: 0 }`，正文打印容器也清除内距。追加 `@page { margin: 18mm }` 就能在相同原生链路恢复分页边距。
- **深色全页**　追加深色打印样式时，WebKit 已按深色绘制内容区及浅色文字。页边和内容结束后仍有未着色区域，固定背景的试验也留下白边。补纸底脚本在原生 PDF 每页的既有内容下方加入矢量底色，实测四边 `#0d1117`，正文主色 `#e6edf3`。逐页核对文本、词坐标、尺寸和链接均与补底前一致。浅色编辑器也可用该预设生成相同结果。
- **内容完整**　修复后的项目样文逐页可见内容最小边界为左／上／右／下 **18.0／18.2／18.3／18.0 mm**，双语样文为 **18.0／20.1／18.3／19.2 mm**。结合页面渲染确认引文、分页标题、换行后的长代码、宽表末列和文末都在页内。压力样文的代码末尾 `END-OF-READING`、宽表末列 `复核完毕` 和文末 `归档完成` 分别位于第 2、3、4 页。
- **CLI 边界**　`typora export --profile pdf --set paper=A4 --set paper.margin=custom --set paper.marginTop=18 --set paper.marginBottom=18 --set paper.marginLeft=18 --set paper.marginRight=18` 也产生左边 0.0 mm 的原生 PDF。此次独立 CLI 的桥接日志缺少扩展处理器，前景也不同，因此结论和修复验收采用窗口菜单产物。浏览器印制的旧 PDF 另存作历史样本。

安装 PyMuPDF 和 Pillow 12.1+ 后，可用下面的命令核验 A4、纸色、正文和可见内容四边距离及三处结束标记。将文件名替换为导出的成品。两次原生基线命令均退出 1，浅色成品与补底后的深色成品均退出 0。

```sh
python3 scripts/check-pdf.py stress-fixed-dark.pdf --paper dark --min-margin 16 --min-pages 2 \
  --require END-OF-READING --require 复核完毕 --require 归档完成
```

贴边和纸色以 PDF 渲染测量，正文文本用 PDF 边界框独立复核。对带测试页眉或页脚的输出，用 `--exclude-line` 排除对应整行。复测只覆盖 macOS beta5、A4 与上述样文。较新 Typora 版本、其他纸张和带自定义页眉页脚的成品预设未认证。1.3.0 包未改，原 108 组合的编译验证仍通过。 [操作步骤](./docs/pdf-export.md) · [Typora 导出文档](https://docs.typora.io/guide/export)

## macOS PDF 导出后命令

- 在 Typora 2.0.0-beta5 的隔离配置中，以 1.3.0 主题从 **文件 → 导出**运行两个命名配置。加入两个外链的压力样文均为四页，浅色四边 `#ffffff`，补底后深色四边 `#0d1117`，可见内容四边距均至少 18.0 mm（按 0.1 mm 计）。补底前后的页框、逐页可提取文本、单词坐标及链接目标和范围一致。
- 回调探针确认 beta5 用独立环境变量传递 `${outputPath}`，由 `/bin/zsh` 在双引号内展开为一个参数。包含空格、中文、引号、分号、反斜线、`$HOME` 和字面 `${outputPath}` 的成品文件名均能保留。
- 已存在 `-dark.pdf` 和同名序列中的悬空符号链接时，真实菜单导出生成 `-dark-3.pdf`。源 Markdown 和已存在的 PDF 校验值一致。尝试用原生导出重用已有的原生 PDF 名称时，Typora 提示确认替换，测试选择了取消。另以四个并发进程核对互斥发布，分别生成不同编号。无效输入及手动模式的重名返回错误且不报告成品路径。

用户在两个独立配置中手动应用设置，深色配置需要单独启用回调。 [一次性配置步骤](./docs/pdf-export.md)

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
