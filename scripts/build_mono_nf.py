# -*- coding: utf-8 -*-
"""把 Maple Mono NF CN 的中文与 Nerd Font 图标补进 Anthropic Mono，做成终端可用的等宽字体。

基底：AnthropicMono-Regular (UPM 2000, 1 cell = 1220, post.isFixedPitch=1)
来源：Maple Mono NF CN (UPM 1000, 1 cell = 600 / 2 cell = 1200, SIL OFL 1.1)

规则：
  * Anthropic Mono 已有的 603 个码位一个都不动，西文骨架原样。
  * Maple 里所有缺失码位全补：中文/CJK 21,083、NF 图标 PUA 10,379、其余符号 1,133。
  * 轮廓按 1220/600 = 2.03333 等比缩放（不拉伸、不压扁），
    步进按 cell 归类：1 cell -> 1220，2 cell -> 2440，组合音符 -> 0。
  * 新增一张 format 12 子表 (0,4) 与 (3,10)，承载 6,890 个非 BMP 图标码位。
  * 不迁移 Maple 的 calt/cvXX/ssXX（470 个 lookup）：拉丁字形名对不上，
    硬迁会破坏 Anthropic Mono 自己的 GSUB。图注会如实写明。
"""
import os, time
from collections import Counter, OrderedDict
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import DecomposingRecordingPen

# 上游源文件（Anthropic Mono、Maple Mono NF CN）需自备，可用 UPSTREAM_DIR 指过去。
# 它们不在本仓库内：体积大，且各自许可须单独核对。
UPSTREAM = Path(os.environ.get('UPSTREAM_DIR', '/data/inputs'))
BASE = Path(__file__).resolve().parent.parent
SRC = UPSTREAM / 'AnthropicMono-Regular.txt'
MAPLE = UPSTREAM / 'MapleMono-NF-CN-Regular.txt'
OUT = BASE / 'AnthropicMono-Regular-CJK-NF.ttf'

CELL = 1220                 # 目标 1 cell 步进
SCALE = CELL / 600.0        # Maple UPM 1000, 1 cell 600 -> 等比 2.03333


def log(*a):
    print(*a, flush=True)


