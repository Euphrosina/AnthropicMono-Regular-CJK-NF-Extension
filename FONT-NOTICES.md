# 字形来源、构建与授权 / Sources, Build and Licensing

中文在前，英文摘要在后。本仓库只分发字体构建产物与说明文档，**不重新授权任何上游字体**。

## 三路来源

| 来源 | 拿来了什么 | 许可 |
| :--- | :--- | :--- |
| Anthropic Mono Regular | 拉丁字母、原有符号、GSUB 特性与全部垂直度量 | 权利归原权利人，使用前请核对原始条款 |
| Maple Mono NF CN v7.9 | 简体中文、假名、框线、注音、标点、10,379 枚 Nerd Font 图标，以及第三枚的编程连字字形 | SIL OFL 1.1，Copyright 2022 The Maple Mono Project Authors |
| Noto Sans Mono CJK SC 与 Source Han Sans SC | 扩展 A、扩展 B、Hangul 音节与 Jamo、兼容汉字、全角形式、半角片假名及若干符号 | SIL OFL 1.1，Copyright 2014–2025 Adobe |

许可全文分别在 [`OFL-1.1-MAPLE.txt`](./OFL-1.1-MAPLE.txt) 与 [`OFL-1.1-NOTO.txt`](./OFL-1.1-NOTO.txt)。四枚字体的 `name` 表 ID 0 都写入了上游署名。图标集自身（Powerline、Font Awesome、Devicons、Seti-UI、Codicons、Material Design Icons 等）各有自己的许可，随 Maple Mono 一并分发。

## 第一步：NF 版

基底 Anthropic Mono 是 UPM 2000、1 cell 1220、`post.isFixedPitch = 1`、Panose `bProportion = 9`，原有 603 个码位。Maple Mono NF CN 是 UPM 1000、1 cell 600、2 cell 1200。

- 只补 Maple 里基底没有的码位，共 32,595 个，去重后 32,590 副新轮廓。
- 轮廓按 `1220 / 600 = 2.03333` 等比缩放，复合字形递归展开成简单轮廓，不拉伸不压扁。
- 步进按 cell 归类：1 cell 到 1220、2 cell 到 2440、组合音符保持 0。
- 非 BMP 图标 6,890 个靠新建两张 cmap format 12 子表承载。
- 保留 Anthropic Mono 自己的 18 个 GSUB lookup；**未迁移** Maple 的 470 个 calt / cvXX / ssXX，因为拉丁字形名对不上，硬迁会破坏两边的特性表。
- 结果：33,274 字形、33,198 码位，家族 `Anthropic Mono CJK NF`。

脚本：[`scripts/build_mono_nf.py`](./scripts/build_mono_nf.py)，终检：[`scripts/verify_mono_full.py`](./scripts/verify_mono_full.py) 亦覆盖 NF 版。

## 第二步：Full 版

在 NF 版之上，把两路本地 OFL 字体所覆盖、而当时仍缺的字符码位全部补入。

| 来源 | 补入码位 | 补入字形 | 角色 |
| :--- | ---: | ---: | :--- |
| Noto Sans Mono CJK SC（TTC 子字体 7） | 22,762 | 22,642 | 主补：扩展 A/B、Hangul、Jamo、全角、兼容汉字、符号 |
| Source Han Sans SC Regular（OTF） | 42 | 42 | 补 Noto 漏掉的尾巴：扩展 A 末端 4DB6 到 4DBF、统一汉字末端 9FF0 到 9FFF、表意文字描述符、注音扩展与扩展 B 零星几字 |
| 合计 | 22,804 | 22,684 | |

- 缩放倍率与第一步完全一致，仍是 `2.03333`，CFF 三次曲线用 `Cu2QuPen` 转成 TrueType 二次曲线；源 advance 不等于整格时把轮廓在目标格子里水平居中。
- 垂直度量保持基底 2040 / -600，终端行高不变。
- 私用区图标区不让 CJK 源覆盖；上一版所有码位的 cmap 指向与步进变化均为 0。
- 结果：55,958 字形、56,002 码位，距 TrueType 的 65,535 字形上限还剩 9,577 个余量，家族 `Anthropic Mono CJK NF Full`。

脚本：[`scripts/build_mono_full.py`](./scripts/build_mono_full.py)。

## 第三步：Lig 版（编程连字分支）

在 Full 版之上，把 Maple Mono NF CN 的 `calt` 编程连字整套搬来，做成单独一份分支，不动前两枚。

Maple 的连字不是 `liga` 连字表，而是三件套：126 个 type 6 链式上下文 lookup 负责看前后文，120 个 type 1 单替换 lookup 把序列里某个字符换成 `.liga` 连字字形、其余换成 `SPC`（空轮廓但占一格），123 枚辅助字形负责真正的笔画。连字字形的轮廓跨出自己的 advance box，与后面的空格子拼起来正好是整串宽度，所以 `=>` 看着是一支箭，量起来仍是 2440。

