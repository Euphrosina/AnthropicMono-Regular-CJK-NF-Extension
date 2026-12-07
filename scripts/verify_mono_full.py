# -*- coding: utf-8 -*-
"""完整版终检：覆盖、等宽、原有码位、HarfBuzz、墨迹渲染、上游逐码位比对。"""
import os
from collections import Counter
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont, TTCollection
import uharfbuzz as hb

FULL = BASE / 'AnthropicMono-Regular-CJK-NF-Full.ttf'
PREV = BASE / 'AnthropicMono-Regular-CJK-NF.ttf'

f = TTFont(FULL); prev = TTFont(PREV)
cm, cp = f.getBestCmap(), prev.getBestCmap()
hm, hp = f['hmtx'].metrics, prev['hmtx'].metrics
order = f.getGlyphOrder()
col = TTCollection('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', lazy=False)
nc = col.fonts[7].getBestCmap()
maple = TTFont('/data/inputs/MapleMono-NF-CN-Regular.txt').getBestCmap()

def is_pua(c):
    return (0xE000 <= c <= 0xF8FF or 0xF0000 <= c <= 0xFFFFD
            or 0x100000 <= c <= 0x10FFFD)

print('=== 基本 ===')
print('  family:', f['name'].getDebugName(1), '| PS:', f['name'].getDebugName(6))
print('  version:', f['name'].getDebugName(5))
print('  copyright:', (f['name'].getDebugName(0) or '')[:180])
print('  glyphs:', f['maxp'].numGlyphs, '| cmap:', len(cm), '| UPM:', f['head'].unitsPerEm)
print('  post fmt', f['post'].formatType, '| isFixedPitch', f['post'].isFixedPitch,
      '| Panose proportion', f['OS/2'].panose.bProportion,
      '| xAvgCharWidth', f['OS/2'].xAvgCharWidth)
print('  hhea', f['hhea'].ascent, f['hhea'].descent, '| GSUB lookups',
      len(f['GSUB'].table.LookupList.Lookup))
print('  cmap 子表:', [(t.platformID, t.platEncID, t.format, len(t.cmap)) for t in f['cmap'].tables])

print('\n=== 覆盖（关键区段）===')
segs = [
 ('基本拉丁 20–7E',0x20,0x7E), ('希腊 0370–03FF',0x370,0x3FF),
 ('西里尔 0400–04FF',0x400,0x4FF), ('Hangul Jamo 1100–11FF',0x1100,0x11FF),
 ('箭头 2190–21FF',0x2190,0x21FF), ('框线 2500–257F',0x2500,0x257F),
 ('几何 25A0–25FF',0x25A0,0x25FF), ('CJK 标点 3000–303F',0x3000,0x303F),
 ('注音 3100–312F',0x3100,0x312F), ('平假名 3040–309F',0x3040,0x309F),
 ('片假名 30A0–30FF',0x30A0,0x30FF), ('CJK 扩展 A 3400–4DBF',0x3400,0x4DBF),
 ('CJK 统一汉字 4E00–9FFF',0x4E00,0x9FFF), ('Hangul 音节 AC00–D7A3',0xAC00,0xD7A3),
 ('兼容汉字 F900–FAFF',0xF900,0xFAFF), ('全角半角 FF00–FFEF',0xFF00,0xFFEF),
 ('半角片假名 FF61–FF9F',0xFF61,0xFF9F), ('PUA 图标 E000–F8FF',0xE000,0xF8FF),
 ('补充 PUA-A F0000–FFFFD',0xF0000,0xFFFFD),
 ('CJK 扩展 B 20000–2A6DF',0x20000,0x2A6DF),
]
for lab,a,b in segs:
    print(f'  {lab:28s} {sum(1 for c in range(a,b+1) if c in cm):6d}/{b-a+1:6d}')
print('  >FFFF 码位:', sum(1 for c in cm if c > 0xFFFF))

print('\n=== 与上游逐码位比对 ===')
noto_chars = [c for c in nc if c >= 0x20 and not is_pua(c)]
print('  Noto 字符码位全在:', sum(1 for c in noto_chars if c in cm), '/', len(noto_chars),
      '| 缺:', [hex(c) for c in noto_chars if c not in cm][:5])
maple_pua = [c for c in maple if is_pua(c)]
print('  Maple 图标码位全在:', sum(1 for c in maple_pua if c in cm), '/', len(maple_pua),
      '| 缺:', [hex(c) for c in maple_pua if c not in cm][:5])

print('\n=== 原有码位未被改动 ===')
changed = [c for c in cp if cm.get(c) != cp[c]]
diffadv = [c for c in cp if hm.get(cm[c], (0,))[0] != hp.get(cp[c], (0,))[0]]
print('  上一版 cmap 指向变化:', len(changed), '| 步进变化:', len(diffadv))
print('  全字体步进分布:', dict(Counter(v[0] for v in hm.values()).most_common(8)))

print('\n=== HarfBuzz 实测 ===')
font = hb.Font(hb.Face(FULL.read_bytes()))
def shape(t):
    buf = hb.Buffer(); buf.add_str(t); buf.guess_segment_properties(); hb.shape(font, buf, {})
    return [(order[x.codepoint], p.x_advance) for x, p in zip(buf.glyph_infos, buf.glyph_positions)]
for t in ['A', 'i', 'W', '0O 1lI', '中文终端', '한글', '㐀㐁', '\U00020000',
          'ｱｲｳｴｵ', 'ＡＢＣ０１２', 'АБВ αβγ', '\ue0b0\uf07c\U000f0001',
          'Anthropic 中文 한글 ']:
    print(f'  {t!r:24s} -> {[(g,a) for g,a in shape(t)[:6]]}')

print('\n=== 墨迹渲染抽查 ===')
samples = [('永',0x6587), ('㐀',0x3400), ('\U0002000B',0x2000B), ('한',0xD55C),
           ('ㄱ',0x3131), ('ｱ',0xFF71), ('Ａ',0xFF21), ('豈',0xF900),
           ('│',0x2502), ('●',0x25CF), ('А',0x410), ('α',0x3B1),
           ('\ue0a0',0xE0A0), ('\ue0b0',0xE0B0), ('\U000f0001',0xF0001),
           ('i',0x69), ('0',0x30)]
empty = []
for ch, c in samples:
    if c not in cm:
        print(f'  U+{c:05X} {ch:4s} 缺码位'); empty.append(ch); continue
    im = Image.new('L', (220, 220), 0)
    ImageDraw.Draw(im).text((110,110), ch, font=ImageFont.truetype(str(FULL), 130),
                            fill=255, anchor='mm')
    n = sum(1 for v in im.getdata() if v > 40)
    if n <= 60: empty.append(ch)
    print(f'  U+{c:05X} {ch:4s} adv={hm[cm[c]][0]:5d} 墨迹 {n:6d} {"OK" if n>60 else "EMPTY!"}')
print('  空字形:', empty or '无')

print('\n=== liga（图注用）===')
for t in ['=>', '!==', '->', 'ff fi fl']:
    print(f'  {t!r:10s} -> {len(shape(t))} glyphs')
f.close(); prev.close(); col.close()
