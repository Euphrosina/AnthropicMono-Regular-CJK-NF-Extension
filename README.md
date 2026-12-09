# AnthropicMono-Regular-CJK-NF-Extension

> 一句话说完：给 Anthropic Mono 那间只认拉丁字母的小屋，添上中文、假名、韩文音节、一万余枚 Nerd Font 图标，还有一页只在写代码时才翻的编程连字。前三枚的西文骨架一根没动，中文占两格，图标占一格，连字悄悄把 `=>` 牵成一支箭，可谁也不多迈半步。第四枚 Soft 轻轻磨了两下：把 `1` 和 `l` 分开，让韩文也学会圆头收笔。

[English version](./README.en.md) · [中文版](./README.md)

[![version 1.3.0](https://img.shields.io/badge/version-1.3.0-2f6f4f?style=flat-square)](./README.md#技术规格) [![56,081 glyphs](https://img.shields.io/badge/glyphs-56%2C081-3b6ea5?style=flat-square)](./README.md#它认识多少字) [![programming ligatures](https://img.shields.io/badge/ligatures-calt%20%2B%20liga-c678dd?style=flat-square)](./README.md#编程连字轻轻翻一页) [![10,379 NF icons](https://img.shields.io/badge/NF%20icons-10%2C379-d98b2b?style=flat-square)](./README.md#一万零三百七十九枚小图标) [![UPM 2000](https://img.shields.io/badge/UPM-2000-6a5acd?style=flat-square)](./README.md#技术规格) [![fixed pitch](https://img.shields.io/badge/pitch-fixed-2f6f4f?style=flat-square)](./README.md#等宽这件小事) [![license OFL 1.1 + upstream](https://img.shields.io/badge/license-OFL%201.1%20%2B%20upstream-orange?style=flat-square)](./FONT-NOTICES.md) [![Soft branch](https://img.shields.io/badge/Soft-rounded%20Hangul-8f7a66?style=flat-square)](./SOFT-BRANCH.md) [![GitHub stars](https://img.shields.io/github/stars/Euphrosina/AnthropicMono-Regular-CJK-NF-Extension?style=flat-square)](https://github.com/Euphrosina/AnthropicMono-Regular-CJK-NF-Extension/stargazers)

![仓库头图：深底上左侧排着字体名、字重、版本与授权，右侧是一枚放大到画布六成高的「永」字，下方一行写有中文、한글、扩展 A 与半角片假名样本](./specimens/banner-full-2x1.png)

## 这里住着谁

按 GitHub 官方文档的说法，一篇 README 该先讲清楚「项目做什么、为什么有用、怎么开始、去哪求助、谁在维护」。那就照着这个顺序，慢慢说。

**它做什么。** 把一枚等宽的西文字体，扩成能在终端里同时写下拉丁字母、中文、日文假名、韩文音节与 Nerd Font 图标的静态字体。Anthropic Mono 原有的 603 个码位一个点都没有重画；新来的客人按格入座，窄的占一格，汉字占两格，谁也不多迈半步。第三枚还把 Maple 的编程连字整套请了进来，`=>`、`!==`、`->` 会自己牵起手，可总宽度一格不肯多占。

**为什么有用。** 终端最怕两件事：一是中文掉进豆腐块，二是一行里中文忽然比字母宽出一截，后面的列齐刷刷歪掉。这份字体把 Latin、CJK、Hangul 与图标统一到同一个 `unitsPerEm` 上，1 cell 是 1220，2 cell 是 2440，`post.isFixedPitch` 与 Panose 都举着牌子写着「我等宽」。于是 `git status` 旁边那句中文注释，和它上面那行英文，能站在同一条看不见的竖线上。

**给谁用。** 写终端主题的人、把 prompt 画得花枝招展的人、在代码里夹一行中文注释的人、想让 `=>` 变成一支小箭的人，或者只是想让 `ls` 输出里的小图标别再变成空心方框的人。它是一份字体文件，不是 npm 包，也不需要构建。

## 先看一眼长相

十三张图，按 [字体预览图规范](./SPECIMENS.md) 一张一张铺开：九张常规样张，五种风格，浅底深字与深底浅字都验过；再加两张连字专项对照图，左栏关、右栏开；最后两张是 Soft 分支的改稿前后对照与代码编辑器风样张。固定底色的那几张同图挂了一块反向检验块。图里的每一个字，连标注与页码，都是用被展示的这枚字体自己排的，没有混进第二副字来撑场面。

![代码编辑器风样张：深底、语法五色、行号栏三个等宽格，含歧义字符对照条、字号阶梯、浅底反向块、真实代码与细节特写](./specimens/specimen-nf-code-editor.png)

![代码编辑器风样张：Full 版，字符集总览多出扩展 A、扩展 B、Hangul 音节与字母、兼容汉字、半角片假名等组](./specimens/specimen-full-code-editor.png)

![深色技术风样张：近黑底、单色青绿强调，反白样本与正文同页，段落样本是一段真实代码](./specimens/specimen-full-dark-tech.png)

![瑞士网格浅底样张：米白底、全部左对齐、朱红单色强调、大量留白，五区块共用一条左边界](./specimens/specimen-nf-swiss-light.png)

![瑞士网格深底样张：与浅底版同一套内容，检验深底浅字下的小字与反白](./specimens/specimen-nf-swiss-dark.png)

![纸样风样张：暖白纸面加极轻颗粒，段落样本是一段 36 字行宽的中文长文，末尾挂深底反白块](./specimens/specimen-nf-paper.png)

![极简风方图浅底版：2000 像素见方，一条细分隔线，只留字号阶梯与「永」「文」两字细节特写](./specimens/specimen-full-minimal-light.png)

![极简风方图深底版：与浅底版同内容，检验深底小字与放大字的表现](./specimens/specimen-full-minimal-dark.png)

![连字对照深底版：代码编辑器风，左栏 calt OFF 逐字、右栏 calt ON 连字，二十四组序列逐行对齐，末尾挂浅底反向块](./specimens/specimen-lig-comparison-dark.png)

![连字对照浅底版：瑞士网格朱红单色强调，同内容检验浅底深字与深底反白](./specimens/specimen-lig-comparison-light.png)

![Soft 改稿前后对照：左栏 Full Lig 的 1 l I 与方头韩文，右栏 Soft 的斜旗、钩尾与圆头韩文，下方挂歧义对照条、真代码与浅底反向块](./specimens/specimen-soft-before-after.png)

![Soft 代码编辑器风样张：深底语法五色、行号栏三个等宽格、中文与韩文注释、连字开关各一段、等宽格线尺与浅底反向块](./specimens/specimen-soft-code-editor.png)

想细看哪一块、哪一条留白、哪一档标注字号，都写在 [SPECIMENS.md](./SPECIMENS.md) 里了。图片一律用相对路径，fork 出去、切到别的分支、或者 `git clone` 到本地，图都还在。

## 把它抱回家

不需要装任何东西，只要把文件拿到手。

```bash
git clone https://github.com/Euphrosina/AnthropicMono-Regular-CJK-NF-Extension.git
cd AnthropicMono-Regular-CJK-NF-Extension
ls -lh *.ttf
```

预期会看到四枚 `.ttf`，加起来约 100 MB：

```text
AnthropicMono-Regular-CJK-NF.ttf                 20M
AnthropicMono-Regular-CJK-NF-Full.ttf            26M
AnthropicMono-Regular-CJK-NF-Full-Lig.ttf        26M
AnthropicMono-Regular-CJK-NF-Full-Lig-Soft.ttf   28M
```

然后按系统安装：

- **macOS**：双击 `.ttf`，在「字体册」里点「安装字体」；或者放进 `~/Library/Fonts/`。
- **Windows**：右键 `.ttf`，选「为所有用户安装」；或者拖进 `C:\Windows\Fonts`。
- **Linux**：放进 `~/.local/share/fonts/`，再跑一次 `fc-cache -fv`。

装完把终端字体设成 `Anthropic Mono CJK NF`、`Anthropic Mono CJK NF Full`，想看连字就选 `Anthropic Mono CJK NF Full Lig`，想让 `1` 与 `l` 分开、韩文也圆头就选 `Anthropic Mono CJK NF Full Lig Soft`。要是软件还显示旧字形，关掉重开一次就好，字体缓存偶尔需要被轻轻拍一下。

> [!NOTE]
> 四枚都是普通 TrueType，单文件最大约 28 MB，远低于 GitHub 单个文件 100 MB 的限制，因此没有用 Git LFS。仓库里的 `.gitattributes` 只是把 `.ttf`、`.png`、`.zip` 标成二进制，免得 Git 好心地把它们当文本去比对。

## 第一次使用

最小的一步，先在终端里试：

```bash
printf '\ue0b0 \uf07c \U000f0001 中文 漢字 한글 あア 㐀 ｱ Ａ 0O 1lI\n'
```

预期结果：`Anthropic` 还是原来那副样子，汉字以整齐的两格宽度跟上，图标占一格，没有豆腐块，也没有哪个字忽然冒出头。老实说，前三枚的 `1` 和 `l` 都只是「一根竖加一条底横」，小字号确实容易认错；第四枚 Soft 才把它们分开，`0` 和 `O` 则四枚都各有各的脾气。

装了连字版的话，再试一句：

```bash
printf 'const ok = a => b !== c;  // => !== -> <= >=\n'
```

`=>` 会牵成一支箭，`!==` 并成三条带斜线的横线，`->` 也收尾成箭头。不想要连字时，在支持字体特性的编辑器里关掉 `calt` 与 `liga`，或者干脆换回不带连字的那两枚。

在网页里正式声明时，四枚可以都写上，让 Full、Lig 与 Soft 各管一段：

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

`font-weight` 只写 400。这份字体是静态单字重，没有 100 到 700 的连续变化，写 `bold` 时浏览器会自己合成粗体，那是浏览器的主意，不是字体里真藏了另一套骨架。

## 四枚字体的分工

| 文件 | 肚子里住着谁 | 适合谁 |
| :--- | :--- | :--- |
| `AnthropicMono-Regular-CJK-NF.ttf` | 拉丁、简体中文、假名、框线与 10,379 枚 NF 图标 | 想要轻一点，日常终端够用 |
| `AnthropicMono-Regular-CJK-NF-Full.ttf` | 上面那些，再把扩展 A、统一汉字、Hangul、Jamo、全角与兼容汉字坐到满格 | 会撞见生僻字、韩文，或者就是想一次要齐 |
| `AnthropicMono-Regular-CJK-NF-Full-Lig.ttf` | Full 版的全部字符，再请进 Maple 的 246 个连字 lookup 与 123 枚连字字形 | 写代码时想看 `=>` 变箭头，又不肯丢掉满格汉字 |
| `AnthropicMono-Regular-CJK-NF-Full-Lig-Soft.ttf` | Lig 版的全部字符，再把 `1` / `l` 分开、11,507 枚韩文字形磨成圆头 | 小字号要认得清 `1lI`，又想让韩文与中文的圆头坐在一起 |

四枚在系统里各叫各的名字，一起装也不打架。原先那枚并没有被改掉，Full、Lig 与 Soft 都是另起一炉的新文件，逐码位比对过：旧版所有码位的 `cmap` 指向与步进变化都是 0。

## 等宽这件小事

1 cell 是 1220，2 cell 是 2440。中文、假名、Hangul、全角字母各占两格，半角片假名与 Nerd Font 图标各占一格。源字体里 advance 不等于整格的，轮廓会在目标格子里水平居中，不拉伸也不压扁。

HarfBuzz 逐条量过：`中文终端` 四字都是 2440，`한글` 二字都是 2440，`ｱ` 是 1220，`Ａ` 是 2440，`` 与 `U+F0001` 这样的图标是 1220。`fc-scan` 也回报 `spacing 90`（等宽）、`weight 80`（Regular）。

全字体的步进只有四个值：1220、2440、0（组合音符）、1232（基底原有的四个小例外，大约是尖角想探出头看看）。

## 技术规格

| 项目 | NF 版 | Full 版 | Lig 版 | Soft 版 |
| :--- | ---: | ---: | ---: | ---: |
| 字体格式 | TrueType 静态单字重 | TrueType 静态单字重 | TrueType 静态单字重 | TrueType 静态单字重 |
| 字重 | Regular 400 | Regular 400 | Regular 400 | Regular 400 |
| `unitsPerEm` | 2000 | 2000 | 2000 | 2000 |
| 字形总数 | 33,274 | 55,958 | 56,081 | 56,081 |
| 字符映射数 | 33,198 | 56,002 | 56,002 | 56,002 |
| 非 BMP 码位 | 6,890 | 9,484 | 9,484 | 9,484 |
| NF 图标 | 10,379 | 10,379 | 10,379 | 10,379 |
| `GSUB` lookup 数 | 18 | 18 | 264 | 264 |
| 连字规则 | 无 | 无 | 246 lookup / 123 字形 | 246 lookup / 123 字形 |
| 1 cell / 2 cell | 1220 / 2440 | 1220 / 2440 | 1220 / 2440 | 1220 / 2440 |
| `hhea` 行高 | 2040 / -600 | 2040 / -600 | 2040 / -600 | 2040 / -600 |
| 文件大小 | 约 20 MB | 约 26 MB | 约 26 MB | 约 27 MB |

Lig 版的 56,081 个字形，正是 Full 版的 55,958 个加上 123 枚连字与序列件字形；字符映射一个码位都没多，连字只活在 `GSUB` 里，不占门牌号。Soft 版以 Lig 版为底，只磨了韩文的端面与转角、换了 `one` 与 `l` 两副轮廓，字形总数、门牌号与 lookup 数三者完全相同。

`unitsPerEm` 可以理解成「一个 em 被切成多少格」。Anthropic Mono 本来就是 2000 格，Maple Mono NF CN 与 Noto Sans CJK 是 1000 格，所以搬来的轮廓整体乘了 `1220 / 600 = 2.03333`，与第一批中文完全同一个倍率，新字和旧字站在一起不会一个胖一个瘦。垂直度量保持基底原值，终端行高不变。

## 编程连字，轻轻翻一页

前两枚字体老老实实逐字站好，`=>` 就是等号加大于号。第三枚多学了一手：写代码时才把相邻的符号牵成一笔。

这件事不是拿一张图片贴上去的。Maple Mono NF CN 把连字写在 `calt` 里：126 个链式上下文 lookup 负责看前后文，120 个单替换 lookup 负责把序列里某个字符换成 `.liga` 连字字形，其余字符换成 `SPC` 这个空轮廓但照样占一格的字形。连字字形的笔画会跨出自己的格子，与后面的空格子拼起来正好是整串宽度，所以 `=>` 看着是一支箭，量起来仍是 2440，跟两个字符一模一样。

搬它过来时做了三件小手术：有 Unicode 的输入字形，按码位映射到合并字体里真正拥有该码位的字形名；123 枚没有 Unicode 的连字、序列件与空字形，复制轮廓后按同一个 `2.03333` 倍率缩放，advance 统一归到 1220；246 个 lookup 深拷贝后逐个重写字形名与引用编号，再挂到 `calt` 与 `liga` 两个特性上，浏览器、编辑器与终端各走各的门，都能认。原来那 18 个 lookup 一根没动。

HarfBuzz 逐条量过 26 组样本，24 组真连上了，**总 advance 变化 0**；中文、Hangul、假名与 NF 图标完全不受影响。默认不传任何特性时连字就是开着的，想关掉：

```css
/* 连字版里临时关掉 */
code { font-feature-settings: "calt" 0, "liga" 0; }
/* 或者只开这一枚 */
code { font-feature-settings: "calt" 1, "liga" 1; }
```

也有几组老老实实不连：`&&`、`::`、`www`、`TODO`、`FIXME`、`<>`、`[]`、`{}`、`+++`。不是漏做，是上游本来就没给它们写规则，照单全收而已。两张 [连字对照样张](./SPECIMENS.md) 把开与关并排摆着，谁变谁没变一眼能数清。

## Soft 分支，轻轻磨两下

有人留言说：`1` 和 `l` 有点不好区分，圆头的字体配方头的韩文有点割裂感。说得对，于是另起一炉做了第四枚，前三枚一个点没动。

- `1` 与 `l` 换成同源 Maple 的圆头造型：`1` 有斜旗与底座，`l` 有下弯钩尾，`I` 仍是带上下横的那一个。`0` 与 `O` 没动。
- 韩文 `U+AC00–D7A3` 音节、`U+1100–11FF` Jamo、`U+3130–318F` 兼容 Jamo 共 11,507 枚字形做了几何圆化：平切的笔画端面换成向外凸的半圆帽，近直角磨圆。中文的圆头收笔是什么量级，韩文就照着来，不再是一支毛笔忽然换了把美工刀。

只改了 `glyf` 坐标与 `name` 表：`cmap` 逐码位一致、全部步进零变化、56,081 个字形一个不多不少、264 个 GSUB lookup 全在，`=>` 照样牵成箭；中文、假名、10,379 枚 NF 图标轮廓逐点一致。64,518 处圆帽、191,277 处圆角、bbox 越界 0；抽 300 个随机音节量墨迹面积，平均变化 3.6%，最大 16.7%，没有膨胀、自交或断笔。

> [!NOTE]
> 这是几何圆化，不是换了一整套圆体韩文字库；笔画骨架、字腔比例、部件位置全部保留。另外「西文骨架一根没动」这句只在另外三枚上成立，Soft 版确实动了 `1` 和 `l` 两个字，说清楚比藏着好。

两张 [Soft 样张](./SPECIMENS.md) 把改稿前后并排摆着；来龙去脉、实测台账与授权边界写在 [SOFT-BRANCH.md](./SOFT-BRANCH.md)。

## 它认识多少字

下表对 Full、Lig 与 Soft 三版同样适用：逐码位比对过，三版的 `cmap` 零差异。

| 范围 | NF 版 | Full / Lig / Soft 版 |
| :--- | ---: | ---: |
| 基本拉丁 U+0020–007E | 95 / 95 | 95 / 95 |
| CJK 标点 U+3000–303F | 46 / 64 | 64 / 64 |
| 平假名与片假名 | 189 / 192 | 189 / 192 |
| 注音 U+3100–312F | 43 / 48 | 43 / 48 |
| CJK 扩展 A U+3400–4DBF | 0 | 6,592 / 6,592 |
| CJK 统一汉字 U+4E00–9FFF | 20,976 | 20,992 / 20,992 |
| Hangul 音节 U+AC00–D7A3 | 0 | 11,172 / 11,172 |
| Hangul Jamo U+1100–11FF | 0 | 256 / 256 |
| 兼容汉字 U+F900–FAFF | 0 | 366 / 512 |
| 全角半角 U+FF00–FFEF | 18 / 240 | 225 / 240 |
| 半角片假名 U+FF61–FF9F | 0 | 63 / 63 |
| 框线 U+2500–257F | 128 / 128 | 128 / 128 |
| CJK 扩展 B U+20000–2A6DF | 0 | 2,109 / 42,720 |

`cmap` 一共四张子表：两张 format 4 管基本平面，两张 format 12 管全部码位，因此 `U+F0000+` 的图标与扩展 B 的汉字都能被找出来，不存在「浏览器认得、终端不认得」的分叉。

满格的那几行是 Full 版最得意的地方：扩展 A、统一汉字、Hangul 音节、Jamo、半角片假名、CJK 标点，一格不空。

## 一万零三百七十九枚小图标

它们全挤在私用区里，每枚只占一格，在终端里乖乖排成一列，不会把中文的两格挤歪。10,379 个码位各指向不同的字形名，其中 10,369 副是有墨迹的轮廓、9 对共用同一副轮廓，`U+EC03` 是一枚有座位没墨迹的空占位；上游本来如此，照单全收。

- **BMP 私用区 `U+E000–F8FF`：3,499 枚** —— Powerline 小三角 38、Font Awesome 扩展 170、天气 228、Seti-UI 185、Devicons 496、Codicons 387、Font Awesome / Octicons 737，还有零零碎碎几百枚。
- **补充 PUA-A `U+F0000–F1AF0`：6,880 枚** —— 主要是 Material Design Icons，得靠 format 12 子表才请得进来，普通 format 4 装不下这么高的门牌号。

要是只按 Nerd Font 官方那几段标准图标集去数，是 9,590 枚；多出来的 789 枚是 Maple 自己塞在区段缝隙里的小图标。本仓库按「上游有啥就搬啥」的规矩全收了，逐码位比对零缺失。两个数字都对，只看你拿哪把尺子。

## 有几件小事想先说清楚

- **扩展 B 没坐满。** 上游两路字体合计只给了 2,109 个，其余 40,611 个非 BMP 汉字不在本地源里。TrueType 单文件最多 65,535 个字形，Full 版落在 55,958、Lig 版落在 56,081，余量 9,454，也装不下全部扩展 B。想要更多得另找超大汉字字体，且仍受上限约束。
- **Unicode 自己的空位。** 兼容汉字 146 个、注音 5 个、平假名 3 个、全角形式 15 个，是未分配或保留码位，上游也没有字形，不是合并漏了。
- **前两枚没有编程连字。** NF 与 Full 两版保留 Anthropic Mono 原本的 18 个 lookup，Maple 的 `calt` / `cvXX` / `ssXX` 一概不迁，所以 `=> !== ->` 与 `ff fi fl` 都是逐字排开。想要连字请装第三枚 Lig 版，它是单独一份分支，没有把前两枚改成你不认识的样子。
- **只有一档字重。** 静态 Regular 400，不胖不瘦，站得挺稳。
- **西文一个点没动，只对前三枚成立。** 原有的 `aalt`、`case`、`liga`、`frac`、`tnum` 等特性都保留着；第四枚 Soft 换了 `one` 与 `l` 两副轮廓，为的是把 `1lI` 分开。
- **Soft 是几何圆化，不是换了圆体韩文字库。** 笔画骨架、字腔比例与部件位置全部保留，只把平切端面和硬直角磨圆。
- **名字是新的。** 四枚家族名各带各的后缀，没有碰 `Noto` 与 `Source` 这两个保留名，也不会和系统里已有的 Anthropic Mono 抢名字。

字形来源、构建方法与授权逐项写在 [FONT-NOTICES.md](./FONT-NOTICES.md)，可复现的脚本在 [`scripts/`](./scripts/)。

## 仓库里都有什么

全部用相对链接写成，clone 下来也能点得动。

- [`AnthropicMono-Regular-CJK-NF.ttf`](./AnthropicMono-Regular-CJK-NF.ttf) —— NF 版，轻装
- [`AnthropicMono-Regular-CJK-NF-Full.ttf`](./AnthropicMono-Regular-CJK-NF-Full.ttf) —— Full 版，满格
- [`AnthropicMono-Regular-CJK-NF-Full-Lig.ttf`](./AnthropicMono-Regular-CJK-NF-Full-Lig.ttf) —— Lig 版，会写连字
- [`AnthropicMono-Regular-CJK-NF-Full-Lig-Soft.ttf`](./AnthropicMono-Regular-CJK-NF-Full-Lig-Soft.ttf) —— Soft 版，圆头韩文与重做的 `1` / `l`
- [`SOFT-BRANCH.md`](./SOFT-BRANCH.md) —— Soft 分支的来路、实测台账与授权边界
- [`build_soft_report.json`](./build_soft_report.json) —— Soft 分支构建报告
- [`specimens/`](./specimens/) —— 九张不同风格的样张（含一张仓库头图）、两张连字对照图与两张 Soft 对照图，共十三张
- [`SPECIMENS.md`](./SPECIMENS.md) —— 样张按规范逐条落地的记录
- [`FONT-NOTICES.md`](./FONT-NOTICES.md) —— 字形来源、覆盖数字与授权
- [`OFL-1.1-MAPLE.txt`](./OFL-1.1-MAPLE.txt) / [`OFL-1.1-NOTO.txt`](./OFL-1.1-NOTO.txt) —— 两份许可全文
- [`scripts/`](./scripts/) —— 合并、圆化、终检与样张渲染脚本
- [`CHANGELOG.md`](./CHANGELOG.md) —— 四枚字体的来路
- [`scripts/build_mono_soft.py`](./scripts/build_mono_soft.py) —— Soft 分支构建脚本
- [`scripts/round_hangul.py`](./scripts/round_hangul.py) —— 端面半圆帽与直角磨圆的算法本体
- [`scripts/render_soft_specimen.py`](./scripts/render_soft_specimen.py) —— 两张 Soft 样张渲染器
- [`README.en.md`](./README.en.md) —— English version
- [`.gitattributes`](./.gitattributes) —— 告诉 Git 哪些文件别当文本看

GitHub 会从二级以上标题自动生成大纲，点开文件右上角的 Outline 就能跳章节，所以这里没有再手抄一份容易过期的目录。每个标题都自带锚点，可以直接把 `#技术规格` 这样的链接发给别人。

## 遇到问题去哪找人

- 缺字、图标不显示、某款终端里列对不齐：请到 [Issues](https://github.com/Euphrosina/AnthropicMono-Regular-CJK-NF-Extension/issues) 说一声。附上终端名、系统版本和一句能复现的文字，会比一句「不显示」好用得多。
- 想晒晒自己画的 prompt、想聊聊等宽排版：[Discussions](https://github.com/Euphrosina/AnthropicMono-Regular-CJK-NF-Extension/discussions) 常开门。
- 关于凭证的安全问题请不要在公开 Issue 里贴任何密钥，私信维护者更合适。

## 想帮它变得更好

欢迎 PR，也欢迎只提一个错别字。几个最用得上的方向：

- [ ] 在更多终端里实测 1 cell / 2 cell 的对齐，把结论补进上表
- [ ] 补齐扩展 B 以后的生僻字，或者找出能装进字形上限的办法
- [ ] 增加 400 以外的静态字重
- [ ] 给 NF 图标做一张按图标集分组的完整索引样张
- [x] 按规范铺十一张图：九张不同风格的样张与两张连字对照，浅底深底都验过小字与反白
- [x] 单独做一份编程连字分支，不动原先两枚
- [x] 单独做一份 Soft 分支，把 `1` 与 `l` 分开、韩文磨成圆头，不动原先三枚

改动前请先开个 Issue 说一句打算做什么，免得两个人同时给同一个字补笔画，那场面会有点可爱但很浪费。

## 许可与授权

本仓库只分发字体构建产物与说明文档，**不重新授权上游字体**。这一版一共三路来源，请分开看：

- **拉丁与原有符号**来自 Anthropic Mono，权利归原权利人；能否使用、再分发、商用请核对它的原始条款。
- **中文、假名、框线、Nerd Font 图标、第三枚的编程连字字形，以及第四枚的 `one` / `l` 两副轮廓**来自 Maple Mono NF CN v7.9，Copyright 2022 The Maple Mono Project Authors，采用 [SIL Open Font License 1.1](./OFL-1.1-MAPLE.txt)。许可全文与原始版权声明已随仓库附带，四枚字体的 `name` 表都写入了署名。
- **补充的扩展 A/B、Hangul、Jamo、全角与符号**来自 Noto Sans Mono CJK SC 与 Source Han Sans SC，Copyright 2014–2025 Adobe，采用 [SIL Open Font License 1.1](./OFL-1.1-NOTO.txt)。

按 OFL 的要求，含这些字形的文件属于衍生字体：分发时须附上许可文本与版权声明，不得使用 `Noto` 或 `Source` 作为字体名，且衍生字体本身须以 OFL 1.1 授权，不能单独声明成 MIT 或闭源。图标集自身（Powerline、Font Awesome、Devicons、Seti-UI、Codicons、Material Design Icons 等）各有自己的许可，随 Maple Mono 一并分发。

第四枚没有新增授权方：韩文是对现有 Noto / Source Han 派生字形做几何修改，仍属同一路 OFL 1.1 衍生；`1` / `l` 则来自原本就搬过中文与图标的那一路 Maple。因此这一版的授权仍是「两路明确的 OFL 1.1，加一路以上游条款为准」，没有替任何一路擅自点头。README、样张、脚本与 `.gitattributes` 由本仓库维护，可随仓库一起引用。

## 参考

写这一篇时，结构按 GitHub 官方文档对 README 的建议来安排：先讲项目做什么与为什么有用，再给可复制的上手步骤、最小示例与预期结果，最后交代求助渠道、贡献方式与授权；仓库内文件一律用相对链接，图片写有实际信息量的替代文本，长说明留在本文而不塞进 Wiki。

- [About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)
- [Basic writing and formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
- [About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
- [Adding a workflow status badge](https://docs.github.com/en/actions/monitoring-and-troubleshooting-workflows/adding-a-workflow-status-badge)
- [shields.io](https://shields.io/) —— 顶部徽章的静态与动态写法
- [SIL Open Font License 1.1](https://openfontlicense.org/) —— 两路字形的授权全文

<details>
<summary>给维护者的一小段：想再推一份时</summary>

以下操作在你自己的电脑上做，用 `gh auth login` 或 Git Credential Manager 完成登录。不要把任何访问令牌写进命令、远程地址或配置文件，也不要把它贴进对话里。

```bash
cd AnthropicMono-Regular-CJK-NF-Extension
git add -A
git commit -m "Refresh fonts and specimens"
git push origin main
```

发新的发布包时，把四枚字体、十三张图与许可文本收进整包，重算 `SHA256SUMS.txt`，再到 Releases 里建一个新 tag、挂上资产。GitHub 自动附带的 Source code 压缩包是仓库快照，别和整包拿混。

推完回到仓库首页，看一眼头图与徽章有没有好好待着，顺手就好。

</details>
