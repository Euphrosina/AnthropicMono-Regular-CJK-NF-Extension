# 样张说明 / Specimen Notes

十三张图按 `specimen_new.md` 铺开：九张常规样张，加两张编程连字专项对照图，再加两张 Soft 分支的专项图。五种风格，浅底深字与深底浅字都验过；固定底色的那几张不另出相反底色的整版，改为同图挂一块反向检验块。中文在前，英文摘要在后。

## 十三张图各是谁

| 文件 | 字体 | 风格 | 画布 |
| :--- | :--- | :--- | :--- |
| `specimen-nf-code-editor.png` | NF 版 | 代码编辑器风（深底固定） | 1800 × 5253，长图 |
| `specimen-full-code-editor.png` | Full 版 | 代码编辑器风（深底固定） | 1800 × 6055，长图 |
| `specimen-full-dark-tech.png` | Full 版 | 深色技术风（深底固定） | 1800 × 6055，长图 |
| `specimen-nf-swiss-light.png` | NF 版 | 瑞士网格，浅底深字 | 1800 × 4861，长图 |
| `specimen-nf-swiss-dark.png` | NF 版 | 瑞士网格，深底浅字 | 1800 × 4861，长图 |
| `specimen-nf-paper.png` | NF 版 | 纸样风（浅底固定） | 1800 × 4801，长图 |
| `specimen-full-minimal-light.png` | Full 版 | 极简风，浅底方图 | 2000 × 2000 |
| `specimen-full-minimal-dark.png` | Full 版 | 极简风，深底方图 | 2000 × 2000 |
| `specimen-lig-comparison-dark.png` | Lig 版 | 连字对照 · 代码编辑器风（深底固定） | 1800 × 3988，长图 |
| `specimen-lig-comparison-light.png` | Lig 版 | 连字对照 · 瑞士网格（浅底深字） | 1800 × 3988，长图 |
| `banner-full-2x1.png` | Full 版 | 头图横幅，版式 16 | 2000 × 1000 |
| `specimen-soft-before-after.png` | Soft 版（对照 Full Lig） | 改稿前后对照 · 双栏对称 | 2000 × 5000，竖版 4:5 |
| `specimen-soft-code-editor.png` | Soft 版 | 代码编辑器风（深底固定） | 2000 × 5000，竖版 4:5 |

## 画布与输出

- 长图成品宽 1800，落在规范要求的 1600 到 2400 之间；按 2 倍图制作，逻辑宽 900，没有在逻辑层再乘一次。
- 六张常规长图逻辑高 2400 到 3027，两张连字对照长图 1993，都落在单段不超过 3240 的允许区间内，没有一张需要分段。
- 方图与头图属于精简画布：方图 2000 × 2000，头图 2000 × 1000（2:1），豁免完整五区块与三屏限制。
- 四周安全边距取画布宽度的 9%，瑞士网格两版与浅底连字对照取规范指定的 8% 到 9% 口径。十三张图四边逐像素复检，墨迹占比全部为 0。
- 全部为 sRGB PNG。

## 五个必备区块，顺序固定

六张常规长图都是单栏流，共用一条左边界与一条基线（两张连字对照图是专项检验图，改用双栏对称，见下一节）：

1. **头部**：字体名、字重、版本、授权、日期。字号 40.5 / 30.375 / 22.78 / 17.09，按 1.333 等比。等宽字体里中文占两格，54 像素放不下完整家族名，所以整体降了一级。
2. **字符集总览**：拉丁大小写、数字与西文标点、中文标点、中文常用字、注音与假名、框线几何箭头、Nerd Font 图标；Full 版另加扩展 A、扩展 B、Hangul 音节与字母、兼容汉字、半角片假名、全角拉丁数字。统一按前进宽度排，中文 2 cell、图标 1 cell，不逐字微调位置。只列字体真正覆盖的字，缺字跳过并在终端告警，九张图最终缺字告警为 0。
3. **字号阶梯**：10、12、16、24、36、48、72，每级行距单独取本字号的 1.45 倍。右侧标注按「比正文低一到两级且不小于 10」给字号，大档低两级、小档低一级。
4. **段落样本**：代码编辑器风与深色技术风用一段真实代码替换，行号栏宽三个等宽格、行距 1.5，含 `0O 1lI`、`=> !== ->`、一行中文注释与一行多语字符串；纸样风与瑞士网格用一段 36 字行宽的中文长文。
5. **细节特写**：两到三个真字放大到 200 逻辑像素高（400 成品像素），三处方标按真实墨迹像素定位字腔、收笔角度与笔画端点，图注写明是真实轮廓、非替代稿，标注亦用本字体。

