# AnthropicMono-Regular-CJK-NF-Extension

> In one breath: we gave Anthropic Mono, a little house that only knew Latin letters, Chinese characters, kana, Hangul syllables, more than ten thousand Nerd Font icons, and one extra page of programming ligatures that only turns while you write code. In the first three builds the Latin skeleton is untouched. CJK takes two cells, an icon takes one, `=>` quietly turns into an arrow, and still no column has to shove its neighbour. A fourth build, Soft, sands two rough edges: it pulls `1` and `l` apart and lets Hangul end in the same round terminals as the Chinese.

[中文版](./README.md) · [English version](./README.en.md)

[![version 1.3.0](https://img.shields.io/badge/version-1.3.0-2f6f4f?style=flat-square)](./README.en.md#specifications) [![56,081 glyphs](https://img.shields.io/badge/glyphs-56%2C081-3b6ea5?style=flat-square)](./README.en.md#how-many-characters-it-knows) [![programming ligatures](https://img.shields.io/badge/ligatures-calt%20%2B%20liga-c678dd?style=flat-square)](./README.en.md#the-page-of-programming-ligatures) [![10,379 NF icons](https://img.shields.io/badge/NF%20icons-10%2C379-d98b2b?style=flat-square)](./README.en.md#ten-thousand-three-hundred-and-seventy-nine-little-icons) [![UPM 2000](https://img.shields.io/badge/UPM-2000-6a5acd?style=flat-square)](./README.en.md#specifications) [![fixed pitch](https://img.shields.io/badge/pitch-fixed-2f6f4f?style=flat-square)](./README.en.md#the-small-matter-of-being-monospaced) [![license OFL 1.1 + upstream](https://img.shields.io/badge/license-OFL%201.1%20%2B%20upstream-orange?style=flat-square)](./FONT-NOTICES.md) [![Soft branch](https://img.shields.io/badge/Soft-rounded%20Hangul-8f7a66?style=flat-square)](./SOFT-BRANCH.md) [![GitHub stars](https://img.shields.io/github/stars/Euphrosina/AnthropicMono-Regular-CJK-NF-Extension?style=flat-square)](https://github.com/Euphrosina/AnthropicMono-Regular-CJK-NF-Extension/stargazers)

![Repository banner: on a dark ground the left side carries the family name, weight, version and license, while the right side holds a single 永 enlarged past three fifths of the canvas, with a line of Chinese, Hangul, Extension A and halfwidth kana beneath it](./specimens/banner-full-2x1.png)

## Who lives here

GitHub's own documentation suggests that a README should answer, in order, what a project does, why it is useful, how to begin, where to get help and who maintains it. We follow that order, at a gentle walking pace.

**What it does.** It turns a monospaced Latin font into a static font that can write Latin, Chinese, Japanese kana, Hangul syllables and Nerd Font icons in the same terminal line. All 603 original Anthropic Mono codepoints are untouched, down to the last dot. The newcomers take their seats by the grid: narrow ones in one cell, CJK in two, none of them stepping half a pace too far. A third build also brings in Maple's programming ligatures, so `=>`, `!==` and `->` join hands without claiming a single extra cell.

**Why it is useful.** Terminals fear two things above all: a Chinese character falling into a tofu box, and a line where CJK suddenly grows wider than the letters before it, so every column after it leans sideways. This font ties Latin, CJK, Hangul and icons to one `unitsPerEm`. One cell is 1220, two cells are 2440, and both `post.isFixedPitch` and the Panose proportion hold up a small sign reading "I am monospaced". A Chinese comment beside `git status` can therefore stand on the same invisible vertical line as the English above it.

**Who it is for.** People who write terminal themes, people who dress up their prompt, people who slip a Chinese line into their code, people who like `=>` to become a small arrow, or people who simply want the little file icons in `ls` to stop being hollow squares. It is a font file, not an npm package, and it asks for no build step.

## A first look

Thirteen images, laid out one by one according to the [type specimen rules](./SPECIMENS.md): nine regular specimens in five styles, light-on-dark and dark-on-light both checked, plus two ligature comparison sheets with the same sequences set side by side, off on the left and on on the right, plus two sheets for the Soft branch. The fixed-background ones carry a reversed block inside the same image. Every character in those pictures, including the labels and the page numbers, was set in the very font being shown. No second typeface was smuggled in to hold the scene up.

![Code editor specimen: dark ground, five syntax colours, a three-cell gutter, an ambiguous-glyph strip, a size ladder, a light reversed block, real code and a detail close-up](./specimens/specimen-nf-code-editor.png)

![Code editor specimen for the Full build: the character overview adds Extension A, Extension B, Hangul syllables and jamo, compatibility ideographs and halfwidth kana](./specimens/specimen-full-code-editor.png)

![Dark technical specimen: near-black ground with a single mint accent, reversed samples on the same page, and a real code excerpt as the paragraph sample](./specimens/specimen-full-dark-tech.png)

![Swiss grid specimen, light: off-white ground, everything flush left, one vermilion accent, generous white space, five blocks sharing a single left edge](./specimens/specimen-nf-swiss-light.png)

![Swiss grid specimen, dark: the very same content, checking small sizes and reversed type against a dark ground](./specimens/specimen-nf-swiss-dark.png)

![Paper specimen: warm white with a barely visible grain, a 36-character Chinese paragraph and a deep reversed block at the end](./specimens/specimen-nf-paper.png)

![Minimal square specimen, light: 2000 pixels square, one hairline rule, only a size ladder and the two characters 永 and 文 enlarged](./specimens/specimen-full-minimal-light.png)

![Minimal square specimen, dark: the same content, checking small type and enlarged outlines against a dark ground](./specimens/specimen-full-minimal-dark.png)

![Ligature comparison, dark: code editor style, left column calt OFF glyph by glyph, right column calt ON ligated, twenty-four sequences aligned line by line, with a light reversed block at the end](./specimens/specimen-lig-comparison-dark.png)

![Ligature comparison, light: Swiss grid with a single vermilion accent, the same content checking dark-on-light and reversed type](./specimens/specimen-lig-comparison-light.png)

![Soft before and after: left column Full Lig with square-ended Hangul and nearly identical 1 / l / I, right column Soft with a flag, a hook tail and rounded Hangul, followed by an ambiguous-glyph strip, real code and a light reversed block](./specimens/specimen-soft-before-after.png)

![Soft code editor specimen: dark ground, five syntax colours, a three-cell gutter, Chinese and Korean comments, ligatures on and off, a cell ruler and a light reversed block](./specimens/specimen-soft-code-editor.png)

Which block, which patch of white space, which label size: all of it is written down in [SPECIMENS.md](./SPECIMENS.md). Every image uses a relative path, so a fork, another branch or a local `git clone` keeps the pictures where they belong.

## Taking it home

Nothing to install, only files to pick up.

```bash
git clone https://github.com/Euphrosina/AnthropicMono-Regular-CJK-NF-Extension.git
cd AnthropicMono-Regular-CJK-NF-Extension
ls -lh *.ttf
```

Four `.ttf` files, about 100 MB together:

```text
AnthropicMono-Regular-CJK-NF.ttf                 20M
AnthropicMono-Regular-CJK-NF-Full.ttf            26M
AnthropicMono-Regular-CJK-NF-Full-Lig.ttf        26M
AnthropicMono-Regular-CJK-NF-Full-Lig-Soft.ttf   28M
```

Then install by system:

- **macOS**: double-click the `.ttf` and choose Install Font in Font Book, or drop it into `~/Library/Fonts/`.
- **Windows**: right-click the `.ttf` and choose Install for all users, or drag it into `C:\Windows\Fonts`.
- **Linux**: put it in `~/.local/share/fonts/`, then run `fc-cache -fv`.

Set your terminal font to `Anthropic Mono CJK NF`, `Anthropic Mono CJK NF Full`, `Anthropic Mono CJK NF Full Lig` for ligatures, or `Anthropic Mono CJK NF Full Lig Soft` for legible `1` / `l` and rounded Hangul. If an app still shows the old outlines, close it and open it again; font caches occasionally need a gentle tap.

> [!NOTE]
> All four files are ordinary TrueType, the largest about 28 MB, well below GitHub's 100 MB per-file limit, so Git LFS is not used. The `.gitattributes` file only marks `.ttf`, `.png` and `.zip` as binary, so Git does not kindly try to diff them as text.

## A first try

The smallest step, in the terminal:

```bash
printf '\ue0b0 \uf07c \U000f0001 中文 漢字 한글 あア 㐀 ｱ Ａ 0O 1lI\n'
```

What to expect: `Anthropic` keeps its old face, CJK follows at a tidy two cells, icons take one cell, no tofu boxes, no character poking its head above the line. Honestly, in the first three builds `1` and `l` are both "a stem and a foot" and do blur together at small sizes; the Soft build is the one that separates them. `0` and `O` keep their own tempers in all four.

With the ligature build, try one more line:

```bash
printf 'const ok = a => b !== c;  // => !== -> <= >=\n'
```

`=>` folds into an arrow, `!==` becomes three barred strokes, and `->` ends in an arrowhead. To turn ligatures off, disable `calt` and `liga` in an editor that exposes font features, or simply pick one of the two non-ligature builds.

In CSS, declare all four and let Full, Lig and Soft each cover their own ground:

```css
@font-face {
  font-family: "Anthropic Mono CJK NF";
  src: url("./AnthropicMono-Regular-CJK-NF.ttf") format("truetype");
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}

@font-face {
  font-family: "Anthropic Mono CJK NF Full";
  src: url("./AnthropicMono-Regular-CJK-NF-Full.ttf") format("truetype");
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}

@font-face {
  font-family: "Anthropic Mono CJK NF Full Lig";
  src: url("./AnthropicMono-Regular-CJK-NF-Full-Lig.ttf") format("truetype");
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}

@font-face {
  font-family: "Anthropic Mono CJK NF Full Lig Soft";
  src: url("./AnthropicMono-Regular-CJK-NF-Full-Lig-Soft.ttf") format("truetype");
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}
```

Write `font-weight: 400` and nothing else. This is a static single weight with no continuous 100-to-700 range; when you ask for `bold`, the browser synthesises it. That is the browser's idea, not another skeleton hiding in the file.

## How the four builds divide the work

| File | Who lives inside | For whom |
| :--- | :--- | :--- |
| `AnthropicMono-Regular-CJK-NF.ttf` | Latin, Simplified Chinese, kana, box drawing and 10,379 NF icons | Anyone who wants the lighter bag for daily terminal use |
| `AnthropicMono-Regular-CJK-NF-Full.ttf` | All of the above, plus Extension A, the full Unified Ideographs block, Hangul, jamo, fullwidth forms and compatibility ideographs | Anyone meeting rare characters or Korean, or who simply wants it all at once |
| `AnthropicMono-Regular-CJK-NF-Full-Lig.ttf` | Every codepoint of Full, plus 246 ligature lookups and 123 ligature glyphs from Maple | Anyone who wants `=>` to become an arrow without giving up the full character set |
| `AnthropicMono-Regular-CJK-NF-Full-Lig-Soft.ttf` | Every codepoint of Lig, with `1` / `l` pulled apart and 11,507 Hangul glyphs rounded | Anyone who reads small `1lI` and wants Hangul to sit beside round-ended Chinese |

The four carry different family names, so installing them together causes no quarrel. The earlier file was not edited in place; Full, Lig and Soft are separate builds. A codepoint-by-codepoint comparison shows zero changes to the old `cmap` targets and zero changes to the old advances.

## The small matter of being monospaced

One cell is 1220, two cells are 2440. CJK, kana, Hangul and fullwidth letters take two; halfwidth kana and Nerd Font icons take one. When a source advance is not a whole number of cells, the outline is centred inside the target cell, never stretched and never squeezed.

HarfBuzz measured them one by one: all four characters of `中文终端` advance 2440, both of `한글` advance 2440, `ｱ` is 1220, `Ａ` is 2440, and icons such as `` and `U+F0001` are 1220. `fc-scan` reports `spacing 90` (monospaced) and `weight 80` (Regular).

The whole font has only four advance values: 1220, 2440, 0 for combining marks, and 1232 for four small exceptions already present in the base font, as if a pointed corner wanted to peek out.

## Specifications

| Item | NF build | Full build | Lig build | Soft build |
| :--- | ---: | ---: | ---: | ---: |
| Format | Static single-weight TrueType | Static single-weight TrueType | Static single-weight TrueType | Static single-weight TrueType |
| Weight | Regular 400 | Regular 400 | Regular 400 | Regular 400 |
| `unitsPerEm` | 2000 | 2000 | 2000 | 2000 |
| Glyphs | 33,274 | 55,958 | 56,081 | 56,081 |
| Codepoints | 33,198 | 56,002 | 56,002 | 56,002 |
| Non-BMP codepoints | 6,890 | 9,484 | 9,484 | 9,484 |
| NF icons | 10,379 | 10,379 | 10,379 | 10,379 |
| `GSUB` lookups | 18 | 18 | 264 | 264 |
| Ligature rules | none | none | 246 lookups / 123 glyphs | 246 lookups / 123 glyphs |
| 1 cell / 2 cell | 1220 / 2440 | 1220 / 2440 | 1220 / 2440 | 1220 / 2440 |
| `hhea` ascent / descent | 2040 / -600 | 2040 / -600 | 2040 / -600 | 2040 / -600 |
| File size | about 20 MB | about 26 MB | about 26 MB | about 27 MB |

The Lig build's 56,081 glyphs are exactly the Full build's 55,958 plus 123 ligature and sequence glyphs. Not one codepoint was added: ligatures live in `GSUB` and take no door number in `cmap`. Soft starts from Lig and only softens Hangul outlines and replaces two Latin glyphs; glyph count, codepoint count and lookup count are all identical.

`unitsPerEm` is how many squares one em is cut into. Anthropic Mono was already 2000; Maple Mono NF CN and Noto Sans CJK are 1000, so every borrowed outline was multiplied by `1220 / 600 = 2.03333`, exactly the same factor as the first batch of Chinese. New characters and old ones stand together without one of them looking plumper. Vertical metrics stay at the base values, so terminal line height does not move.

## The page of programming ligatures

The first two builds set every character down one by one: `=>` is an equal sign followed by a greater-than sign. The third learned one more trick, folding neighbouring symbols into a single stroke only while code is being written.

This is not a picture pasted on top. Maple Mono NF CN stores its ligatures in `calt`: 126 chain-context lookups watch the neighbours, 120 single-substitution lookups swap one character of the sequence for a `.liga` outline and the rest for `SPC`, a hollow glyph that still occupies one cell. The `.liga` strokes reach past their own advance box and join the empty cell after them, so `=>` looks like one arrow while still measuring 2440, exactly the width of two characters.

Moving it over needed three small operations. Input glyphs with Unicode were mapped by codepoint to whichever glyph actually owns that codepoint in the merged font. The 123 unencoded ligature, sequence and hollow glyphs had their outlines copied and scaled by the same `2.03333`, with every advance normalised to 1220. All 246 lookups were deep-copied, had their glyph names and lookup indices rewritten, and were registered under both `calt` and `liga` so browsers, editors and terminals each find a door they know. The original 18 lookups were left alone.

HarfBuzz measured 26 sample strings: 24 ligated, with **zero change to total advance**. Chinese, Hangul, kana and NF icons are entirely unaffected. Ligatures are on by default when no features are passed; to switch them off:

```css
/* turn ligatures off temporarily in the Lig build */
code { font-feature-settings: "calt" 0, "liga" 0; }
/* or turn them on explicitly */
code { font-feature-settings: "calt" 1, "liga" 1; }
```

A few sequences stay honestly plain: `&&`, `::`, `www`, `TODO`, `FIXME`, `<>`, `[]`, `{}`, `+++`. They are not missing by accident; upstream simply wrote no rule for them, and we took the set as given. The two [ligature comparison sheets](./SPECIMENS.md) set off and on side by side, so what changed and what did not can be counted at a glance.

## The Soft branch, two small sandings

A reader wrote in: `1` and `l` are hard to tell apart, and round-ended Chinese sitting beside square-ended Hangul feels split in two. Fair enough. So a fourth build was made, and the first three were left alone.

- `one` and `l` now use the rounded forms from the same Maple source: `1` has a diagonal flag and a foot, `l` ends in a downward hook, and `I` keeps its top and bottom bars. `0` and `O` were not touched.
- 11,507 Hangul glyphs — syllables `U+AC00–D7A3`, jamo `U+1100–11FF` and compatibility jamo `U+3130–318F` — were softened geometrically: flat stroke terminals became outward half-circle caps and near-right corners were rounded with quadratic curves. The cap radius was measured against the Chinese round terminals already in the font.

Only `glyf` coordinates and the `name` table changed. The `cmap` is identical codepoint by codepoint, every advance is unchanged, all 56,081 glyph slots are still there, all 264 GSUB lookups survive, and `=>` still folds into an arrow. Chinese, kana and all 10,379 Nerd Font icons are point-for-point identical. 64,518 caps and 191,277 rounded corners, zero bbox overflow; across 300 random syllables the ink area moves 3.6 percent on average and 16.7 percent at most, with no swelling, self-intersection or broken strokes.

> [!NOTE]
> This is geometric softening, not a whole new rounded Hangul typeface: skeletons, counters and component positions are preserved. Also, "the Latin skeleton is untouched" holds for the other **three** builds only. Soft really does change two of those letters.

Two [Soft specimens](./SPECIMENS.md) set before and after side by side. The full account, measurements and licensing boundary live in [SOFT-BRANCH.md](./SOFT-BRANCH.md).

## How many characters it knows

The table applies to Full, Lig and Soft alike: a codepoint-by-codepoint comparison shows zero difference in `cmap`.

| Range | NF build | Full / Lig / Soft build |
| :--- | ---: | ---: |
| Basic Latin U+0020–007E | 95 / 95 | 95 / 95 |
| CJK punctuation U+3000–303F | 46 / 64 | 64 / 64 |
| Hiragana and Katakana | 189 / 192 | 189 / 192 |
| Bopomofo U+3100–312F | 43 / 48 | 43 / 48 |
| CJK Extension A U+3400–4DBF | 0 | 6,592 / 6,592 |
| CJK Unified Ideographs U+4E00–9FFF | 20,976 | 20,992 / 20,992 |
| Hangul syllables U+AC00–D7A3 | 0 | 11,172 / 11,172 |
| Hangul Jamo U+1100–11FF | 0 | 256 / 256 |
| Compatibility ideographs U+F900–FAFF | 0 | 366 / 512 |
| Halfwidth and Fullwidth U+FF00–FFEF | 18 / 240 | 225 / 240 |
| Halfwidth Katakana U+FF61–FF9F | 0 | 63 / 63 |
| Box Drawing U+2500–257F | 128 / 128 | 128 / 128 |
| CJK Extension B U+20000–2A6DF | 0 | 2,109 / 42,720 |

Four `cmap` subtables sit inside: two format 4 tables for the BMP, two format 12 tables for every codepoint. That is how icons at `U+F0000+` and Extension B ideographs are found at all, with no fork where a browser knows a character but a terminal does not.

The full rows are the Full build's quiet pride: Extension A, Unified Ideographs, Hangul syllables, jamo, halfwidth kana and CJK punctuation, not one seat empty.

## Ten thousand three hundred and seventy-nine little icons

They all live in the Private Use Area. Each takes exactly one cell and lines up in the terminal without pushing a two-cell Chinese character out of step. The 10,379 codepoints point to 10,379 distinct glyph names, but only 10,369 distinct ink outlines: nine pairs share an outline and `U+EC03` is an empty seat with a door number but no ink. That is how upstream made them, and we kept it that way.

- **BMP PUA `U+E000–F8FF`: 3,499** — 38 Powerline triangles, 170 Font Awesome Extension, 228 Weather, 185 Seti-UI, 496 Devicons, 387 Codicons, 737 Font Awesome / Octicons, and a few hundred more.
- **Supplementary PUA-A `U+F0000–F1AF0`: 6,880** — mostly Material Design Icons, welcomed in by the format 12 subtables because a plain format 4 cannot hold door numbers that high.

Count only Nerd Font's standard icon ranges and you get 9,590. The remaining 789 are small icons Maple tucked into the gaps between ranges. This repository follows a simple rule: if upstream has it, it comes along. A codepoint-by-codepoint check found zero missing. Both numbers are right; it only depends on which ruler you pick up.

## A few small things, said plainly first

- **Extension B is not full.** The two upstream sources offer only 2,109 of those characters; the other 40,611 are not in our local sources. A single TrueType file holds at most 65,535 glyphs; Full stands at 55,958 and Lig at 56,081 with 9,454 to spare, so the whole of Extension B would not fit anyway. More would need another very large ideograph font, and the ceiling would still be there.
- **Unicode's own empty seats.** 146 compatibility ideographs, 5 Bopomofo, 3 Hiragana and 15 fullwidth forms are unassigned or reserved codepoints that upstream also lacks. They are not missing because of the merge.
- **The first two builds have no programming ligatures.** NF and Full keep Anthropic Mono's original 18 lookups and carry over none of Maple's `calt` / `cvXX` / `ssXX`, so `=> !== ->` and `ff fi fl` are set glyph by glyph. If you want ligatures, install the third Lig build: it is a separate branch and does not reshape the two you already have.
- **One weight only.** Static Regular 400, neither plump nor thin, standing quite steadily.
- **The Latin skeleton is untouched, for the first three builds.** The original `aalt`, `case`, `liga`, `frac`, `tnum` and friends are all still there. Soft replaces exactly two glyphs, `one` and `l`, so `1lI` reads apart.
- **Soft is geometric softening, not a new rounded Hangul typeface.** Skeletons, counters and component positions stay put; only flat terminals and hard right angles are rounded.
- **The names are new.** All four families carry their own suffix; none touches the reserved names `Noto` or `Source`, nor quarrels with an Anthropic Mono already on your system.

Sources, build method and licensing are set out in [FONT-NOTICES.md](./FONT-NOTICES.md); reproducible scripts live in [`scripts/`](./scripts/).

## What is in the repository

Every link is relative, so a clone stays clickable.

- [`AnthropicMono-Regular-CJK-NF.ttf`](./AnthropicMono-Regular-CJK-NF.ttf) — the light NF build
- [`AnthropicMono-Regular-CJK-NF-Full.ttf`](./AnthropicMono-Regular-CJK-NF-Full.ttf) — the full build
- [`AnthropicMono-Regular-CJK-NF-Full-Lig.ttf`](./AnthropicMono-Regular-CJK-NF-Full-Lig.ttf) — the ligature build
- [`AnthropicMono-Regular-CJK-NF-Full-Lig-Soft.ttf`](./AnthropicMono-Regular-CJK-NF-Full-Lig-Soft.ttf) — the Soft build, rounded Hangul and redrawn `1` / `l`
- [`SOFT-BRANCH.md`](./SOFT-BRANCH.md) — the Soft branch, measurements and licensing boundary
- [`build_soft_report.json`](./build_soft_report.json) — build report for Soft
- [`specimens/`](./specimens/) — nine styled specimens (banner included), two ligature sheets and two Soft sheets
- [`SPECIMENS.md`](./SPECIMENS.md) — how each specimen follows the rules
- [`FONT-NOTICES.md`](./FONT-NOTICES.md) — sources, coverage figures and licensing
- [`OFL-1.1-MAPLE.txt`](./OFL-1.1-MAPLE.txt) / [`OFL-1.1-NOTO.txt`](./OFL-1.1-NOTO.txt) — both license texts
- [`scripts/`](./scripts/) — merge, softening, verification and specimen rendering scripts
- [`CHANGELOG.md`](./CHANGELOG.md) — how the four builds came to be
- [`README.md`](./README.md) — the Chinese version
- [`.gitattributes`](./.gitattributes) — which files Git should not read as text

GitHub builds an outline from level-two headings and above, so there is no hand-copied table of contents here to go stale. Every heading carries its own anchor, which means you can send someone a link such as `#specifications`.

## Where to ask for help

- Missing glyphs, invisible icons, columns that refuse to line up: please open an [Issue](https://github.com/Euphrosina/AnthropicMono-Regular-CJK-NF-Extension/issues). Terminal name, OS version and one line of reproducible text are worth far more than "it does not show".
- To show off a prompt or talk about monospaced typesetting: [Discussions](https://github.com/Euphrosina/AnthropicMono-Regular-CJK-NF-Extension/discussions) keeps its door open.
- Please never paste a credential into a public Issue; a private note to the maintainer is kinder.

## Making it better

Pull requests are welcome, and so is a single typo fix. The most useful directions:

- [ ] Measure 1 cell / 2 cell alignment in more terminals and add the results to the table above
- [ ] Add rarer ideographs beyond Extension B, or find a way to fit them under the glyph ceiling
- [ ] Add static weights other than 400
- [ ] Build a full NF icon index specimen grouped by icon set
- [x] Lay out eleven images: nine specimens in several styles and two ligature comparisons, with light and dark grounds checked for small sizes and reversed type
- [x] Build a separate programming-ligature branch without touching the first two fonts
- [x] Build a separate Soft branch that pulls `1` / `l` apart and rounds Hangul, without touching the first three fonts

Please open an Issue first to say what you plan to do, so two people do not redraw the same stroke at the same time. It would be charming, but wasteful.

## License and attribution

This repository distributes build artefacts and documentation only; **it does not relicense any upstream font**. Three sources, to be read separately:

- **Latin and original symbols** come from Anthropic Mono and belong to their own rights holders. Check its original terms before using, redistributing or shipping commercially.
- **Chinese, kana, box drawing, Nerd Font icons and the Lig build's programming ligature glyphs** come from Maple Mono NF CN v7.9, Copyright 2022 The Maple Mono Project Authors, under the [SIL Open Font License 1.1](./OFL-1.1-MAPLE.txt). The full license and original copyright notice ship with this repository, and all four fonts carry the credit in their `name` tables.
- **Additional Extension A/B, Hangul, jamo, fullwidth forms and symbols** come from Noto Sans Mono CJK SC and Source Han Sans SC, Copyright 2014–2025 Adobe, under the [SIL Open Font License 1.1](./OFL-1.1-NOTO.txt).

Under the OFL, a file containing these glyphs is a derivative font: redistribution must include the license text and copyright notice, the reserved names `Noto` and `Source` may not be used as font names, and the derivative itself must be licensed under OFL 1.1 rather than declared MIT or proprietary. The icon sets themselves (Powerline, Font Awesome, Devicons, Seti-UI, Codicons, Material Design Icons and others) carry their own licenses and arrive here with Maple Mono.

Soft adds no new rights holder: its Hangul is a geometric modification of glyphs already derived from the same Adobe OFL sources, and its `one` / `l` come from the same Maple source that supplied the Chinese and icons. So this build is still "two clearly OFL 1.1 sources, plus one governed by upstream terms". Nobody here nodded on anyone else's behalf. READMEs, specimens, scripts and `.gitattributes` are maintained by this repository and may be cited along with it.

## References

The structure follows GitHub's own README guidance: what the project does and why it is useful first, then copyable steps, a minimal example with expected output, and finally help channels, contribution and licensing. Internal links stay relative, images carry genuinely informative alt text, and long explanations stay in this file instead of drifting into a Wiki.

- [About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)
- [Basic writing and formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
- [About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
- [Adding a workflow status badge](https://docs.github.com/en/actions/monitoring-and-troubleshooting-workflows/adding-a-workflow-status-badge)
- [shields.io](https://shields.io/) — static and dynamic badges at the top
- [SIL Open Font License 1.1](https://openfontlicense.org/) — full text for two of the sources

<details>
<summary>A short note for the maintainer: pushing another round</summary>

Do the following on your own machine, signing in with `gh auth login` or Git Credential Manager. Never write an access token into a command, a remote URL or a config file, and never paste one into a conversation.

```bash
cd AnthropicMono-Regular-CJK-NF-Extension
git add -A
git commit -m "Refresh fonts and specimens"
git push origin main
```

For a new release, gather all four fonts, the thirteen images and the license texts into one archive, recompute `SHA256SUMS.txt`, then create a new tag in Releases and attach the assets. The Source code archives GitHub adds automatically are repository snapshots, not the release bundle.

Once pushed, glance at the front page to see that the banner and the badges are sitting nicely. That is all.

</details>