| 步骤 | 做法 |
| :--- | :--- |
| 收集 | 取 `calt` 的 126 个 lookup，以及它们通过 `SubstLookupRecord` 引用的 120 个，共 246 个；子表格式为 type 6 的 format 1 / 3 与 type 1 |
| 映射 | 471 个出现过的字形名：348 个有 Unicode 的按码位映射到合并字体真正拥有该码位的字形名；123 个无 Unicode 的复制轮廓 |
| 复制 | 123 枚辅助字形用 `DecomposingRecordingPen` 展开复合字形，按 `1220 / 600 = 2.03333` 等比缩放，advance 统一归到 1220，名字加 `lg_` 前缀 |
| 重写 | 246 个 lookup 深拷贝后逐个重写 Coverage、mapping、Input / Backtrack / LookAhead 里的字形名，并重新编号 `LookupListIndex` |
| 规范 | 所有 Coverage 按新字体的 glyph id 升序重排，避免 OpenType 规范警告；清掉 fontTools 缓存的反向字形映射 |
| 挂载 | 追加到基底 18 个 lookup 之后，共 264 个；`calt` 与 `liga` 两个特性指向同一批新 lookup，挂到全部 2 个 Script 的 DefaultLangSys 与 LangSysRecord |

结果：56,081 字形、56,002 码位，家族 `Anthropic Mono CJK NF Full Lig`，版本 1.2.0。与 Full 版逐码位比对，`cmap` 指向变化 0、步进变化 0；新增的 123 枚字形只活在 `GSUB` 里，不占门牌号。

脚本：[`scripts/build_mono_lig.py`](./scripts/build_mono_lig.py)，终检：[`scripts/verify_mono_lig.py`](./scripts/verify_mono_lig.py)，样张：[`scripts/render_ligature_specimen.py`](./scripts/render_ligature_specimen.py)。

## 第四步：Soft 分支（可读性微调）

起于一条读者反馈：`1` 与 `l` 在小字号下难分，圆头中文配方头韩文割裂。没有引入新字体源，只在 Lig 版的 `glyf` 二次轮廓上做两件事。

- **`one` / `l`**：取自 Maple Mono NF CN v7.9，也就是原本搬来中文、假名、框线、NF 图标与连字字形的同一路源。按 `1220 / 600 = 2.03333` 等比缩放，基线 `y = 0` 对齐，字形名不变，GSUB 引用照旧认得；缩放后失效的 hinting 换成空指令。`I`、`0`、`O` 与其余西文一字未动。
- **Hangul 圆化**：遍历 `U+AC00–D7A3`、`U+1100–11FF`、`U+3130–318F` 共 11,522 个码位对应的 11,521 枚去重字形。先找平切端面（短边 96 到 215 单位、两侧长边至少 2.2 倍且近似反平行、端面与长边垂直），换成向外凸的两段二次贝塞尔半圆帽；再把 65° 到 115° 的 on-curve 直角沿两边回退，以原角点作控制点拉一段二次曲线，凸角切圆、凹角填圆，避开 `ㅅ` 之类的斜笔交叉。`U+115F` 与 `U+1160` 是空 Jamo 填充位，跳过。
- 圆帽半径由中文圆头的实际几何反推，不是滤镜柔边；笔画骨架、字腔比例与部件位置全部保留。
- 只改 `glyf` 坐标与 `name` 表；`cmap`、`hmtx`、`maxp`、`GSUB`、`GPOS` 一律不动。
- 脚本：[`scripts/build_mono_soft.py`](./scripts/build_mono_soft.py)、[`scripts/round_hangul.py`](./scripts/round_hangul.py)、[`scripts/render_soft_specimen.py`](./scripts/render_soft_specimen.py)；实测台账 [`build_soft_report.json`](./build_soft_report.json)，完整说明见 [`SOFT-BRANCH.md`](./SOFT-BRANCH.md)。
- **授权没有新增一方**：Hangul 仍是对 Adobe OFL 1.1 派生字形的几何修改，`one` / `l` 仍来自 Maple 那一路；两份许可全文照旧随仓库附带，第四枚的 `name` 表同样写入上游署名。

## 逐项核对过的数字

- Noto Sans Mono CJK SC 的 44,810 个字符码位全部在 Full 版里，缺失 0。
- Maple 的 10,379 个私用区图标码位全部在两枚字体里，缺失 0。
- 扩展 A 6,592 / 6,592、统一汉字 20,992 / 20,992、Hangul 音节 11,172 / 11,172、Jamo 256 / 256、半角片假名 63 / 63、CJK 标点 64 / 64，全部满格。
- `fc-scan` 回报 `spacing 90`（等宽）、`weight 80`（Regular）；`post.isFixedPitch = 1`，Panose `bProportion = 9`。
- Lig 版：HarfBuzz 26 组样本里 24 组真连上，**总 advance 变化 0**；默认不传特性时连字即开；中文、Hangul、假名与 NF 图标不受影响。`&&`、`::`、`www`、`TODO`、`FIXME`、`<>`、`[]`、`{}`、`+++` 上游本就无规则，照单全收。
- HarfBuzz 实测：`中文终端` 四字皆 2440、`한글` 二字皆 2440、`ｱ` 1220、`Ａ` 2440、图标 1220。
- 全字体只有四种步进：1220、2440、0、1232（基底原有的四个小例外）。