## 附加条：恰好三条

主体版式是单栏流加阶梯递进，共两项；附加条三项，总数五项，未超上限。全图没有页脚台账，版本、字形数与许可证都放在头部元数据里。

- **歧义字符对照条**：紧跟字符集总览。九组 `0 O o Q`、`1 l I | i !`、`5 S s`、`2 Z z`、`8 B`、`rn m`、`cl d`、`. , : ;`，以及单双引号与重音符那一组，每组 32 像素等宽排、组间空一个字宽、组下 10 像素标注特征，再复验一行 12 像素。等宽与编程字体必备，六张长图都有。
- **反白块**：放在字号阶梯之后。深底风格里是浅底块，浅底风格里是深底块；取 10 与 12 两档各一行，块高 90 逻辑像素，不少于三个行高；块外左边缘与正文左边界对齐，块内左边距 24 逻辑像素，大于一个字身。
- **控制字串带**：放在字号阶梯与段落样本之间。`HHOHOOHOO`、`nnonoonoo`、日目日目、口田口田、永国永国、`0000 1111 0123456789`、（永）「国」，取 24 与 36 两档，行距 1.45。

## 风格怎么落地的

- **代码编辑器风**：深底 `#1E1F22`，语法五色，正文对比度 11.8 比 1、关键字 6.9、字符串 10.0、数字 9.2、函数 7.2、注释 5.4、行号 5.0，全部不低于 4.5。默认搭配歧义对照条与控制字串带，同图含浅底反向块。`liga` 开与关各一段并标注实测结论：本字体不含编程连字，两段相同，用来检验等宽对齐。
- **深色技术风**：近黑底 `#121418`，只有一种青绿强调 `#7EE0C0`，段落样本仍是一段真实代码但改为单色，反白样本与正文同页。与代码编辑器的区别在于这里不许多色语法。
- **瑞士网格**：全部左对齐，米白底或深底，单一朱红系强调色，大量留白，层级靠字号与留白，不画一根结构线。浅底与深底各出一版。
- **纸样风**：暖白 `#F5F1E8` 加极轻颗粒，颗粒是正负 2/255，缩略图里看不见。浅底固定风格，只出一张，末尾挂深底反白块。
- **极简风**：方图精简画布，只留头部、一条细分隔线与字号阶梯、细节特写两个样本区块，浅底深底各一版。
- **头图横幅**：版式 16，2:1 精简画布。左侧约四成放头部元数据，右侧约六成放一枚墨迹高 305 逻辑像素的「永」，超过画布高六成；字体名分两行 32 逻辑像素，缩到 640 像素宽仍清楚。豁免完整五区块与字符集总览。

## 连字对照专项图

两张专项图是「另出的检验图」，不冒充完整五区块常规样张，但规范里该守的一条没少。

- **整体骨架**：版式 4 双栏对称。两栏等宽，栏距 30 逻辑像素，左栏标 `calt OFF · 逐字`，右栏标 `calt ON · 连字`，各栏贴本栏左边界，栏内不居中。
- **头部**：字体名、字重、版本、授权、日期齐备，字号 36 / 27 / 20.25 / 15.19，按 1.333 等比。等宽字体里中文占两格，名字长，整体降了一级才不被裁切。
- **主体**：24 组序列逐行对齐，每组整串交给 RAQM 排版，左栏传 `-calt -liga`，右栏传 `+calt +liga`。右侧 10 像素标注写清这组的名字，不只靠颜色表达差异。末行放一组中文，用来证明连字不碰汉字。
- **附加条**：反向块（深底图放浅底块，浅底图放深底块），10 与 12 两档各一行 OFF、一行 ON；页脚台账一行 10 像素，写版本、字形数、许可证与构建号。主体一项加附加条两项，总数三项，未超上限。
- **风格**：深底是代码编辑器风 `#1E1F22`，朱橙强调；浅底是瑞士网格米白底，单一朱红强调。两者都不画结构线、不加颗粒（瑞士网格本就无颗粒，纸样风那一层轻颗粒只属于纸样风）。
- **同图检验**：连字开与关的差别要看得见，所以两张都同图挂反向块，浅底深字与深底浅字都验过 10 与 12 两档小字。

## Soft 分支的两张专项图

两张都是 2000 × 5000、2 倍图、逻辑 1000 × 2500 的竖版 4:5，四边 9% 安全边距逐像素复检，墨迹 0 越界。

