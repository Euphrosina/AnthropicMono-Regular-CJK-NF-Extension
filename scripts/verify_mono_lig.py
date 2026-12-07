# -*- coding: utf-8 -*-
"""编程连字分支终检：等宽、连字开/关、默认行为、覆盖与授权署名。"""
from collections import Counter
from pathlib import Path
from fontTools.ttLib import TTFont
import uharfbuzz as hb

BASE = Path(__file__).resolve().parent.parent
LIG = BASE / 'AnthropicMono-Regular-CJK-NF-Full-Lig.ttf'
FULL = BASE / 'AnthropicMono-Regular-CJK-NF-Full.ttf'

f = TTFont(LIG); full = TTFont(FULL)
order, cm, hm = f.getGlyphOrder(), f.getBestCmap(), f['hmtx'].metrics
fcm, fhm = full.getBestCmap(), full['hmtx'].metrics
print('=== 基本 ===')
print('  family:', f['name'].getDebugName(1), '| PS:', f['name'].getDebugName(6))
print('  version:', f['name'].getDebugName(5))
print('  copyright:', (f['name'].getDebugName(0) or '')[:200])
print('  glyphs:', f['maxp'].numGlyphs, '| cmap:', len(cm), '| UPM:', f['head'].unitsPerEm)
print('  isFixedPitch', f['post'].isFixedPitch, '| Panose', f['OS/2'].panose.bProportion,
      '| xAvgCharWidth', f['OS/2'].xAvgCharWidth)
print('  GSUB lookups', len(f['GSUB'].table.LookupList.Lookup),
      '| features', sorted({r.FeatureTag for r in f['GSUB'].table.FeatureList.FeatureRecord}))
print('  cmap 子表', [(t.platformID, t.platEncID, t.format, len(t.cmap)) for t in f['cmap'].tables])

print('\n=== 与 Full 版逐码位比对（应一字不差）===')
diff = [c for c in fcm if cm.get(c) != fcm[c]]
dadv = [c for c in fcm if hm.get(cm[c], (0,))[0] != fhm.get(fcm[c], (0,))[0]]
print('  cmap 指向变化', len(diff), '| 步进变化', len(dadv))
print('  新增字形', f['maxp'].numGlyphs - full['maxp'].numGlyphs)
print('  步进分布', dict(Counter(v[0] for v in hm.values()).most_common(6)))

face = hb.Face(LIG.read_bytes()); font = hb.Font(face)
def shape(t, feats=None):
    b = hb.Buffer(); b.add_str(t); b.guess_segment_properties()
    hb.shape(font, b, feats or {})
    return [(order[i.codepoint], p.x_advance) for i, p in zip(b.glyph_infos, b.glyph_positions)]
OFF = {'calt': False, 'liga': False}
samples = ['=>', '!==', '->', '>=', '<=', '===', '!=', '||', '/*', '*/',
           '...', '<-', '->>', '<!--', '-->', '__', '##', '??', '?:', '!!',
           '</', '/>', '==', '中文 终端', '0O 1lI', 'const x = a => b !== c;']
print('\n=== 连字开 / 关 ===')
changed = 0; broken = []
for t in samples:
    on, off = shape(t), shape(t, OFF)
    a, b = sum(x[1] for x in on), sum(x[1] for x in off)
    if on != off: changed += 1
    if a != b: broken.append((t, a, b))
print('  触发连字', changed, '/', len(samples), '| 总 advance 不一致', len(broken), broken[:5])
print('  默认（不传 features）=>', [g for g, a in shape('=>')])
print('  默认 !==', [g for g, a in shape('!==')])
print('  中文不受影响:', shape('中文 终端') == shape('中文 终端', OFF))

print('\n=== 等宽抽查 ===')
for t in ['A', 'i', 'W', '中文终端', '한글', 'ｱ', 'Ａ', '\ue0b0']:
    print(f'  {t!r:12s} -> {[(g, a) for g, a in shape(t)][:4]}')

print('\n=== 满格区段 ===')
print('  扩展 A', all(c in cm for c in range(0x3400, 0x4DC0)),
      '| 统一汉字', all(c in cm for c in range(0x4E00, 0xA000)),
      '| Hangul', all(c in cm for c in range(0xAC00, 0xD7A4)),
      '| 半角片假名', all(c in cm for c in range(0xFF61, 0xFFA0)),
      '| NF 图标', all(c in cm for c in [0xE0A0, 0xE0B0, 0xF07C, 0xF0001]))
f.close(); full.close()
