# -*- coding: utf-8 -*-
"""Anthropic Mono CJK NF · 完整版补全（多源）

在 AnthropicMono-Regular-CJK-NF.ttf（Anthropic Mono 拉丁 + Maple 中文/NF 图标）基础上，
把两路本地 OFL 字体所覆盖、而当前仍缺的字符码位全部补入：

  1. Noto Sans Mono CJK SC（TTC 子字体 7，UPM 1000，CFF，SIL OFL 1.1）— 主补
  2. Source Han Sans SC Regular（OTF，UPM 1000，CFF，SIL OFL 1.1）— 补 Noto 漏掉的
     42 个尾巴码位：扩展 A 末端 4DB6–4DBF、统一汉字末端 9FF0–9FFF、
     表意文字描述符、注音扩展、扩展 B 零星几字。补完扩展 A 与统一汉字两个区段皆满。

缩放口径：与 Maple 合并时同倍率 SCALE = 1220/600 = 2.03333（等比，不拉伸不压扁）
步进口径：adv 0 → 0；adv <= 600 → 1 cell 1220；adv > 600 → 2 cell 2440；
          源 adv 不等于整格时把轮廓在目标格子里水平居中（Hangul/Jamo 归入 2 cell）
度量口径：垂直度量保持基底原值，终端行高不变
保留：基底全部码位与字形不动；PUA 图标区（10,379）不让 CJK 源覆盖；GSUB 原样
"""
import os, time
from collections import Counter, OrderedDict
from pathlib import Path

from fontTools.ttLib import TTFont, TTCollection
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen

# 上游 CJK 源文件需自备，可用环境变量覆盖；两枚 Maple/Anthropic 产物见 build_mono_nf.py。
UPSTREAM = Path(os.environ.get('UPSTREAM_DIR', '/data/inputs'))
BASE = Path(__file__).resolve().parent.parent
SRC = BASE / 'AnthropicMono-Regular-CJK-NF.ttf'
OUT = BASE / 'AnthropicMono-Regular-CJK-NF-Full.ttf'
NOTO_TTC = os.environ.get('NOTO_TTC', '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
SHS_OTF = os.environ.get('SHS_OTF', '/usr/share/fonts/opentype/source-han-sans/SourceHanSansSC-Regular.otf')

CELL = 1220
SCALE = CELL / 600.0          # 2.03333


def log(*a):
    print(*a, flush=True)


def is_pua(c):
    return (0xE000 <= c <= 0xF8FF or 0xF0000 <= c <= 0xFFFFD
            or 0x100000 <= c <= 0x10FFFD)


def main():
    t0 = time.time()
    base = TTFont(SRC)
    cb = dict(base.getBestCmap())
    glyf, hmtx = base['glyf'], base['hmtx']
    order = base.getGlyphOrder()
    cmap_tables = base['cmap'].tables

    noto_col = TTCollection(NOTO_TTC, lazy=False)
    sources = [
        ('Noto Sans Mono CJK SC', 'n_', noto_col.fonts[7]),
        ('Source Han Sans SC', 'h_', TTFont(SHS_OTF, lazy=False)),
    ]

    all_cp = dict(cb)
    adv_all = {}
    for title, prefix, src in sources:
        cs = src.getBestCmap()
        hs = src['hmtx'].metrics
        gs = src.getGlyphSet()
        missing = [c for c in sorted(cs)
                   if c >= 0x20 and not is_pua(c) and c not in all_cp]
        log(f'\n[{title}] 待补码位 {len(missing)} | BMP '
            f'{sum(1 for c in missing if c<=0xFFFF)} | 非 BMP '
            f'{sum(1 for c in missing if c>0xFFFF)}')
        new_of_src = OrderedDict()
        for cp in missing:
            sg = cs[cp]
            if sg not in new_of_src:
                new_of_src[sg] = prefix + sg
        log(f'  去重新增字形 {len(new_of_src)}')

        done = 0
        for sg, nm in new_of_src.items():
            adv_src = hs.get(sg, (1000, 0))[0]
            if adv_src == 0:
                new_adv = 0
            else:
                new_adv = CELL * (1 if adv_src <= 600 else 2)
            pen = TTGlyphPen(None)
            try:
                gs[sg].draw(Cu2QuPen(pen, max_err=1.0, reverse_direction=True))
            except Exception as e:
                log('  skip', sg, type(e).__name__)
                continue
            g = pen.glyph()
            coords = getattr(g, 'coordinates', None)
            if coords is not None and len(coords):
                coords.scale((SCALE, SCALE))
                dx = (new_adv - adv_src * SCALE) / 2.0 if new_adv else 0.0
                if abs(dx) > 0.5:
                    g.coordinates = GlyphCoordinates([(x + dx, y) for x, y in coords])
                    coords = g.coordinates
                lsb = int(round(min(p[0] for p in coords)))
            else:
                lsb = 0
            try:
                g.recalcBounds(glyf)
            except Exception:
                pass
            glyf.glyphs[nm] = g
            order.append(nm)
            hmtx.metrics[nm] = (new_adv, lsb)
            adv_all[nm] = new_adv
            done += 1
        log(f'  重绘完成 {done}  {time.time()-t0:.0f}s')

        for cp in missing:
            nm = new_of_src[cs[cp]]
            all_cp[cp] = nm
            if cp <= 0xFFFF:
                for t in cmap_tables:
                    if t.format == 4:
                        t.cmap[cp] = nm

        # OS/2 Unicode Range 位按源补齐
        sos = src['OS/2']
        os2 = base['OS/2']
        for i in (1, 2, 3, 4):
            k = 'ulUnicodeRange%d' % i
            if hasattr(os2, k) and hasattr(sos, k):
                setattr(os2, k, getattr(os2, k) | getattr(sos, k))

    for t in cmap_tables:
        if t.format == 12:
            t.cmap = dict(all_cp)
    log('\ncmap 子表:', [(t.platformID, t.platEncID, t.format, len(t.cmap)) for t in cmap_tables])
    log('总码位', len(all_cp), '| 总字形', len(order))

    base['maxp'].numGlyphs = len(order)
    try:
        base['maxp'].recalc(base)
    except Exception as e:
        log('  maxp.recalc warn', e)
    base['hhea'].numberOfHMetrics = len(order)

    os2 = base['OS/2']
    os2.usWeightClass = 400
    os2.xAvgCharWidth = CELL
    try:
        bmp = [c for c in all_cp if c <= 0xFFFF]
        os2.usFirstCharIndex = min(bmp)
        os2.usLastCharIndex = max(bmp)
    except Exception:
        pass

    FAM, PS = 'Anthropic Mono CJK NF Full', 'AnthropicMono-CJK-NF-Full-Regular'
    for r in base['name'].names:
        i = r.nameID
        def enc(s):
            return (s.encode('mac_roman', 'replace') if r.platformID == 1
                    else s.encode('utf-16-be', 'replace'))
        if i == 1: r.string = enc(FAM)
        elif i == 2: r.string = enc('Regular')
        elif i == 3: r.string = enc(FAM + ' Regular; Latin: Anthropic Mono; '
                                    'CJK/NF: Maple Mono NF CN; full coverage: '
                                    'Noto Sans Mono CJK SC + Source Han Sans SC')
        elif i == 4: r.string = enc(FAM + ' Regular')
        elif i == 5: r.string = enc('Version 1.1.0')
        elif i == 6: r.string = enc(PS)
        elif i == 16: r.string = enc(FAM)
        elif i == 17: r.string = enc('Regular')
        elif i == 0:
            r.string = enc('Latin glyphs: Anthropic Mono. CJK and Nerd Font glyphs '
                           '(c) 2022 The Maple Mono Project Authors, SIL OFL 1.1. '
                           'Additional CJK, Hangul and symbol glyphs: Noto Sans CJK / '
                           'Source Han Sans (c) 2014-2022 Adobe, SIL OFL 1.1.')

    # 原字体没有 name ID 0，须新增一条，把三路上游署名写进字体本身（OFL 要求）
    COPY = ('Latin glyphs: Anthropic Mono. CJK and Nerd Font glyphs '
            '(c) 2022 The Maple Mono Project Authors, SIL OFL 1.1. '
            'Additional CJK, Hangul and symbol glyphs: Noto Sans CJK / '
            'Source Han Sans (c) 2014-2022 Adobe, SIL OFL 1.1.')
    base['name'].setName(COPY, 0, 3, 1, 0x409)
    base['name'].setName(COPY, 0, 1, 0, 0)

    base.save(OUT)
    log('saved', OUT.name, OUT.stat().st_size // 1024, 'KB', f'{time.time()-t0:.1f}s')
    log('新字形步进分布', dict(Counter(adv_all.values())))
    base.close()
    for _, _, s in sources:
        s.close()
    noto_col.close()


if __name__ == '__main__':
    main()