终检脚本：[`scripts/verify_mono_full.py`](./scripts/verify_mono_full.py)。

## 仍然空着的座位

- 扩展 B 及以后只有上游合计给的 2,109 字，其余 40,611 个非 BMP 汉字不在本地源里；单文件字形上限也装不下全部。
- 兼容汉字 146 个、注音 5 个、平假名 3 个、全角形式 15 个是 Unicode 未分配或保留码位，上游同样没有字形。
- 希腊 79 / 144、西里尔 130 / 256，来自 Maple，Noto 没有更多可补。
- NF 与 Full 两版没有编程连字，保留 Anthropic Mono 原本的 18 个 lookup；连字只在第三枚 Lig 版里，`calt` 与 `liga` 均可用。

## 授权，认真说

按 SIL OFL 1.1 的要求，含这些字形的文件属于衍生字体：

- 分发时必须附上许可文本与原始版权声明，本仓库已随附两份全文；
- 不得使用 `Noto` 或 `Source` 等保留字体名，三枚字体都换了新家族名；
- 衍生字体本身须以 OFL 1.1 授权，不能单独声明成 MIT 或闭源；
- 拉丁部分仍归 Anthropic Mono 的权利人，能否使用、再分发、商用请核对它的原始条款。

因此这一版的授权是「两路明确的 OFL 1.1，加一路以上游条款为准」；第三枚的连字字形同样属于 Maple 那一路，没有另起一套说法。本仓库没有替任何一路擅自点头。README、样张、脚本与 `.gitattributes` 由本仓库维护，可随仓库一起引用。

---

## English summary

Three sources. Latin glyphs, original metrics and the 18 existing GSUB lookups come from Anthropic Mono, whose own terms govern their use. Chinese, kana, box drawing, all 10,379 Nerd Font icons and the Lig build's programming ligature glyphs come from Maple Mono NF CN v7.9 under SIL OFL 1.1. Extension A/B, Hangul, jamo, compatibility ideographs, fullwidth forms and halfwidth kana come from Noto Sans Mono CJK SC and Source Han Sans SC under SIL OFL 1.1. Both license texts ship in the repository and the upstream credits are written into each font's `name` table ID 0.

The NF build adds 32,595 codepoints from Maple to the untouched 603-codepoint base, scaling outlines by `1220 / 600 = 2.03333` and classifying advances as 1220, 2440 or 0; format 12 subtables carry the 6,890 non-BMP icons. The Full build then adds 22,804 more codepoints from two local OFL sources at the same scale, converting CFF cubics to TrueType quadratics, leaving the PUA icon range and all previous advances untouched. Final counts are 33,274 glyphs / 33,198 codepoints and 55,958 glyphs / 56,002 codepoints, with 9,577 glyph slots still free under the 65,535 ceiling.

A fourth step builds the Soft branch without any new source: `one` / `l` come from the same Maple font already used for Chinese and icons, and 11,507 Hangul glyphs are softened geometrically (half-circle caps on flat terminals, quadratic rounding on near-right corners). `cmap`, advances, glyph count and GSUB are unchanged, and no new rights holder is added. A third step builds the Lig branch: 126 chain-context lookups, 120 single substitutions and 123 auxiliary glyphs from Maple were mapped by codepoint or copied at the same `2.03333` scale, then appended to the base 18 lookups (264 total) under both `calt` and `liga`. It reaches 56,081 glyphs with zero change to `cmap` or advances. HarfBuzz ligates 24 of 26 sample strings with zero change to total advance; CJK, Hangul, kana and icons are unaffected.

Verification: all 44,810 Noto character codepoints and all 10,379 Maple PUA icons are present; Extension A, Unified Ideographs, Hangul syllables, jamo, halfwidth kana and CJK punctuation are full. `fc-scan` reports monospaced Regular; HarfBuzz confirms two-cell CJK and one-cell icons. Remaining gaps are upstream coverage (2,109 of Extension B) and Unicode reserved codepoints. The first two builds keep their original 18 lookups and have no programming ligatures by design.

Under the OFL this is a derivative font: ship the license texts, do not use the reserved names `Noto` or `Source`, and license the derivative under OFL 1.1 rather than declaring it MIT or proprietary. Latin glyphs remain governed by Anthropic Mono's own terms.
