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

## 还没做的事

- 扩展 B 以后的生僻字，仍受上游覆盖与 TrueType 字形上限约束。
- 400 以外的静态字重。
- 编程连字：上游特性表的字形名与基底对不上，暂不迁移。

---

## English summary

**v1.0.0 (2026-12-08, NF build):** Anthropic Mono Regular kept all 603 original codepoints; Maple Mono NF CN v7.9 supplied Simplified Chinese, kana, box drawing, Bopomofo and 10,379 Nerd Font icons. Outlines scaled by `1220 / 600`, advances classified as 1220 / 2440 / 0, two new format 12 subtables carried 6,890 non-BMP icons, and the 18 base GSUB lookups were kept. Result: 33,274 glyphs, 33,198 codepoints.

**v1.1.0 (2026-12-08, Full build and specimens):** Noto Sans Mono CJK SC added 22,762 codepoints and Source Han Sans SC added the last 42, for 22,684 new outlines at the same scale. Extension A, Unified Ideographs, Hangul syllables, jamo, halfwidth kana and CJK punctuation became full. Result: 55,958 glyphs, 56,002 codepoints, with 9,577 slots spare. Upstream credits were written into `name` ID 0, both OFL texts were attached, and nine specimens in five styles plus a banner were laid out following `specimen_new.md`. The Chinese README is primary, the English one secondary, and the repository contains no emoji characters.

**Still open:** rarer ideographs beyond Extension B, weights other than 400, and programming ligatures whose upstream glyph names do not match the base font.
