# -*- coding: utf-8 -*-
"""编程连字专项对照样张 · Anthropic Mono CJK NF Full Lig

按 specimen_new.md 出两张同内容的专项检验图：
  - 深底：代码编辑器风（固定底色，单版 + 同图浅底反向块）
  - 浅底：瑞士网格（浅底深字，单版 + 同图深底反向块）

版式：双栏对称（左 calt OFF 逐字 / 右 calt ON 连字），逐行对齐；
附加条：反向块（10、12 两档）、页脚台账。
全图只用被展示的这一枚字体；零 emoji；四周 9% 安全边距逐像素复检。
"""
import math, time
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / 'AnthropicMono-Regular-CJK-NF-Full-Lig.ttf'
OUT = ROOT / 'specimens'
OUT.mkdir(exist_ok=True)
S = 2
WL = 900
PAD = round(WL * 0.09)
CW = WL - 2 * PAD
CELL_GAP = 30
COL = (CW - CELL_GAP) / 2
BODY = 40
LEAD = 1.45

GROUPS = [
    ('=>', 'arrow'), ('!==', 'not identical'), ('->', 'arrow'), ('>=', 'greater equal'),
    ('<=', 'less equal'), ('===', 'strict equal'), ('!=', 'not equal'), ('||', 'or'),
    ('/*', 'comment open'), ('*/', 'comment close'), ('...', 'ellipsis'), ('<-', 'left arrow'),
    ('->>', 'pipe arrow'), ('<!--', 'html comment'), ('-->', 'html close'), ('__', 'underscore'),
    ('##', 'hash pair'), ('??', 'nullish'), ('?:', 'ternary'), ('!!', 'double bang'),
    ('</', 'tag close'), ('/>', 'self close'), ('==', 'equal'), ('中文 终端', 'CJK unchanged'),
]

THEMES = {
    'dark': dict(bg=(30, 31, 34), ink=(215, 218, 224), sub=(139, 147, 167),
                 accent=(242, 182, 109), label=(134, 142, 160),
                 rev_bg=(245, 241, 232), rev_ink=(30, 31, 34), grain=False,
                 style='代码编辑器风 / CODE EDITOR'),
    'light': dict(bg=(250, 250, 248), ink=(28, 30, 34), sub=(92, 96, 104),
                  accent=(190, 58, 48), label=(92, 96, 104),
                  rev_bg=(28, 30, 34), rev_ink=(245, 246, 242), grain=False,
                  style='瑞士网格 / SWISS GRID'),
}

NAME = 'Anthropic Mono CJK NF Full Lig'
META = [
    'v1.2.0  ·  2026-12-08  ·  1800 px (2x) / logical 900',
    'SIL OFL 1.1 (CJK / NF / ligatures)  ·  Latin: upstream terms',
    '56,081 glyphs · 56,002 cps · UPM 2000 · 1220 / 2440',
]


class Canvas:
    def __init__(self, theme):
        self.T = THEMES[theme]
        self.W = WL * S
        self._f = {}
        self.warn = []

    def font(self, sz, raqm=True):
        k = (max(6, int(round(sz * S))), raqm)
        if k not in self._f:
            self._f[k] = ImageFont.truetype(
                str(FONT), k[0],
                layout_engine=ImageFont.Layout.RAQM if raqm else ImageFont.Layout.BASIC)
        return self._f[k]

    def adv(self, c, sz):
        return self.font(sz).getlength(c) / S

    def txt(self, d, x, y, s, sz, fill, feat=None, anchor='ls'):
        if not s:
            return 0
        kw = {'features': feat} if feat else {}
        d.text((round(x * S), round(y * S)), s, font=self.font(sz),
               fill=fill, anchor=anchor, **kw)
        return self.font(sz).getlength(s) / S

    def clip(self, s, sz, w, feat=None):
        out, acc = '', 0.0
        for c in s:
            a = self.adv(c, sz)
            if acc + a > w:
                break
            out += c
            acc += a
        return out