- `specimen-soft-before-after.png`：主体用改稿前后对照（版式 13）。左栏标 `BEFORE · Full Lig`、右栏标 `AFTER · Soft`，栏头各有一枚短色条加文字，差异不靠颜色单独表达。内含 `1 l I` 大字、`0 O` 与中韩并排、改动清单、歧义字符对照条（大字 32 与小字 12 各复验一遍）、连字开 / 关两段真代码、浅底反向块与「한 / l」两字细节特写。
- `specimen-soft-code-editor.png`：代码编辑器风（深底固定）。深底 `#1E1F22`、语法五色、行号栏三个等宽格、行距 1.5，十八行真代码含中文与韩文注释、`0O 1lI` 与连字候选；连字开 / 关各一段并标注，等宽格线尺给出 1 cell / 2 cell 实证，末尾浅底反向块验 10 与 12 两档。

除左栏明确标了名字的 BEFORE 之外，全图文字（含标注）都只用被展示的这枚字体。无圆角、无描边、无投影、无渐变、无 emoji。

## 禁止项逐条避开

无描边、无投影、无渐变、无拉伸压扁、无假粗体假斜体、无样机外壳与透视、无做旧纹理（纸样风那层轻颗粒除外）。差异不只靠颜色：连字开与关有文字标注。全图只用被展示的那一枚字体，连标注、编号、图注都不例外，因此不存在「混用第二种字体却不标注」的问题。没有字体文件才需要标「待验」的六项，这里都有真实文件、真实轮廓与 HarfBuzz 实测。十一张图里没有渲染任何 emoji 字符，NF 图标是私用区码位，不是表情符号。

## 复现

```bash
python scripts/render_gallery.py                 # 九张常规样张
python scripts/render_ligature_specimen.py       # 两张连字对照图
```

脚本依赖 fontTools、Pillow 与 NumPy，连字对照还需 Pillow 带 libraqm 的布局引擎；输出 `specimens/` 下十一张 PNG，并在终端打印每张的尺寸、逻辑高、四边安全边距墨迹占比与缺字告警。字体路径写在脚本头部。

---

## English summary

Thirteen images follow `specimen_new.md`: nine regular specimens, two programming-ligature comparison sheets and two Soft-branch sheets. Long images are 1800 pixels wide at 2x (logical width 900), with logical heights from 1993 to 3027, all inside the single-segment limit of 3240. Two square canvases are 2000 x 2000 and one 2:1 banner is 2000 x 1000, both exempt from the full five-block requirement. Safe margins are 8 to 9 percent of canvas width; all four edges of all eleven images were checked pixel by pixel and contain no ink.

The six long images share one left edge and one baseline. The five mandatory blocks appear in fixed order: header with 1.333 modular sizes, character overview aligned on advance widths, a 10-to-72 size ladder with 1.45 leading, a paragraph sample (real code for the two dark styles, a 36-character Chinese passage for the others), and a 200-logical-pixel detail close-up with three marks located from real ink pixels. Exactly three additional strips are used: the ambiguous-glyph strip, a reversed block with 10 and 12 px samples, and a control-string band. With the single-column flow and the stepped ladder as two main layouts, the total is five, within the limit.

The two ligature sheets are separate inspection images rather than full five-block specimens: layout 4 symmetric columns, left `calt OFF`, right `calt ON`, 24 sequences aligned line by line with 10 px labels, a reversed block at 10 and 12 px, and a one-line footer ledger. Dark uses code editor styling, light uses the Swiss grid; both keep the same 1.333 modular header and the same 9 percent safe margins. Fixed-background styles (code editor, dark technical, paper) ship as one image each with a reversed block inside; Swiss grid and minimal square each ship in light and dark versions. The banner follows layout 16 with a 305-logical-pixel 永 on the right. No gradients, outlines, shadows, distortion, fake weights, mock-ups or emoji appear anywhere, and every character, including labels, is set in the font being shown. Run `python scripts/render_gallery.py` for the nine specimens, `python scripts/render_ligature_specimen.py` for the two comparison sheets and `python scripts/render_soft_specimen.py` for the two Soft sheets. The Soft pair uses 2000 × 5000 (4:5, 2x, logical 1000 × 2500): a before/after sheet with a short colour bar plus label on each difference (not colour alone), and a code-editor sheet with five syntax colours, a three-cell gutter, Chinese and Korean comments, ligatures on and off, a cell ruler and a light reversed block at 10 and 12 px.
