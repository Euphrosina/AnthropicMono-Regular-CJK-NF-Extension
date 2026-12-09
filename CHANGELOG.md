# 更新日志 / Changelog

两枚字体的来路，按时间顺序记下来。中文在前，英文摘要在后。

## v1.0.0 · 2026-12-08 · NF 版

第一枚字体落地。

- 以 Anthropic Mono Regular 为基底，原有 603 个码位一字未动。
- 从 Maple Mono NF CN v7.9 补入简体中文、假名、框线、注音与标点，以及 10,379 枚 Nerd Font 图标。
- 轮廓按 `1220 / 600` 等比缩放，1 cell 1220、2 cell 2440，组合音符保持零宽。
- 新建两张 cmap format 12 子表，承载 6,890 个 `U+F0000+` 的非 BMP 图标。
- 保留基底 18 个 GSUB lookup，未迁移 Maple 的 calt 与 cvXX 系列。
- 家族名 `Anthropic Mono CJK NF`，33,274 字形、33,198 码位。

## v1.1.0 · 2026-12-08 · Full 版与样张

同一天，把缺口一次补满，并把纸铺开。

- 从 Noto Sans Mono CJK SC 补入 22,762 个码位，从 Source Han Sans SC 补入尾巴上的 42 个码位，共新增 22,684 副轮廓。
- 扩展 A、统一汉字、Hangul 音节、Jamo、半角片假名与 CJK 标点六个区段坐到满格。
- 家族名 `Anthropic Mono CJK NF Full`，55,958 字形、56,002 码位，字形上限还剩 9,577 个余量。
- 两枚字体的 `name` 表 ID 0 写入三路上游署名，随仓库附上两份 SIL OFL 1.1 全文。
- 按 `specimen_new.md` 铺了九张不同风格的预览图：代码编辑器风、深色技术风、瑞士网格、纸样风、极简风与头图横幅，浅底深底各验过小字与反白。
- 新建本仓库，中文 README 为主、英文 README 为次，全仓不带一个 emoji 字符。

## v1.2.0 · 2026-12-08 · 编程连字分支

第三枚字体落地，前两枚一个点没动。

- 把 Maple Mono NF CN 的 `calt` 编程连字整套搬来：126 个链式上下文 lookup、120 个单替换 lookup、123 枚连字与序列件字形。
- 有 Unicode 的输入字形按码位映射，无 Unicode 的辅助字形复制轮廓并按 `2.03333` 等比缩放，advance 统一归到 1220。
- 246 个 lookup 深拷贝后重写字形名与引用编号，追加到基底 18 个之后，共 264 个；`calt` 与 `liga` 两个特性都挂在全部 2 个 Script 上。
- Coverage 按新 glyph id 升序重排，清掉 fontTools 缓存的反向字形映射，编译无规范警告。
- 家族名 `Anthropic Mono CJK NF Full Lig`，56,081 字形、56,002 码位；与 Full 版逐码位比对，`cmap` 指向与步进变化都是 0。
- HarfBuzz 26 组样本里 24 组真连上，总 advance 变化 0；默认即开，中文、Hangul、假名与图标不受影响。
- 新增两张连字专项对照图：代码编辑器风深底与瑞士网格浅底，左栏关、右栏开，24 组逐行对齐。
- 双语 README、样张说明、来源说明与本篇都补上了第三枚；全仓依旧没有一个 emoji 字符。

## v1.3.0 · 2026-12-09 · Soft 分支

第四枚字体落地，前三枚一个点没动。起于一条留言：`1` 和 `l` 不好区分，圆头的中文配方头的韩文有点割裂。