def render(theme, filename):
    t0 = time.time()
    c = Canvas(theme)
    T = c.T
    ON = ['+calt', '+liga']
    OFF = ['-calt', '-liga']

    # 先量高度
    h_head = (36 + 27 + 20.25) * 1.45 + 15.19 * 1.45 * 3 + 8
    h_bar = 14 * 1.45 + 10
    h_rows = len(GROUPS) * BODY * LEAD
    h_rev = 3 * (12 * 1.5) + 36
    h_foot = 10 * 1.45 + 6
    gaps = 26 * 4
    total = PAD + h_head + h_bar + h_rows + h_rev + h_foot + gaps + PAD
    H = int(math.ceil(total * S))

    arr = np.empty((H, c.W, 3), np.uint8)
    arr[:] = T['bg']
    if T['grain']:
        n = np.random.default_rng(20261208).integers(-2, 3, (H, c.W, 1), dtype=np.int16)
        arr = np.clip(arr.astype(np.int16) + n, 0, 255).astype(np.uint8)
    img = Image.fromarray(arr, 'RGB')
    d = ImageDraw.Draw(img)
    y = float(PAD)

    # ---- 1. 头部
    sizes = [36, 27, 20.25, 15.19]   # 1.333 等比；等宽长名须整体降一级
    c.txt(d, PAD, y + sizes[0] * 0.82, c.clip(NAME, sizes[0], CW), sizes[0], T['ink'])
    y += sizes[0] * 1.45
    c.txt(d, PAD, y + sizes[1] * 0.82,
          c.clip('Regular 400 · 等宽 / 全 CJK / NF / 编程连字', sizes[1], CW),
          sizes[1], T['accent'])
    y += sizes[1] * 1.45
    c.txt(d, PAD, y + sizes[2] * 0.82,
          c.clip('连字对照 / LIGATURE COMPARISON · ' + T['style'], sizes[2], CW),
          sizes[2], T['ink'])
    y += sizes[2] * 1.45
    for t in META:
        c.txt(d, PAD, y + sizes[3], c.clip(t, sizes[3], CW), sizes[3], T['sub'])
        y += sizes[3] * 1.45
    y += 26

    # ---- 2. 双栏栏顶
    c.txt(d, PAD, y + 14, 'calt OFF  ·  逐字 / GLYPH BY GLYPH', 14, T['label'])
    c.txt(d, PAD + COL + CELL_GAP, y + 14,
          'calt ON  ·  连字 / LIGATURE', 14, T['accent'])
    y += h_bar

    # ---- 3. 逐行对照（整串交给 RAQM，features 决定开或关）
    for seq, note in GROUPS:
        c.txt(d, PAD, y + BODY * 0.82, seq, BODY, T['ink'], feat=OFF)
        c.txt(d, PAD + COL + CELL_GAP, y + BODY * 0.82, seq, BODY, T['ink'], feat=ON)
        c.txt(d, PAD + COL - 6, y + BODY * 0.82, note, 10, T['label'], anchor='rs')
        y += BODY * LEAD
    y += 26

    # ---- 4. 反向块：10 与 12 两档，ON / OFF 各一行
    bh = 3 * (12 * 1.5) + 36
    d.rectangle((round(PAD * S), round(y * S),
                 round((PAD + CW - 12) * S), round((y + bh) * S)), fill=T['rev_bg'])
    yy = y + 18
    sample = '=> !== -> <= >= /* */ 中文 0O 1lI'
    for sz in (10, 12):
        c.txt(d, PAD + 24, yy + sz * 0.82, c.clip(sample, sz, CW - 80), sz,
              T['rev_ink'], feat=OFF)
        c.txt(d, PAD + 24, yy + 12 * 1.5 + sz * 0.82,
              c.clip(sample, sz, CW - 80), sz, T['rev_ink'], feat=ON)
        c.txt(d, PAD + CW - 36, yy + sz * 0.82, str(sz) + ' px', 10,
              T['rev_ink'], anchor='rs')
        yy += 12 * 1.5 * 2
    y += bh + 26

    # ---- 5. 页脚台账（10 px 单行）
    c.txt(d, PAD, y + 10,
          c.clip('v1.2.0 · 56,081 glyphs · 56,002 cps · SIL OFL 1.1 · '
                 'build 20261208-mono-lig   |   连字不改总宽，等宽仍成立',
                 10, CW), 10, T['sub'])
    y += h_foot

    img.save(OUT / filename, 'PNG', optimize=True)

    a = np.array(img.convert('RGB')).astype(int)
    bg = a[10, 10]
    x = int(c.W * 0.09)
    vals = [round(float((np.abs(r - bg).sum(2) > 90).mean()), 6)
            for r in [a[:, :x], a[:, -x:], a[:x], a[-x:]]]
    print('  %-46s %s  逻辑高 %4d  四边 %s  %.1fs' %
          (filename, img.size, total, vals, time.time() - t0), flush=True)
    return img.size, total


def main():
    print('=== 编程连字专项对照样张 ===')
    render('dark', 'specimen-lig-comparison-dark.png')
    render('light', 'specimen-lig-comparison-light.png')
    print('完成')


if __name__ == '__main__':
    main()
