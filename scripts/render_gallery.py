# -*- coding: utf-8 -*-
"""多风格字体样张渲染器 · Anthropic Mono CJK NF 系列

依据 specimen_new.md：
  - 成品宽 1600~2400，2 倍图；长图逻辑高不超过 3240
  - 四周安全边距 8~10%，样本不贴边
  - 五个必备区块顺序固定，单栏流共用一条左边界
  - 附加条最多三条：歧义对照条、控制字串带、反白块
  - 固定底色风格只出单版，同图含一个反向块；非固定风格出浅深两版
  - 风格：代码编辑器风、深色技术风、瑞士网格、纸样风、极简风
  - 版式：单栏流 + 阶梯递进 + 三条附加条 + 头图横幅 / 方图精简画布
  - 全图只用被展示的字体；不渲染 emoji；缺字跳过并告警
"""
import math, re, time
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
NF = ROOT / 'AnthropicMono-Regular-CJK-NF.ttf'
FULL = ROOT / 'AnthropicMono-Regular-CJK-NF-Full.ttf'
OUT = ROOT / 'specimens'
OUT.mkdir(exist_ok=True)

S = 2
LADDER = [10, 12, 16, 24, 36, 48, 72]
LINE = 1.45
ICON_LINE = '\ue0a0\ue0b0\ue0b2\ue5fa\ue700\uea60\uf013\uf07c\U000f0001\U000f02a0'


def T(bg, ink, sub, accent, rev_bg, rev_ink, **kw):
    d = dict(bg=bg, ink=ink, sub=sub, accent=accent,
             rev_bg=rev_bg, rev_ink=rev_ink, grain=False,
             code_mode=None, five=None, gutter=sub, divider=False,
             gap=20, pad_ratio=0.09)
    d.update(kw)
    return d


CODE = T((30, 31, 34), (215, 218, 224), (139, 147, 167), (242, 182, 109),
         (245, 241, 232), (30, 31, 34),
         code_mode='five', gutter=(134, 142, 160),
         five=dict(kw=(199, 146, 234), string=(165, 214, 167),
                   number=(242, 182, 109), func=(130, 170, 255),
                   comment=(139, 147, 167)))
TECH = T((18, 20, 24), (222, 226, 232), (150, 158, 170), (126, 224, 192),
         (240, 242, 238), (18, 20, 24),
         code_mode='mono', gutter=(120, 130, 142))
SWISS_L = T((250, 250, 248), (28, 30, 34), (92, 96, 104), (190, 58, 48),
            (28, 30, 34), (250, 250, 248), pad_ratio=0.08, gap=26)
SWISS_D = T((28, 30, 34), (245, 246, 242), (178, 184, 192), (232, 124, 104),
            (245, 246, 242), (28, 30, 34), pad_ratio=0.08, gap=26)
PAPER = T((245, 241, 232), (42, 39, 33), (107, 100, 89), (140, 59, 46),
          (42, 39, 33), (245, 241, 232), grain=True)
MIN_L = T((250, 250, 248), (28, 30, 34), (92, 96, 104), (190, 58, 48),
          (28, 30, 34), (250, 250, 248), divider=True, gap=24)
MIN_D = T((28, 30, 34), (245, 246, 242), (178, 184, 192), (232, 124, 104),
          (245, 246, 242), (28, 30, 34), divider=True, gap=24)

NAME = {
    'nf': ('Anthropic Mono CJK NF', 'Regular 400 · 等宽 / 中文 / Nerd Font',
           '33,274 glyphs · 33,198 codepoints', 'v1.0.0'),
    'full': ('Anthropic Mono CJK NF Full', 'Regular 400 · 等宽 / 全 CJK / NF',
             '55,958 glyphs · 56,002 codepoints', 'v1.1.0'),
}