- `one` 与 `l` 换成同源 Maple Mono NF CN v7.9 的圆头造型，按 `1220 / 600 = 2.03333` 等比缩放、基线对齐；`I`、`0`、`O` 与其余西文一个点没动。
- 韩文 `U+AC00–D7A3`、`U+1100–11FF`、`U+3130–318F` 共 11,522 个码位、11,521 枚去重字形，实际改动 11,507 枚：平切端面换半圆帽，近直角用二次曲线磨圆。64,518 处圆帽、191,277 处圆角，bbox 越界 0。
- 没有引入新字体源，也没有新增授权方；是在现有 `glyf` 二次轮廓上做几何手术。
- `cmap` 逐码位一致、全部 advance 零变化、56,081 字形、264 个 GSUB lookup 全在；中文、假名、10,379 枚 NF 图标轮廓逐点一致；`fc-scan` 仍报 spacing 90 / weight 80。
- 抽 300 个随机音节量墨迹面积：平均 3.6%、中位 3.1%、最大 16.7%，无一字超过 20%；放大目检过 `뜪` `돆` `뜍` `킦` `놤` `깈`。
- 家族名 `Anthropic Mono CJK NF Full Lig Soft`，约 27 MB。
- 新增两张样张：改稿前后对照（双栏对称）与代码编辑器风，同图浅底反向块验 10 / 12 两档；`SOFT-BRANCH.md`、`build_soft_report.json` 与三个脚本一并入库。
- 双语 README、样张说明、来源说明与本篇都补上第四枚；全仓依旧没有一个 emoji 字符。

## 还没做的事

- 扩展 B 以后的生僻字，仍受上游覆盖与 TrueType 字形上限约束。
- 400 以外的静态字重。
- 给 NF 版也做一枚轻量连字分支（目前只有 Full Lig 一枚）。

---

## English summary

**v1.0.0 (2026-12-08, NF build):** Anthropic Mono Regular kept all 603 original codepoints; Maple Mono NF CN v7.9 supplied Simplified Chinese, kana, box drawing, Bopomofo and 10,379 Nerd Font icons. Outlines scaled by `1220 / 600`, advances classified as 1220 / 2440 / 0, two new format 12 subtables carried 6,890 non-BMP icons, and the 18 base GSUB lookups were kept. Result: 33,274 glyphs, 33,198 codepoints.

**v1.2.0 (2026-12-08, programming ligature branch):** A third font, `Anthropic Mono CJK NF Full Lig`, brings Maple's `calt` ligatures over without touching the first two. 126 chain-context lookups, 120 single substitutions and 123 auxiliary glyphs were mapped by codepoint or copied at the same `2.03333` scale, then appended to the base 18 lookups (264 total) under both `calt` and `liga`. Result: 56,081 glyphs, 56,002 codepoints, zero change to `cmap` or advances. HarfBuzz ligates 24 of 26 samples with zero change to total advance; CJK, Hangul, kana and icons are unaffected. Two ligature comparison sheets were added, and all documentation updated. The repository still contains no emoji.

**v1.1.0 (2026-12-08, Full build and specimens):** Noto Sans Mono CJK SC added 22,762 codepoints and Source Han Sans SC added the last 42, for 22,684 new outlines at the same scale. Extension A, Unified Ideographs, Hangul syllables, jamo, halfwidth kana and CJK punctuation became full. Result: 55,958 glyphs, 56,002 codepoints, with 9,577 slots spare. Upstream credits were written into `name` ID 0, both OFL texts were attached, and nine specimens in five styles plus a banner were laid out following `specimen_new.md`. The Chinese README is primary, the English one secondary, and the repository contains no emoji characters.

**v1.3.0 (2026-12-09, Soft branch):** A fourth build, `Anthropic Mono CJK NF Full Lig Soft`, answers a reader's note that `1` and `l` blur together and square-ended Hangul clashes with round-ended Chinese. `one` and `l` were taken from the same Maple Mono NF CN v7.9 source and scaled by `2.03333`; `I`, `0` and `O` were left alone. 11,507 Hangul glyphs were softened geometrically — flat stroke terminals became half-circle caps and near-right corners were rounded with quadratic curves, 64,518 caps and 191,277 corners in all, with zero bbox overflow. No new font source and no new rights holder were introduced. `cmap`, every advance, all 56,081 glyph slots and all 264 GSUB lookups are unchanged; Chinese, kana and NF icons are point-for-point identical. Across 300 random syllables the ink area moves 3.6 percent on average and 16.7 percent at most. Two new specimens, `SOFT-BRANCH.md`, a build report and three scripts were added; the repository still contains no emoji.

**Still open:** rarer ideographs beyond Extension B, weights other than 400, and a lightweight ligature branch of the NF build (only Full Lig exists so far).
