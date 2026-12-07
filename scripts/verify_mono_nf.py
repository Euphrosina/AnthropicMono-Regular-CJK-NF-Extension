# -*- coding: utf-8 -*-
"""合并字体终检：完整性、等宽度量、HarfBuzz 实测、墨迹渲染。"""
import os
from collections import Counter
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
import uharfbuzz as hb

NEW = BASE / 'AnthropicMono-Regular-CJK-NF.ttf'
OLD = UPSTREAM / 'AnthropicMono-Regular.txt'
MAPLE = UPSTREAM / 'MapleMono-NF-CN-Regular.txt'

f = TTFont(NEW)
o = TTFont(OLD)
m = TTFont(MAPLE)
cm, co, cmaple = f.getBestCmap(), o.getBestCmap(), m.getBestCmap()
hm = f['hmtx'].metrics
order = f.getGlyphOrder()

print('=== 完整性 ===')
print('  family:', f['name'].getDebugName(1), '| PS:', f['name'].getDebugName(6))
print('  version:', f['name'].getDebugName(5))
print('  glyphs:', f['maxp'].numGlyphs, '| cmap:', len(cm), '| UPM:', f['head'].unitsPerEm)
print('  post fmt', f['post'].formatType, '| isFixedPitch', f['post'].isFixedPitch,
      '| Panose proportion', f['OS/2'].panose.bProportion,
      '| xAvgCharWidth', f['OS/2'].xAvgCharWidth)
print('  tables:', [t for t in f.keys() if t in ('glyf','cmap','GSUB','GPOS','STAT','post','OS/2')])
print('  cmap 子表:', [(t.platformID, t.platEncID, t.format, len(t.cmap)) for t in f['cmap'].tables])
print('  hhea numberOfHMetrics:', f['hhea'].numberOfHMetrics)
print('  GSUB lookups:', len(f['GSUB'].table.LookupList.Lookup))

print('\n=== 覆盖 ===')
blocks = {
 '基本拉丁 20-7E': (0x20,0x7E), 'CJK 标点 3000-303F': (0x3000,0x303F),
 '注音 3100-312F': (0x3100,0x312F), '平假名 3040-309F': (0x3040,0x309F),
 '片假名 30A0-30FF': (0x30A0,0x30FF), 'CJK 统一汉字 4E00-9FFF': (0x4E00,0x9FFF),
 '全角半角 FF00-FFEF': (0xFF00,0xFFEF), '框线 2500-257F': (0x2500,0x257F),
 '几何 25A0-25FF': (0x25A0,0x25FF), '箭头 2190-21FF': (0x2190,0x21FF),
 'PUA E000-F8FF': (0xE000,0xF8FF), 'PUA-A F0000-FFFFD': (0xF0000,0xFFFFD),
}
for lab,(a,b) in blocks.items():
    print(f'  {lab:26s} {sum(1 for c in range(a,b+1) if c in cm):6d}/{b-a+1:6d}')
print('  >FFFF 码位:', sum(1 for c in cm if c > 0xFFFF))
print('  中文覆盖与 Maple 一致:', all(cp in cm for cp in cmaple if 0x4E00 <= cp <= 0x9FFF))
print('  NF 图标覆盖与 Maple 一致:', all(cp in cm for cp in cmaple
      if 0xE000 <= cp <= 0xF8FF or 0xF0000 <= cp <= 0xFFFFD))

print('\n=== 原有 603 码位未被改动 ===')
changed = [cp for cp in co if cm.get(cp) != co[cp]]
print('  cmap 指向变化:', len(changed))
diffadv = [cp for cp in co if hm.get(cm[cp], (0,))[0] != o['hmtx'].metrics.get(co[cp], (0,))[0]]
print('  步进变化:', len(diffadv))

print('\n=== 全字体步进分布 ===')
c = Counter(v[0] for v in hm.values())
print(' ', dict(c.most_common(8)), '| 不同值', len(c))
print('  1 cell 1220 / 2 cell 2440 / 零宽 0 / 原例外 1232')

print('\n=== HarfBuzz 实测 ===')
d = NEW.read_bytes()
face, font = hb.Face(d), None
font = hb.Font(face)
def shape(t, feats=None):
    buf = hb.Buffer(); buf.add_str(t); buf.guess_segment_properties()
    hb.shape(font, buf, feats or {})
    return [(order[x.codepoint], p.x_advance) for x, p in zip(buf.glyph_infos, buf.glyph_positions)]
for t in ['A', 'i', 'W', '0O 1lI', '中文终端', '永', 'あア', 'Ａ１',
          '\ue0a0\ue0b0\uf07c', '\U000f0001', 'Anthropic 中文 ']:
    r = shape(t)
    print(f'  {t!r:22s} -> {[(g,a) for g,a in r[:6]]}')

print('\n=== 墨迹渲染抽查（PIL）===')
bad = []
samples = [('永', 0x6C38), ('文', 0x6587), ('骨', 0x9AA8), ('あ', 0x3042),
           ('Ａ', 0xFF21), ('│', 0x2502), ('┌', 0x250C), ('●', 0x25CF),
           ('\ue0a0', 0xE0A0), ('\ue0b0', 0xE0B0), ('\uf07c', 0xF07C),
           ('\U000f0001', 0xF0001), ('i', 0x69), ('0', 0x30)]
for ch, cp in samples:
    if cp not in cm:
        print(f'  U+{cp:05X} {ch:4s} 缺码位'); bad.append(ch); continue
    im = Image.new('L', (200, 200), 0)
    ImageDraw.Draw(im).text((100, 100), ch, font=ImageFont.truetype(str(NEW), 130), fill=255, anchor='mm')
    n = sum(1 for v in im.getdata() if v > 40)
    flag = 'OK' if n > 60 else 'EMPTY!'
    if n <= 60: bad.append(ch)
    print(f'  U+{cp:05X} {ch:4s} adv={hm[cm[cp]][0]:5d} 墨迹 {n:6d} {flag}')
print('  空字形数:', len(bad))

print('\n=== liga 实测（供样张图注）===')
for t, ft in [('=>', {}), ('=>', {'liga':True}), ('!==', {'liga':True}),
              ('->', {'liga':True}), ('ff fi fl', {'liga':True})]:
    r = shape(t, ft)
    print(f'  {t!r:10s} liga={bool(ft)} -> {len(r)} glyphs')
f.close(); o.close(); m.close()