GROUPS_COMMON = [
    ('拉丁大写 / LATIN CAPS', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'),
    ('拉丁小写 / LATIN LOWER', 'abcdefghijklmnopqrstuvwxyz'),
    ('数字与西文标点 / DIGITS & PUNCT', '0123456789 .,:;!?()[]{}<>/\\@#$%&*+-=~'),
    ('中文标点与全角 / CJK PUNCT', '、。！？，．：；（）［］｛｝｜～￥「」『』【】'),
    ('中文常用字 / COMMON HAN', '的一是在不了有人这中大为上个国我以要他时来用们生到作地于出就分对成会可主发年动同工也能'),
    ('注音与假名 / BOPOMOFO & KANA', 'ㄅㄆㄇㄈㄉㄊㄋㄌ あいうえお アイウエオ'),
    ('框线几何箭头 / BOX & ARROW', '─ │ ┌ ┐ └ ┘ ├ ┤ ┬ ┴ ┼  ═ ║ ╔ ╗ ╚ ╝  → ← ↑ ↓  ■ □ ▲ ► ● ◢ ◣'),
]
GROUPS_FULL = [
    ('CJK 扩展 A / EXT A', '㐀㐁㐂㐃㐄㐅㐆㐇㐈㐉㐊㐋㐌㐍㐎㐏'),
    ('CJK 扩展 B / EXT B', '𠀋𠀡𠀤𠀾𠁆𠁎𠁨𠂆𠂇𠂉'),
    ('Hangul 音节 / HANGUL', '가나다라마바사아자차카타파하'),
    ('Hangul 字母 / JAMO', 'ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎ'),
    ('兼容汉字 / COMPAT HAN', '豈更車賈滑串句叫奇金乃'),
    ('半角片假名 / HALFWIDTH KANA', 'ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿ'),
    ('全角拉丁数字 / FULLWIDTH', 'ＡＢＣＤＥＦａｂｃ０１２３'),
]
AMBIG = [
    ('0 O o Q', '点 / 斜线'), ('1 l I | i !', '尾 / 切口'), ('5 S s', '平头'),
    ('2 Z z', '斜线'), ('8 B', '双腔'), ('rn m', '连笔'), ('cl d', '竖'),
    ('. , : ;', '点'), ('\' " ´ `', '引号'),
]
CONTROL = ['HHOHOOHOO', 'nnonoonoo', '日目日目', '口田口田', '永国永国',
           '0000 1111 0123456789', '（永）「国」']
PARA_TEXT = (
    '把一枚只认拉丁字母的等宽字体摊开，让汉字、假名与韩文音节住进同一间两千格的小屋。'
    '中文占两格，图标占一格，笔画站得一样齐，列与列之间才不会互相推搡。'
    '小到十像素仍认得出零与欧、一与艾勒，大到海报尺寸也不空心。'
    '这不是给谁看的说明书，是一张让人不装字体也能下判断的纸：长什么样，小字能不能读，格子里谁站得稳。'
)
CODE_LINES = [
    'import { mono } from "anthropic";',
    'const GLYPHS = 55958, CELL = 1220;',
    '// 中文注释：0O 1lI 不是一回事，=> !== -> 逐字排齐',
    'function render(line) {',
    '  if (line !== "" && COLS >= 0O80) {',
    '    return `${line} -> ${GLYPHS}`;',
    '  }',
    '  return null;',
    '}',
    '// liga ON : => !== -> 0O 1lI',
    '// liga OFF: => !== -> 0O 1lI',
    'const full = "中文 漢字 한글 あア 㐀 ｱ Ａ";',
    'const nerd = ["\ue0a0", "\uf07c", "\U000f0001"];',
    'export default render;',
]
KEYWORDS = {'import', 'from', 'const', 'function', 'if', 'return', 'export', 'default', 'null'}
FUNCS = {'mono', 'render', 'line', 'COLS', 'GLYPHS', 'CELL', 'nerd', 'full'}


def sample_for(kind):
    """NF 版只用它真正覆盖的字符；Full 版再添扩展 A、Hangul、半角片假名与全角。
    阶梯不放 PUA 图标：10 与 12 px 下图标笔画会糊成黑块，图标留给字符集总览。"""
    extra = '한글 㐀 ｱ Ａ ' if kind == 'full' else ''
    return 'Anthropic 中文 ' + extra + '0O 1lI => !== -> '


def label_sz(sz):
    if sz in LADDER:
        i = LADDER.index(sz)
        return LADDER[max(0, i - (2 if sz >= 36 else 1))]
    return max(10, round(sz * 0.7))


class Sheet:
    def __init__(self, font_path, kind, theme, logical_w=900):
        self.path = str(font_path)
        self.kind = kind
        self.T = theme
        self.WL = logical_w
        self.W = int(logical_w * S)
        self.PAD = round(logical_w * theme['pad_ratio'])
        self.CW = self.WL - 2 * self.PAD
        self.GAP = theme['gap']
        self.cmap = set(TTFont(self.path).getBestCmap().keys())
        self._f = {}
        self.warn = []
        self.blocks = []

    def font(self, sz):
        k = max(6, int(round(sz * S)))
        if k not in self._f:
            self._f[k] = ImageFont.truetype(self.path, k)
        return self._f[k]

    def adv(self, c, sz):
        return self.font(sz).getlength(c) / S

    def txt(self, d, x, y, s, sz, fill=None, anchor='ls'):
        if not s:
            return 0
        d.text((round(x * S), round(y * S)), s, font=self.font(sz),
               fill=fill or self.T['ink'], anchor=anchor)
        return self.font(sz).getlength(s) / S

    def covered(self, s):
        out, miss = [], []
        for c in s:
            if ord(c) in self.cmap:
                out.append(c)
            else:
                miss.append(c)
        for c in dict.fromkeys(miss):
            self.warn.append('U+%04X %s' % (ord(c), c))
        return ''.join(out)

    def clip(self, s, sz, max_w):
        out, w = '', 0.0
        for c in s:
            a = self.adv(c, sz)
            if w + a > max_w:
                break
            out += c
            w += a
        return out

    def flow(self, s, sz, max_w):
        lines, cur, w = [], '', 0.0
        for c in s:
            a = self.adv(c, sz)
            if cur and w + a > max_w:
                lines.append(cur)
                cur, w = c, a
            else:
                cur += c
                w += a
        if cur:
            lines.append(cur)
        return lines

    def draw_flow(self, d, x, y, lines, sz, fill=None):
        for ln in lines:
            cx = x
            for c in ln:
                d.text((round(cx * S), round((y + sz * 0.82) * S)), c,
                       font=self.font(sz), fill=fill or self.T['ink'], anchor='ls')
                cx += self.adv(c, sz)
            y += sz * LINE
        return y

    def label(self, d, x, y, s, sz=14, fill=None):
        self.txt(d, x, y + sz, s, sz, fill or self.T['sub'])
        return y + sz * LINE + 6

    # ---------------------------------------------------------------- 五区块
    def b_header(self, compact=False):
        name, sub, count, ver = NAME[self.kind]
        if compact:
            sizes = [32, 24, 17, 12]
        else:
            sizes = [40.5, 30.375, 22.78, 17.09]
        h = (sizes[0] + sizes[1] + sizes[2]) * 1.45 + sizes[3] * 1.45 * 3 + 8

        def fn(d, y):
            self.txt(d, self.PAD, y + sizes[0] * 0.82,
                     self.clip(name, sizes[0], self.CW), sizes[0], self.T['ink'])
            y += sizes[0] * 1.45
            self.txt(d, self.PAD, y + sizes[1] * 0.82,
                     self.clip(sub, sizes[1], self.CW), sizes[1], self.T['accent'])
            y += sizes[1] * 1.45
            self.txt(d, self.PAD, y + sizes[2] * 0.82,
                     self.clip('字体样张 / TYPE SPECIMEN', sizes[2], self.CW),
                     sizes[2], self.T['ink'])
            y += sizes[2] * 1.45
            canvas = ('2000 x 2000 (2x) / logical 1000' if compact
                      else '1800 px (2x) / logical 900')
            meta = [
                ver + '  ·  2026-12-08  ·  ' + canvas,
                'SIL OFL 1.1 (CJK / NF)  ·  Latin: upstream terms',
                count + '  ·  UPM 2000  ·  1220 / 2440',
            ]
            for t in meta:
                self.txt(d, self.PAD, y + sizes[3],
                         self.clip(t, sizes[3], self.CW), sizes[3], self.T['sub'])
                y += sizes[3] * 1.45
        return fn, h

    def b_charset(self):
        groups = list(GROUPS_COMMON)
        if self.kind == 'full':
            groups += GROUPS_FULL
        groups.append(('Nerd Font 图标 / PUA ICONS', ICON_LINE))
        groups = [(t, self.covered(s)) for t, s in groups]
        body, lab = 20, 14
        rows = [(t, self.flow(s, body, self.CW)) for t, s in groups]
        h = sum(len(ls) * body * LINE + lab * 1.45 + 8 for _, ls in rows) + 24

        def fn(d, y):
            for title, ls in rows:
                y = self.label(d, self.PAD, y,
                               title + '   ·   ' + str(sum(len(l) for l in ls)) + ' 字', lab)
                y = self.draw_flow(d, self.PAD, y, ls, body, self.T['ink'])
                y += 8
            y += 24
        return fn, h

    def b_ambiguous(self):
        groups = [(self.covered(t), note) for t, note in AMBIG]
        sz, small, lab = 32, 12, 10
        cellw = self.adv('0', sz)
        lines, cur, w = [], [], 0.0
        for t, note in groups:
            gw = sum(self.adv(c, sz) for c in t) + cellw
            if cur and w + gw > self.CW:
                lines.append(cur)
                cur, w = [], 0.0
            cur.append((t, note, w))
            w += gw
        if cur:
            lines.append(cur)
        h = lab * 1.45 + 8 + len(lines) * (sz * 1.45 + lab * 1.45 + 6) + small * 1.45

        def fn(d, y):
            y = self.label(d, self.PAD, y,
                           '歧义字符对照条 / AMBIGUOUS GLYPHS   ·   32 px + 12 px 小字复验', 14)
            for gl in lines:
                for t, note, off in gl:
                    x = self.PAD + off
                    cx = x
                    for c in t:
                        self.txt(d, cx, y + sz * 0.82, c, sz, self.T['ink'])
                        cx += self.adv(c, sz)
                    self.txt(d, x, y + sz * 1.45 + lab, note, lab, self.T['sub'])
                y += sz * 1.45 + lab * 1.45 + 6
            line12 = ''.join(t + ' ' for t, _ in groups)
            self.txt(d, self.PAD, y + small, self.clip(line12, small, self.CW),
                     small, self.T['sub'])
        return fn, h

    def b_steps(self):
        sample = self.covered(sample_for(self.kind))
        h = sum(sz * LINE for sz in LADDER) + 12

        def fn(d, y):
            for sz in LADDER:
                lab = label_sz(sz)
                reserve = lab * 4.8 + 36
                s, acc = '', 0.0
                for c in sample:
                    a = self.adv(c, sz)
                    if acc + a > self.CW - reserve:
                        break
                    s += c
                    acc += a
                self.txt(d, self.PAD, y + sz * 0.82, s, sz, self.T['ink'])
                self.txt(d, self.PAD + self.CW - 10, y + sz * 0.82,
                         str(sz) + ' px', lab, self.T['sub'], anchor='rs')
                y += sz * LINE
        return fn, h

    def b_reverse(self):
        bh = 3 * (12 * 1.5) + 36
        sample = self.covered('中文 永国永国 0O 1lI ' +
                              ('한글 㐀 ｱＡ ' if self.kind == 'full' else '') + ICON_LINE[:3])

        def fn(d, y):
            d.rectangle((round(self.PAD * S), round(y * S),
                         round((self.PAD + self.CW - 12) * S), round((y + bh) * S)),
                        fill=self.T['rev_bg'])
            yy = y + 18
            for sz in (10, 12):
                s, acc = '', 0.0
                for c in sample:
                    a = self.adv(c, sz)
                    if acc + a > self.CW - 60:
                        break
                    s += c
                    acc += a
                self.txt(d, self.PAD + 24, yy + sz * 0.82, s, sz, self.T['rev_ink'])
                self.txt(d, self.PAD + self.CW - 36, yy + sz * 0.82,
                         str(sz) + ' px', 10, self.T['rev_ink'], anchor='rs')
                yy += 12 * LINE
        return fn, bh

    def b_control(self):
        strings = [self.covered(x) for x in CONTROL]
        h = 14 * 1.45 + 8
        layouts = []
        for sz in (24, 36):
            ls = []
            for st in strings:
                ls += self.flow(st, sz, self.CW - 40) if len(st) > 12 else [st]
            rows, cur, w = [], '', 0.0
            for st in ls:
                a = sum(self.adv(c, sz) for c in st) + self.adv(' ', sz) * 2
                if cur and w + a > self.CW - 40:
                    rows.append(cur)
                    cur, w = st, a
                else:
                    cur = (cur + '  ' + st) if cur else st
                    w += a
            if cur:
                rows.append(cur)
            layouts.append((sz, rows))
            h += len(rows) * sz * LINE + 6

        def fn(d, y):
            y = self.label(d, self.PAD, y,
                           '控制字串带 / CONTROL STRINGS   ·   24 与 36 两档 · 行距 1.45', 14)
            for sz, rows in layouts:
                for r in rows:
                    cx = self.PAD
                    for c in r:
                        self.txt(d, cx, y + sz * 0.82, c, sz, self.T['ink'])
                        cx += self.adv(c, sz)
                    y += sz * LINE
                y += 6
        return fn, h

    def colorize(self, line):
        T = self.T
        if T['code_mode'] == 'mono':
            return [(line, T['sub'] if line.lstrip().startswith('//') else T['ink'])]
        five = T['five']
        if line.lstrip().startswith('//'):
            return [(line, five['comment'])]
        out = []
        tok = re.compile(r'"[^"]*"|`[^`]*`|\b\d+\b|\b[A-Za-z_][A-Za-z_0-9]*\b|\s+|.', re.S)
        for m in tok.finditer(line):
            t = m.group()
            if t.startswith(('"', '`')):
                col = five['string']
            elif t.isdigit():
                col = five['number']
            elif t in KEYWORDS:
                col = five['kw']
            elif t in FUNCS:
                col = five['func']
            else:
                col = T['ink']
            out.append((t, col))
        return out

    def b_paragraph(self):
        lab = 10
        if self.T['code_mode']:
            sz, lead = 16, 1.5
            cellw = self.adv('0', sz)
            gutter = 3 * cellw
            code_x = self.PAD + gutter + 14
            h = 14 * 1.45 + 8 + len(CODE_LINES) * sz * lead + lab * 1.45 * 2 + 16

            def fn(d, y):
                y = self.label(d, self.PAD, y,
                               '段落样本 / REAL CODE   ·   行号栏三个等宽格 · 行距 1.5 · '
                               + ('语法五色' if self.T['code_mode'] == 'five' else '单色强调'), 14)
                for i, line in enumerate(CODE_LINES, 1):
                    self.txt(d, self.PAD + gutter - 6, y + sz * 0.82, str(i), lab,
                             self.T['gutter'], anchor='rs')
                    cx = code_x
                    for seg, col in self.colorize(line):
                        self.txt(d, cx, y + sz * 0.82, seg, sz, col)
                        cx += self.font(sz).getlength(seg) / S
                    y += sz * lead
                y += 8
                self.txt(d, self.PAD, y + lab,
                         '实测：本字体 liga 未含编程连字，=> !== -> 与 ff fi fl 在开 / 关下均逐字渲染；两段相同，用于检验等宽对齐。',
                         lab, self.T['sub'])
                y += lab * 1.45
                self.txt(d, self.PAD, y + lab,
                         '代码含 0O 1lI 歧义字符、=> !== -> 连字候选、一行中文注释与一行多语字符串；未迁移上游 calt。',
                         lab, self.T['sub'])
            return fn, h

        sz = 20
        # 行宽 36 字：按字符数折行，再按真实前进宽度兜底
        txt = self.covered(PARA_TEXT)
        rows, cur = [], ''
        for c in txt:
            if len(cur) >= 36:
                rows.append(cur)
                cur = ''
            cur += c
        if cur:
            rows.append(cur)
        rows = [self.clip(r, sz, self.CW) for r in rows]
        h = 14 * 1.45 + 8 + len(rows) * sz * LINE + 10

        def fn(d, y):
            y = self.label(d, self.PAD, y,
                           '段落样本 / PARAGRAPH   ·   行宽 36 字 / 行距 1.45', 14)
            for r in rows:
                cx = self.PAD
                for c in r:
                    self.txt(d, cx, y + sz * 0.82, c, sz, self.T['ink'])
                    cx += self.adv(c, sz)
                y += sz * LINE
        return fn, h

    # ---------------------------------------------------------------- 细节特写
    def fit(self, ch, target):
        lo, hi = 20.0, 500.0
        for _ in range(22):
            mid = (lo + hi) / 2
            bb = self.font(mid).getbbox(ch)
            if (bb[3] - bb[1]) / S < target:
                lo = mid
            else:
                hi = mid
        return lo

    def mark(self, d, x, base, ch, sz, box_w, target):
        pad = 6
        lw, lh = int((box_w + 2 * pad) * S), int((target + 2 * pad) * S)
        tmp = Image.new('L', (lw, lh), 0)
        ImageDraw.Draw(tmp).text((pad * S, int((target * 0.86 + pad) * S)), ch,
                                 font=self.font(sz), fill=255, anchor='ls')
        a = np.array(tmp)
        ink = a > 110
        ys, xs = np.nonzero(ink)
        if not len(xs):
            return
        x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
        k = np.argmin(xs + ys)
        p_end = (xs[k], ys[k])
        k = np.argmax(xs * 1.0 + ys * 0.6)
        p_term = (xs[k], ys[k])
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        best, bd = None, 1e18
        for yy in range(y0 + 8, y1 - 8, 6):
            for xx in range(x0 + 8, x1 - 8, 6):
                blk = ink[yy - 6:yy + 6, xx - 6:xx + 6]
                if blk.size and blk.mean() > 0.02:
                    continue
                dist = (xx - cx) ** 2 + (yy - cy) ** 2
                if dist < bd:
                    bd, best = dist, (xx, yy)
        p_counter = best or (int(cx), int(cy))
        for p, lab in zip([p_counter, p_term, p_end], '123'):
            lx = x + p[0] / S - pad
            ly = base - target * 0.86 - pad + p[1] / S
            r = 4
            d.rectangle((round((lx - r) * S), round((ly - r) * S),
                         round((lx + r) * S), round((ly + r) * S)),
                        fill=self.T['accent'])
            self.txt(d, lx + 11, ly + 1, lab, 12, self.T['accent'], anchor='ms')

    def b_detail(self, two=False):
        if two:
            chars = [('永', 0x6C38), ('文', 0x6587)]
        elif self.kind == 'full':
            chars = [('永', 0x6C38), ('한', 0xD55C), ('文', 0x6587)]
        else:
            chars = [('永', 0x6C38), ('文', 0x6587), ('骨', 0x9AA8)]
        target = 200
        n = len(chars)
        box_w = 245 if n == 3 else 320
        gap = (self.CW - n * box_w) / max(1, n - 1)
        lab = 10
        h = target + 18 + lab * 1.45 * 2 + 8

        def fn(d, y):
            top = y
            sizes = [self.fit(c, target) for c, _ in chars]
            base = top + target * 0.86
            for i, ((c, _), sz) in enumerate(zip(chars, sizes)):
                x = self.PAD + i * (box_w + gap)
                self.txt(d, x, base, c, sz, self.T['ink'])
            self.mark(d, self.PAD, base, chars[0][0], sizes[0], box_w, target)
            y = top + target + 18
            self.txt(d, self.PAD, y + lab,
                     '1 字腔 / counter   2 收笔角度 / terminal angle   3 笔画端点 / stroke end',
                     lab, self.T['sub'])
            y += lab * 1.45
            tag = '  ·  '.join('%s U+%04X' % (c, cp) for c, cp in chars)
            self.txt(d, self.PAD, y + lab,
                     tag + '   字高 200 逻辑 px / 400 成品 px · 真实轮廓，非替代稿 · 标注亦用本字体',
                     lab, self.T['sub'])
        return fn, h

    # ---------------------------------------------------------------- 组装
    def assemble(self, makers, out_path, logical_h=None):
        total = (self.PAD + sum(h for _, h in makers)
                 + self.GAP * len(makers) + self.PAD)
        H = int(math.ceil(total * S))
        arr = np.empty((H, self.W, 3), np.uint8)
        arr[:] = self.T['bg']
        if self.T['grain']:
            n = np.random.default_rng(20261208).integers(-2, 3, (H, self.W, 1), dtype=np.int16)
            arr = np.clip(arr.astype(np.int16) + n, 0, 255).astype(np.uint8)
        img = Image.fromarray(arr, 'RGB')
        d = ImageDraw.Draw(img)
        y = float(self.PAD)
        for fn, h in makers:
            fn(d, y)
            y += h + self.GAP
        img.save(out_path, 'PNG', optimize=True)
        # 安全边距自检
        a = np.array(img.convert('RGB')).astype(int)
        bg = a[10, 10]
        x = int(self.W * self.T['pad_ratio'])
        regions = [a[:, :x], a[:, -x:], a[:x], a[-x:]]
        vals = [round(float((np.abs(r - bg).sum(2) > 90).mean()), 6) for r in regions]
        print('  %-42s %s  逻辑高 %4d  四边 %s' %
              (out_path.name, img.size, total, vals), flush=True)
        if total > 3240:
            print('    [提醒] 逻辑高超过 3240，需分段', flush=True)
        if any(v > 0.0005 for v in vals):
            print('    [提醒] 安全边距内有墨迹', flush=True)
        return img.size, total


def render_long(kind, theme, out_name):
    font = NF if kind == 'nf' else FULL
    sh = Sheet(font, kind, theme)
    makers = [
        sh.b_header(), sh.b_charset(), sh.b_ambiguous(), sh.b_steps(),
        sh.b_reverse(), sh.b_control(), sh.b_paragraph(), sh.b_detail(),
    ]
    size, total = sh.assemble(makers, OUT / out_name)
    if sh.warn:
        print('    [缺字跳过]', ' '.join(sorted(set(sh.warn))[:20]))
    return size, total


def render_banner(out_name, theme=CODE):
    """版式 16 头图横幅：2:1 精简画布，2000 x 1000（逻辑 1000 x 500）。"""
    WL, HL = 1000, 500
    PAD = 90
    CW = WL - 2 * PAD
    path = str(FULL)
    T = theme
    cmap = set(TTFont(path).getBestCmap().keys())
    fc = {}
    def font(sz):
        k = int(round(sz * S))
        if k not in fc:
            fc[k] = ImageFont.truetype(path, k)
        return fc[k]
    def adv(c, sz):
        return font(sz).getlength(c) / S
    def txt(d, x, y, s, sz, fill, anchor='ls'):
        d.text((round(x * S), round(y * S)), s, font=font(sz), fill=fill, anchor=anchor)
        return font(sz).getlength(s) / S
    def clip(s, sz, w):
        o, a = '', 0.0
        for c in s:
            v = adv(c, sz)
            if a + v > w:
                break
            o += c
            a += v
        return o
    arr = np.empty((HL * S, WL * S, 3), np.uint8)
    arr[:] = T['bg']
    img = Image.fromarray(arr, 'RGB')
    d = ImageDraw.Draw(img)
    left_w = 400
    # 左侧头部：名称分两行（等宽长名放不下），副标、版本、授权、日期齐
    txt(d, PAD, 120, clip('Anthropic Mono', 32, left_w), 32, T['ink'])
    txt(d, PAD, 162, clip('CJK NF Full', 32, left_w), 32, T['ink'])
    txt(d, PAD, 214, clip('Regular 400 · 等宽 / 全 CJK / NF', 20, left_w), 20, T['accent'])
    meta = [
        'v1.1.0  ·  2026-12-08',
        'SIL OFL 1.1 (CJK / NF)',
        '55,958 glyphs · 56,002 cps',
        'UPM 2000 · 1220 / 2440',
    ]
    yy = 258
    for m in meta:
        txt(d, PAD, yy, clip(m, 14, left_w), 14, T['sub'])
        yy += 14 * 1.45
    # 右侧：超大「永」，墨迹高 305 逻辑 px，超过画布高六成（300）
    target = 305
    lo, hi = 20.0, 500.0
    for _ in range(24):
        mid = (lo + hi) / 2
        bb = font(mid).getbbox('永')
        if (bb[3] - bb[1]) / S < target:
            lo = mid
        else:
            hi = mid
    big = lo
    x0 = PAD + left_w + 10
    probe = d.textbbox((0, 0), '永', font=font(big), anchor='ls')
    top, bottom = probe[1] / S, probe[3] / S
    base = PAD + 6 - top                 # 墨迹上沿落在安全边距内侧
    if base + bottom > HL - PAD:
        base = HL - PAD - bottom
    txt(d, x0, base, '永', big, T['ink'])
    # 样本与图注放在左侧下方，不与大字重叠，也不触下边距
    txt(d, PAD, 352, clip('中文 한글 㐀 ｱ Ａ 0O 1lI', 20, left_w), 20, T['sub'])
    txt(d, PAD, 380, clip('U+6C38  ·  真实轮廓 / real outline', 12, left_w), 12, T['sub'])
    img.save(OUT / out_name, 'PNG', optimize=True)
    a = np.array(img.convert('RGB')).astype(int)
    bg = a[10, 10]
    x = int(WL * S * 0.09)
    vals = [round(float((np.abs(r - bg).sum(2) > 90).mean()), 6)
            for r in [a[:, :x], a[:, -x:], a[:x], a[-x:]]]
    print('  %-42s %s  四边 %s' % (out_name, img.size, vals), flush=True)
    return img.size


def render_square(kind, theme, out_name):
    """极简风方图：2000 x 2000（逻辑 1000 x 1000），精简画布，头部 + 阶梯 + 细节。"""
    WL = 1000
    font = NF if kind == 'nf' else FULL
    sh = Sheet(font, kind, theme, logical_w=WL)
    sh.T = dict(sh.T)
    sh.T['pad_ratio'] = 0.09
    sh.PAD = round(WL * 0.09)
    sh.CW = WL - 2 * sh.PAD
    sh.GAP = 18
    makers = [sh.b_header(compact=True), sh.b_steps(), sh.b_detail(two=True)]
    # 极简风专属一条分隔线，插在头部之后
    def divider(d, y):
        d.rectangle((round(sh.PAD * S), round(y * S),
                     round((sh.PAD + sh.CW - 12) * S), round((y + 1) * S)),
                    fill=sh.T['accent'])
    total = sh.PAD + sum(h for _, h in makers) + sh.GAP * len(makers) + sh.PAD
    H = WL * S
    arr = np.empty((H, sh.W, 3), np.uint8)
    arr[:] = sh.T['bg']
    img = Image.fromarray(arr, 'RGB')
    d = ImageDraw.Draw(img)
    y = float(sh.PAD)
    for i, (fn, h) in enumerate(makers):
        if i == 1:
            divider(d, y - sh.GAP / 2)
        fn(d, y)
        y += h + sh.GAP
    img.save(OUT / out_name, 'PNG', optimize=True)
    a = np.array(img.convert('RGB')).astype(int)
    bg = a[10, 10]
    x = int(sh.W * 0.09)
    vals = [round(float((np.abs(r - bg).sum(2) > 90).mean()), 6)
            for r in [a[:, :x], a[:, -x:], a[:x], a[-x:]]]
    print('  %-42s %s  内容逻辑高 %4d  四边 %s' %
          (out_name, img.size, total, vals), flush=True)
    if total > WL:
        print('    [提醒] 内容超过方图高度', flush=True)
    if sh.warn:
        print('    [缺字跳过]', ' '.join(sorted(set(sh.warn))[:20]))
    return img.size


def main():
    t0 = time.time()
    print('=== 长图：固定底色风格（单版含反向块）===')
    render_long('nf', CODE, 'specimen-nf-code-editor.png')
    render_long('full', CODE, 'specimen-full-code-editor.png')
    render_long('full', TECH, 'specimen-full-dark-tech.png')
    render_long('nf', PAPER, 'specimen-nf-paper.png')
    print('=== 长图：瑞士网格浅深两版 ===')
    render_long('nf', SWISS_L, 'specimen-nf-swiss-light.png')
    render_long('nf', SWISS_D, 'specimen-nf-swiss-dark.png')
    print('=== 精简画布：极简方图两版 + 头图横幅 ===')
    render_square('full', MIN_L, 'specimen-full-minimal-light.png')
    render_square('full', MIN_D, 'specimen-full-minimal-dark.png')
    render_banner('banner-full-2x1.png', CODE)
    print('全部完成 %.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