def main():
    t0 = time.time()
    base = TTFont(SRC)
    src = TTFont(MAPLE)
    cb = base.getBestCmap()
    cs = src.getBestCmap()
    hm_s = src['hmtx'].metrics
    gs = src.getGlyphSet()

    glyf = base['glyf']
    hmtx = base['hmtx']
    order = base.getGlyphOrder()
    cmap_tables = base['cmap'].tables

    missing = [cp for cp in sorted(cs) if cp not in cb and cp >= 0x20]
    log('待补码位', len(missing), '| BMP', sum(1 for c in missing if c <= 0xFFFF),
        '| 非 BMP', sum(1 for c in missing if c > 0xFFFF))

    # 按源字形名去重（多个码位可能共用同一字形）
    cp_to_new = {}
    new_of_src = OrderedDict()
    for cp in missing:
        sg = cs[cp]
        if sg not in new_of_src:
            nm = 'm_' + sg
            new_of_src[sg] = nm
            adv_src = hm_s.get(sg, (600, 0))[0]
            if adv_src == 0:
                new_adv = 0                     # 组合音符保持零宽
            else:
                cells = max(1, round(adv_src / 600.0))
                new_adv = CELL * cells
            cp_to_new[cp] = (nm, new_adv)
        else:
            cp_to_new[cp] = (new_of_src[sg], None)   # adv 在绘制时按字形统一取

    log('去重后新增字形', len(new_of_src))

    # ---- 逐字形重绘（TTGlyphPen 把复合字形展开成简单轮廓，避免组件名冲突）
    adv_map = {}
    done = 0
    for sg, nm in new_of_src.items():
        adv_src = hm_s.get(sg, (600, 0))[0]
        new_adv = 0 if adv_src == 0 else CELL * max(1, round(adv_src / 600.0))
        adv_map[nm] = new_adv
        try:
            rec = DecomposingRecordingPen(gs)   # 把复合字形递归展开成简单轮廓
            gs[sg].draw(rec)
            pen = TTGlyphPen(None)
            rec.replay(pen)
        except Exception as e:
            log('  skip', sg, type(e).__name__)
            continue
        g = pen.glyph()
        coords = getattr(g, 'coordinates', None)
        if coords is not None and len(coords):
            g.coordinates.scale((SCALE, SCALE))
        try:
            g.recalcBounds(glyf)
        except Exception:
            pass
        glyf.glyphs[nm] = g
        order.append(nm)
        lsb = int(round(min(c[0] for c in coords))) if coords is not None and len(coords) else 0
        hmtx.metrics[nm] = (new_adv, lsb)
        done += 1
        if done % 8000 == 0:
            log('  重绘', done, '/', len(new_of_src), f'{time.time()-t0:.0f}s')
    log('重绘完成', done, f'{time.time()-t0:.0f}s')

    # ---- cmap：两张 format 4 只收 BMP；新建两张 format 12 收全部
    all_cp = dict(cb)
    for cp, (nm, _) in cp_to_new.items():
        all_cp[cp] = nm
        if cp <= 0xFFFF:
            for t in cmap_tables:
                if t.format == 4:
                    t.cmap[cp] = nm
    for plat, enc in ((0, 4), (3, 10)):
        t = CmapSubtable.newSubtable(12)
        t.platformID, t.platEncID, t.language = plat, enc, 0
        t.cmap = dict(all_cp)
        cmap_tables.append(t)
    log('cmap 子表:', [(t.platformID, t.platEncID, t.format, len(t.cmap)) for t in cmap_tables])

    # ---- 元数据 / 度量
    base['maxp'].numGlyphs = len(order)
    try:
        base['maxp'].recalc(base)
    except Exception as e:
        log('  maxp.recalc warn', e)
    base['hhea'].numberOfHMetrics = len(order)   # 全量，由 fontTools 编译压缩尾部相同值
    os2, sos2 = base['OS/2'], src['OS/2']
    for i in (1, 2, 3, 4):
        k = 'ulUnicodeRange%d' % i
        if hasattr(os2, k) and hasattr(sos2, k):
            setattr(os2, k, getattr(os2, k) | getattr(sos2, k))
    os2.xAvgCharWidth = CELL
    os2.usWeightClass = 400
    try:
        os2.usFirstCharIndex = min(all_cp)
        os2.usLastCharIndex = min(0xFFFF, max(c for c in all_cp if c <= 0xFFFF))
    except Exception:
        pass

    FAM, PS = 'Anthropic Mono CJK NF', 'AnthropicMono-CJK-NF-Regular'
    for r in base['name'].names:
        i = r.nameID
        def enc(s):
            return s.encode('mac_roman', 'replace') if r.platformID == 1 else s.encode('utf-16-be', 'replace')
        if i == 1: r.string = enc(FAM)
        elif i == 2: r.string = enc('Regular')
        elif i == 3: r.string = enc(FAM + ' Regular; Latin: Anthropic Mono; CJK/NF: Maple Mono NF CN')
        elif i == 4: r.string = enc(FAM + ' Regular')
        elif i == 5: r.string = enc('Version 1.0.0')
        elif i == 6: r.string = enc(PS)
        elif i == 16: r.string = enc(FAM)
        elif i == 17: r.string = enc('Regular')
        elif i == 0:
            r.string = enc('CJK and Nerd Font glyphs (c) 2022 The Maple Mono Project Authors, '
                           'SIL OFL 1.1; Latin glyphs: Anthropic Mono.')

    # 原字体没有 name ID 0，须新增一条，把上游署名写进字体本身（OFL 要求）
    COPY = ('Latin glyphs: Anthropic Mono. CJK and Nerd Font glyphs '
            '(c) 2022 The Maple Mono Project Authors, SIL OFL 1.1.')
    base['name'].setName(COPY, 0, 3, 1, 0x409)
    base['name'].setName(COPY, 0, 1, 0, 0)

    # post 保持 2.0：fontTools 编译时会把新增字形名写进 extraNames
    base.save(OUT)
    log('saved', OUT.name, OUT.stat().st_size // 1024, 'KB', f'{time.time()-t0:.1f}s')

    base.close()
    src.close()
    c = Counter(adv_map.values())
    log('新增字形步进分布', dict(c))


if __name__ == '__main__':
    main()
