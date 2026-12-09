# Soft 分支 · 把别扭的两处悄悄抹平

> 一句话：另起一炉做了第四枚字体 `AnthropicMono-Regular-CJK-NF-Full-Lig-Soft.ttf`。
> 原先三枚一个点都没动，这一版只管两件小事——`1` 和 `l` 别再长得像双胞胎，
> 韩文别再用方头去配中文的圆头。

English summary at the bottom.

---

## 有人这么反馈

> `1` 和 `l` 有点不好区分，圆头的字体配方头的韩文有点割裂感。

说得对，而且两根刺扎在同一处：**这枚字体的中文来自 Maple 的圆头体系，
韩文却来自 Noto / Source Han 那路方头黑体**。放在一行里，中文的横画收笔是
半圆，韩文的横画收笔是平切，像一支毛笔忽然换了把美工刀。至于 `1` 和 `l`，
基底 Anthropic Mono 里它俩都是「一根竖加一条底横」，只靠顶部一点斜旗区分，
小字号一缩就成了同一张脸。

所以这一版不重写整套字，只做两处小手术。

## 改了哪两处

### 一 · `1` 与 `l` 各走各的路

换成同源 Maple Mono v7.9 的圆头造型，倍率仍是 `1220 / 600 = 2.03333`，
基线 `y = 0` 对齐，字形名 `one` / `l` 保持不动，GSUB 里所有引用照旧认得。

- `1`：左上斜旗、底部横座，一眼是「一」。
- `l`：右下弯钩尾，一眼是「勒」。
- `I`：仍是原本带上下横的衬线 I，没动。
- `0` / `O` 与其余西文：一个点没动。

三个站在一起，`1lI`、`Il1`、`1Il` 再也不会糊成一排竖线。

### 二 · 韩文也学会圆头收笔

覆盖 U+AC00–D7A3 音节、U+1100–11FF Jamo、U+3130–318F 兼容 Jamo。
没有引入新字体源，也不联网搬别人的字，而是在现有 `glyf` 二次轮廓上做
几何手术：

1. **平切端面换半圆帽**。找出笔画末端那条平切短边（长约笔画宽，
   两侧各接一条反平行的长边），把它换成向外凸的两段二次贝塞尔。
   圆帽半径就是那条短边的一半，和中文圆头同一个量级。
2. **近直角磨圆**。剩下的 on-curve 直角沿两边回退，拿原角点当控制点
   拉一段二次曲线；凸角被切圆、凹角被填圆，与中文「口」的四角同款。
   角度窗口收在 65° 到 115°，避开 `ㅅ` 之类的斜笔交叉。

中文、假名、NF 图标一律不碰。圆帽的胖度、切线的接续都按中文圆头的
实际几何反推，不是拿滤镜糊一层柔边。

## 没动什么

这一句比「改了什么」更要紧：

| 项目 | 状态 |
| :--- | :--- |
| cmap 字符映射 | 逐码位一致 |
| 全部 advance 步进 | 零变化，`1 cell 1220 / 2 cell 2440` 照旧 |
| 字形总数 | 56,081，一个不多一个不少 |
| GSUB / GPOS | 特性与 264 个 lookup 全在，`=>` 仍牵成箭 |
| 中文 / 假名 / 10,379 枚 NF 图标 | 轮廓逐点一致 |
| `0` `O` `I` 与其余西文 | 轮廓逐点一致 |
| `post.isFixedPitch` / Panose / UPM / 行高 | 原样 |

只改了 `glyf` 坐标与 `name` 表。装了这一枚，终端里的列还是谁也不推谁。

## 实测数字

- 韩文相关码位 **11,522**，去重字形 **11,521**，实际改动 **11,507**。
- 换上半圆帽 **64,518** 处，磨圆直角 **191,277** 处。
- 2 个字形跳过（U+115F、U+1160 是空的 Jamo 填充位，本来就没笔画）。
- bbox 越界 **0**，全部落在 2 cell 宽与行高之内。
- 抽 300 个随机音节量墨迹面积：平均变化 **3.6%**，中位 **3.1%**，
  最大 **16.7%**，无一字超过 20%。没有膨胀、没有自交、没有断笔。
