# -*- coding: utf-8 -*-
"""Soft 分支样张 · 两张竖版 4:5（2000×2500，逻辑 1000×1250，2 倍图）

A · 改稿前后对照：左 BEFORE（Full Lig）/ 右 AFTER（Soft），
    差异处用短色条加文字标出，不只靠颜色。
B · 代码编辑器风：深底 #1E1F22、语法五色、行号栏三格、真实代码、
    中文与韩文注释、连字开/关各一段，同图挂一块浅底反向块验 10/12。

全图零 emoji、零圆角、零描边、零投影、零渐变；除 BEFORE 栏外
所有文字（含标注）都只用 Soft 那枚字体，BEFORE 栏明确标了名称。
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent.parent
OUT = BASE.parent
SOFT = str(BASE / 'AnthropicMono-Regular-CJK-NF-Full-Lig-Soft.ttf')
BEFORE = str(BASE / 'AnthropicMono-Regular-CJK-NF-Full-Lig.ttf')

W, H = 2000, 5000                 # 成品像素（逻辑 1000×2500，单段不超三屏）
S = 2                              # 2 倍图
MARGIN = 90 * S                    # 逻辑 90，成品 180
CW = W - 2 * MARGIN                # 1640
LX = MARGIN

BG = (30, 31, 34); ACC = (242, 182, 109); INK = (215, 218, 224)
SUB = (139, 147, 167); ALERT = (190, 58, 48); LIGHT = (245, 241, 232)
REV = (30, 31, 34); GRID = (58, 61, 68); PANEL = (36, 38, 42); PANEL2 = (42, 45, 50)
SY = dict(kw=(199, 146, 234), string=(165, 214, 167), number=(242, 182, 109),
          func=(130, 170, 255), comment=(139, 147, 167))

_F = {}
def F(path, sz):
    k = (path, int(sz))
    if k not in _F:
        _F[k] = ImageFont.truetype(path, int(sz * S), layout_engine=ImageFont.Layout.RAQM)
    return _F[k]
def T(d, x, y, s, sz, col, path=SOFT, anchor='la', feat=None):
    kw = {'features': feat} if feat else {}
    d.text((int(x), int(y)), s, font=F(path, sz), fill=col, anchor=anchor, **kw)
def L(s, sz, path=SOFT):
    return F(path, sz).getlength(s)

def head(d, title, subtitle, meta):
    d.rectangle((LX, 70 * S, LX + 6 * S, 190 * S), fill=ACC)
    T(d, LX + 28 * S, 72 * S, title, 40, INK)
    T(d, LX + 28 * S, 126 * S, subtitle, 16, SUB)
    T(d, LX, 216 * S, meta, 12, SUB)
    d.rectangle((LX, 246 * S, W - MARGIN, 247 * S), fill=GRID)

def footer(d, line):
    d.rectangle((LX, 2390 * S, W - MARGIN, 2391 * S), fill=GRID)
    T(d, LX, 2404 * S, line, 10, SUB)


# ---------------------------------------------------------------- A · 改稿前后对照
def spec_a():
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    head(d, '改稿前后 · Soft 分支',
         '有人反馈：1 和 l 不好区分；中文是圆头，韩文却方方正正',
         'BEFORE  Anthropic Mono CJK NF Full Lig    /    AFTER  Anthropic Mono CJK NF Full Lig Soft')
    colw = (CW - 40 * S) // 2
    x0, x1 = LX, LX + colw + 40 * S
    # 栏头（短色条 + 名称，形状与文字双重标记）
    for x, name, col, note in ((x0, 'BEFORE · Full Lig', SUB, '原样'),
                               (x1, 'AFTER  · Soft', ACC, '已改')):
        d.rectangle((x, 280 * S, x + 36 * S, 286 * S), fill=col)
        T(d, x, 296 * S, name, 20, col)
        T(d, x + colw - 4 * S, 296 * S, note, 12, col, anchor='ra')

    # 1 / l / I 大字
    for x, path, col in ((x0, BEFORE, INK), (x1, SOFT, INK)):
        T(d, x, 360 * S, '1 l I', 96, col, path)
    T(d, x0, 480 * S, '三个都是「竖 + 底横」', 12, SUB)
    T(d, x1, 480 * S, '斜旗 / 钩尾 / 上下横', 12, ACC)
    d.rectangle((x1, 508 * S, x1 + colw, 510 * S), fill=GRID)

    # 0 O 与中韩
    for x, path in ((x0, BEFORE), (x1, SOFT)):
        T(d, x, 540 * S, '0 O 0O', 40, INK, path)
        T(d, x, 600 * S, '中文 한글', 64, INK, path)
        T(d, x, 686 * S, '가 나 ㄱ ㄴ ㅁ ㅎ', 34, SUB, path)
    T(d, x0, 752 * S, '韩文平切方头', 12, SUB)
    T(d, x1, 752 * S, '端点半圆帽 · 直角磨圆', 12, ACC)
    d.rectangle((LX, 782 * S, W - MARGIN, 783 * S), fill=GRID)

    # 差异清单：短色条 + 文字，不只靠颜色
    T(d, LX, 806 * S, '改了哪两处', 24, ACC)
    items = [
        ('one / l', '换成 Maple 同源圆头造型，1 有斜旗与底座，l 有下弯钩尾'),
        ('Hangul', '11,507 枚字形：平切端面换半圆帽，近直角磨圆'),
        ('不动', '中文、假名、NF 图标、0 O I、连字、码位、步进、GSUB'),
    ]
    for i, (k, v) in enumerate(items):
        y = (860 + i * 66) * S
        d.rectangle((LX, y, LX + 10 * S, y + 30 * S), fill=ACC if i < 2 else GRID)
        T(d, LX + 26 * S, y, k, 20, INK)
        T(d, LX + 240 * S, y, v, 12, SUB)

    # 歧义字符对照条（大 + 小字重复）
    T(d, LX, 1090 * S, '歧义字符对照条', 24, ACC)
    groups = ['0 O o Q', '1 l I | i !', '5 S s', 'rn m', 'cl d', '. , : ;']
    for i, g in enumerate(groups):
        x = LX + (i % 3) * (CW // 3)
        y = (1140 + (i // 3) * 128) * S
        T(d, x, y, g, 32, INK)
        T(d, x, y + 44 * S, g, 12, SUB)
        T(d, x, y + 66 * S, '按等宽前进宽度排，不微调', 10, SUB)

    # 真实代码（语法五色）+ 连字开/关
    T(d, LX, 1420 * S, '真代码 · 连字开 / 关', 24, ACC)
    code = [('const ', SY['kw']), ('ok', SY['func']), (' = a ', INK),
            ('=> b !== c;', ACC), ('  // 中文 한글 0O 1lI', SY['comment'])]
    for row, (label, feat, col) in enumerate((('calt + liga  ON', ['+calt', '+liga'], INK),
                                             ('calt + liga  OFF', ['-calt', '-liga'], SUB))):
        y = (1470 + row * 92) * S
        T(d, LX, y, label, 12, ACC if row == 0 else SUB)
        xx = LX
        for frag, c in code:
            T(d, xx, y + 26 * S, frag, 16, c, feat=feat)
            xx += L(frag, 16)

    # 浅底反向块（10 / 12 两档）
    by = 1700 * S
    d.rectangle((LX, by, W - MARGIN, by + 220 * S), fill=LIGHT)
    T(d, LX + 24 * S, by + 20 * S, '浅底反向检验 · 10 / 12', 12, REV)
    T(d, LX + 24 * S, by + 62 * S, '中文 한글 0O 1lI  => !==  const ok = a => b;', 10, REV)
    T(d, LX + 24 * S, by + 108 * S, '中文 한글 0O 1lI  => !==  const ok = a => b;', 12, REV)
    T(d, LX + 24 * S, by + 166 * S, '圆帽在浅底下仍是实色，不描边、不投影', 10, REV)

    # 细节特写
    T(d, LX, 1970 * S, '细节特写 · 真实轮廓', 24, ACC)
    T(d, LX, 2020 * S, '한', 200, INK)
    T(d, LX + 460 * S, 2020 * S, 'l', 200, ACC)
    d.rectangle((LX + 300 * S, 2100 * S, LX + 306 * S, 2150 * S), fill=ACC)
    T(d, LX + 320 * S, 2100 * S, '收笔端点：半圆帽', 12, SUB)
    T(d, LX + 320 * S, 2130 * S, '转折：近直角磨圆', 12, SUB)
    d.rectangle((LX + 700 * S, 2100 * S, LX + 706 * S, 2150 * S), fill=ACC)
    T(d, LX + 720 * S, 2100 * S, '下弯钩尾', 12, SUB)
    T(d, LX + 720 * S, 2130 * S, '与 1、I 各走各的路', 12, SUB)

    footer(d, 'Soft v1.3.0  ·  TrueType 静态 Regular 400  ·  UPM 2000  ·  56,081 字形  ·  OFL 1.1（Maple / Noto）+ 上游条款  ·  2026-12-09')
    p = OUT / 'specimen-soft-before-after.png'
    im.save(p, 'PNG', optimize=True)
    return p


# ---------------------------------------------------------------- B · 代码编辑器风
def spec_b():
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    head(d, '终端里的一行',
         '代码编辑器风 · 语法五色 · 行号栏三个等宽格 · 行距 1.5',
         'Anthropic Mono CJK NF Full Lig Soft   /   Regular 400   /   v1.3.0   /   OFL 1.1 + 上游条款')

    # tab 栏（直角）
    d.rectangle((LX, 280 * S, W - MARGIN, 330 * S), fill=PANEL)
    tabs = ['main.js', 'hangul.spec.js', 'ligatures.js']
    xx = LX + 16 * S
    for i, t in enumerate(tabs):
        w = L(t, 14) + 32 * S
        if i == 0:
            d.rectangle((xx, 280 * S, xx + w, 330 * S), fill=PANEL2)
            d.rectangle((xx, 327 * S, xx + w, 330 * S), fill=ACC)
        T(d, xx + 16 * S, 302 * S, t, 14, ACC if i == 0 else SUB)
        xx += w
    d.rectangle((LX, 330 * S, W - MARGIN, 331 * S), fill=GRID)

    # 行号栏
    gx = LX; gw = 3 * 24 * S
    d.rectangle((gx, 350 * S, gx + gw, 1520 * S), fill=PANEL)
    d.rectangle((gx + gw, 350 * S, gx + gw + 1, 1520 * S), fill=GRID)
    cx = gx + gw + 24 * S
    lines = [
        [('// ', SY['comment']), ('圆头韩文与圆头中文，站在同一列', SY['comment'])],
        [('import ', SY['kw']), ('{ shape } ', INK), ('from ', SY['kw']), ("'@font/opentype'", SY['string'])],
        [],
        [('const ', SY['kw']), ('font ', SY['func']), ('= ', INK), ('await ', SY['kw']), ('load(', SY['func'])],
        [("  '...-Full-Lig-Soft.ttf', ", SY['string']), ('{', INK)],
        [('    features', SY['func']), (": ['calt', 'liga'], ", SY['string'])],
        [('    script', SY['func']), (": 'Hang', ", SY['string']), ('lang', SY['func']), (": 'ko'", SY['string'])],
        [('  }', INK), (')', INK)],
        [],
        [('// 0O 1lI  /  => !== ->  /  中文 한글 あア', SY['comment'])],
        [('const ', SY['kw']), ('cols ', SY['func']), ('= ', INK), ('s => [...s].reduce((a, c) =>', INK)],
        [('  a + (c > ', INK), ("'\\uFFFF'", SY['number']), (' ? ', INK), ('2440', SY['number']),
         (' : ', INK), ('1220', SY['number']), ('), 0)', INK)],
        [],
        [('console', SY['func']), ('.assert(', INK), ("cols('한글') === ", SY['string']), ('4880', SY['number']), (')', INK)],
        [('console', SY['func']), ('.assert(', INK), ("cols('=>') === ", SY['string']), ('2440', SY['number']), (')', INK)],
        [],
        [('print', SY['func']), ('(font, ', INK), ("'终端里的列谁也不推谁'", SY['string']), (')', INK)],
    ]
    for i, parts in enumerate(lines):
        y = (370 + i * 68) * S
        T(d, gx + 14 * S, y, f'{i+1:02d}', 14, (134, 142, 160))
        xx = cx
        for frag, c in parts:
            T(d, xx, y, frag, 20, c)
            xx += L(frag, 20)
    # 光标（恒定亮度）
    d.rectangle((cx, (370 + 16 * 68) * S + 4 * S, cx + 2 * S, (370 + 16 * 68) * S + 30 * S), fill=ACC)

    # 等宽格线尺
    T(d, LX, 1570 * S, '等宽实证 · 1 cell 1220 / 2 cell 2440', 20, ACC)
    cell = 1220 / 2000 * 20 * S
    for i in range(41):
        x = LX + int(i * cell)
        d.rectangle((x, 1610 * S, x, 1640 * S), fill=GRID if i % 2 else (70, 74, 82))
    samples = [('A i W', INK), ('中 文', ACC), ('한 글', INK), ('0O 1lI', SUB)]
    xx = LX
    for s, c in samples:
        T(d, xx, 1650 * S, s, 20, c)
        xx += cell * 10
    T(d, LX, 1700 * S, '每个起点都踩在格线上；韩文圆头不影响步进', 12, SUB)

    # 连字开 / 关各一段并标注
    T(d, LX, 1760 * S, '连字开 / 关', 20, ACC)
    for row, (lab, feat, col) in enumerate((('calt + liga  ON ', ['+calt', '+liga'], INK),
                                           ('calt + liga  OFF', ['-calt', '-liga'], SUB))):
        y = (1800 + row * 64) * S
        T(d, LX, y, lab, 12, ACC if row == 0 else SUB)
        s = 'const ok = a => b !== c; // => !== -> <= >='
        T(d, LX + 300 * S, y, s, 18, col, feat=feat)
    T(d, LX, 1940 * S, '&& :: www TODO <> [] {} 上游没有规则，不假装会连', 12, SUB)

    # 浅底反向块（10 / 12）
    by = 2010 * S
    d.rectangle((LX, by, W - MARGIN, by + 200 * S), fill=LIGHT)
    T(d, LX + 24 * S, by + 18 * S, '浅底反向检验 · 10 / 12', 12, REV)
    T(d, LX + 24 * S, by + 56 * S, 'const ok = a => b !== c; // 中文 한글 0O 1lI', 10, REV)
    T(d, LX + 24 * S, by + 100 * S, 'const ok = a => b !== c; // 中文 한글 0O 1lI', 12, REV)
    T(d, LX + 24 * S, by + 150 * S, '无描边、无投影、无渐变，圆帽在浅底下仍是实色', 10, REV)

    footer(d, 'Soft v1.3.0  ·  56,081 字形 / 56,002 码位  ·  264 lookup  ·  10,379 NF 图标  ·  13 张样张在仓库  ·  2026-12-09')
    p = OUT / 'specimen-soft-code-editor.png'
    im.save(p, 'PNG', optimize=True)
    return p


if __name__ == '__main__':
    for fn in (spec_a, spec_b):
        p = fn()
        print(p.name, p.stat().st_size // 1024, 'KiB', Image.open(p).size)
