# 字形来源、构建与授权 / Sources, Build and Licensing

中文在前，英文摘要在后。本仓库只分发字体构建产物与说明文档，**不重新授权任何上游字体**。

## 三路来源

| 来源 | 拿来了什么 | 许可 |
| :--- | :--- | :--- |
| Anthropic Mono Regular | 拉丁字母、原有符号、GSUB 特性与全部垂直度量 | 权利归原权利人，使用前请核对原始条款 |
| Maple Mono NF CN v7.9 | 简体中文、假名、框线、注音、标点与 10,379 枚 Nerd Font 图标 | SIL OFL 1.1，Copyright 2022 The Maple Mono Project Authors |
| Noto Sans Mono CJK SC 与 Source Han Sans SC | 扩展 A、扩展 B、Hangul 音节与 Jamo、兼容汉字、全角形式、半角片假名及若干符号 | SIL OFL 1.1，Copyright 2014–2025 Adobe |

许可全文分别在 [`OFL-1.1-MAPLE.txt`](./OFL-1.1-MAPLE.txt) 与 [`OFL-1.1-NOTO.txt`](./OFL-1.1-NOTO.txt)。两枚字体的 `name` 表 ID 0 都写入了上游署名。图标集自身（Powerline、Font Awesome、Devicons、Seti-UI、Codicons、Material Design Icons 等）各有自己的许可，随 Maple Mono 一并分发。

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

## 逐项核对过的数字

- Noto Sans Mono CJK SC 的 44,810 个字符码位全部在 Full 版里，缺失 0。
- Maple 的 10,379 个私用区图标码位全部在两枚字体里，缺失 0。
- 扩展 A 6,592 / 6,592、统一汉字 20,992 / 20,992、Hangul 音节 11,172 / 11,172、Jamo 256 / 256、半角片假名 63 / 63、CJK 标点 64 / 64，全部满格。
- `fc-scan` 回报 `spacing 90`（等宽）、`weight 80`（Regular）；`post.isFixedPitch = 1`，Panose `bProportion = 9`。
- HarfBuzz 实测：`中文终端` 四字皆 2440、`한글` 二字皆 2440、`ｱ` 1220、`Ａ` 2440、图标 1220。
- 全字体只有四种步进：1220、2440、0、1232（基底原有的四个小例外）。

终检脚本：[`scripts/verify_mono_full.py`](./scripts/verify_mono_full.py)。

## 仍然空着的座位

- 扩展 B 及以后只有上游合计给的 2,109 字，其余 40,611 个非 BMP 汉字不在本地源里；单文件字形上限也装不下全部。
- 兼容汉字 146 个、注音 5 个、平假名 3 个、全角形式 15 个是 Unicode 未分配或保留码位，上游同样没有字形。
- 希腊 79 / 144、西里尔 130 / 256，来自 Maple，Noto 没有更多可补。
- 编程连字未迁移，`liga` 对 `=> !== ->` 与 `ff fi fl` 都不产生替换，样张里如实标注。

## 授权，认真说

按 SIL OFL 1.1 的要求，含这些字形的文件属于衍生字体：

- 分发时必须附上许可文本与原始版权声明，本仓库已随附两份全文；
- 不得使用 `Noto` 或 `Source` 等保留字体名，两枚字体都换了新家族名；
- 衍生字体本身须以 OFL 1.1 授权，不能单独声明成 MIT 或闭源；
- 拉丁部分仍归 Anthropic Mono 的权利人，能否使用、再分发、商用请核对它的原始条款。

因此这一版的授权是「两路明确的 OFL 1.1，加一路以上游条款为准」。本仓库没有替任何一路擅自点头。README、样张、脚本与 `.gitattributes` 由本仓库维护，可随仓库一起引用。

---

## English summary

Three sources. Latin glyphs, original metrics and the 18 existing GSUB lookups come from Anthropic Mono, whose own terms govern their use. Chinese, kana, box drawing and all 10,379 Nerd Font icons come from Maple Mono NF CN v7.9 under SIL OFL 1.1. Extension A/B, Hangul, jamo, compatibility ideographs, fullwidth forms and halfwidth kana come from Noto Sans Mono CJK SC and Source Han Sans SC under SIL OFL 1.1. Both license texts ship in the repository and the upstream credits are written into each font's `name` table ID 0.

The NF build adds 32,595 codepoints from Maple to the untouched 603-codepoint base, scaling outlines by `1220 / 600 = 2.03333` and classifying advances as 1220, 2440 or 0; format 12 subtables carry the 6,890 non-BMP icons. The Full build then adds 22,804 more codepoints from two local OFL sources at the same scale, converting CFF cubics to TrueType quadratics, leaving the PUA icon range and all previous advances untouched. Final counts are 33,274 glyphs / 33,198 codepoints and 55,958 glyphs / 56,002 codepoints, with 9,577 glyph slots still free under the 65,535 ceiling.

Verification: all 44,810 Noto character codepoints and all 10,379 Maple PUA icons are present; Extension A, Unified Ideographs, Hangul syllables, jamo, halfwidth kana and CJK punctuation are full. `fc-scan` reports monospaced Regular; HarfBuzz confirms two-cell CJK and one-cell icons. Remaining gaps are upstream coverage (2,109 of Extension B), Unicode reserved codepoints, and programming ligatures, which were deliberately not migrated because Maple's lookup glyph names do not match Anthropic Mono's.

Under the OFL this is a derivative font: ship the license texts, do not use the reserved names `Noto` or `Source`, and license the derivative under OFL 1.1 rather than declaring it MIT or proprietary. Latin glyphs remain governed by Anthropic Mono's own terms.