- 复杂字放大目检过：`뜪` `돆` `뜍` `킦` `놤` `깈` 的转角与端点都还认得出。

> [!NOTE]
> 这是几何圆化，不是换了一套圆体韩文字库。笔画骨架、字腔比例、
> 部件位置全部保留，只是把平切端面和硬直角磨圆。想要「天生圆体」的
> 韩文，得另找一整套圆体 Hangul 字源重做，那会是另一枚字体了。

## 把它抱回家

文件就一枚，约 27 MB：

```text
AnthropicMono-Regular-CJK-NF-Full-Lig-Soft.ttf
```

三枚原版照旧装着，互不打架，系统里各叫各的名字：

```text
Anthropic Mono CJK NF
Anthropic Mono CJK NF Full
Anthropic Mono CJK NF Full Lig
Anthropic Mono CJK NF Full Lig Soft
```

Linux 放进 `~/.local/share/fonts/`，跑一次 `fc-cache -fv`；
macOS 双击装进字体册；Windows 右键为所有用户安装。
终端字体设成最后一个，想看连字就还是 `calt` / `liga` 默认开着。

```css
code { font-family: "Anthropic Mono CJK NF Full Lig Soft", monospace; }
/* 不想要连字 */
code.off { font-feature-settings: "calt" 0, "liga" 0; }
```

仍是静态单字重 Regular 400，`font-weight` 只写 400。
写 `bold` 变粗是浏览器自己合成的，不是字体里藏了另一副骨架。

## 两句实话

- 一开始想直接搬 Maple Mono v8 的 KR 圆体构建，发布页也确实有
  `MapleMono-NF-KR.zip`。但沙盒取不到 release 资产，代理也全被挡回。
  于是改成不依赖外网的轮廓手术，反而更可控：圆帽参数直接由中文
  圆头反推，风格贴得更紧。
- `1` / `l` 换造型之后，原先「西文骨架一根没动」这句在这一版**不成立**。
  它只在另外三枚上成立。这一版是「可读性微调分支」，说清楚比藏着好。

## 授权

**没有新增授权方**。`1` / `l` 来自 Maple Mono v7.9，也就是原本搬中文、
假名与 NF 图标的同一路源；韩文是对现有 Noto / Source Han 派生字形做
几何修改，仍属同一路 OFL 1.1 衍生。

沿用仓库里那句话：两路明确的 OFL 1.1，加一路以上游条款为准。
`OFL-1.1-MAPLE.txt` 与 `OFL-1.1-NOTO.txt` 一并附上，字体 `name` 表里的
署名没动。详细来源请看仓库的 `FONT-NOTICES.md`。

## 复现

```bash
python3 scripts/build_mono_soft.py        # 从 Full Lig 生成 Soft
python3 scripts/render_soft_specimen.py   # 重出两张样张
```

`scripts/round_hangul.py` 是圆化算法本体，`build_soft_report.json` 是
这一次的实测台账，`SHA256SUMS.txt` 是整包校验。

---

## English summary

A fourth build, **Soft**, leaves the existing three fonts untouched.
It fixes two reader-reported issues: `1` and `l` were nearly identical,
and the square-ended Hangul clashed with the round-ended Chinese.

`one` and `l` now use the rounded forms from the same Maple Mono v7.9
source, scaled by `1220 / 600`. All 11,507 Hangul glyphs were softened
geometrically: flat stroke terminals became half-circle caps and near-right
corners were rounded with quadratic curves. No new font source, no new
license holder.

The cmap, every advance width, all 56,081 glyph slots, all 264 GSUB
lookups, the Chinese, kana and 10,379 Nerd Font icons are byte-for-byte
unchanged. Only `glyf` coordinates and the `name` table differ. Static
Regular 400, `isFixedPitch = 1`, `1 cell 1220 / 2 cell 2440`.

Specimens: `specimen-soft-before-after.png` and
`specimen-soft-code-editor.png`.
