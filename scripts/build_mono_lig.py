# -*- coding: utf-8 -*-
"""Anthropic Mono CJK NF Full Lig · 编程连字分支

在 AnthropicMono-Regular-CJK-NF-Full.ttf 之上，把 Maple Mono NF CN 的
编程连字（calt）整套搬过来，做成单独一份分支字体。

Maple 的连字机制（已逐表核对）：
  - 126 个 type 6 ChainContextSubst（format 1 / 3）描述触发上下文；
  - 每个上下文引用 120 个 type 1 SingleSubst 之一；
  - 单替换把序列里某个字符换成 .liga / .seq 连字字形，
    其余字符换成 SPC（空轮廓但占一格）。连字字形轮廓跨出自己的 advance，
    与后面的空字形拼起来正好是整串宽度，所以等宽不变。
  - 108 个辅助字形（连字、序列件、SPC、cv 变体）全部无 Unicode、
    全部在 glyf 里、源 advance 全是 600（1 cell）。

迁移口径：
  - 有 Unicode 的输入字形，按码位映射到合并字体里真正拥有该码位的字形名；
  - 108 个辅助字形复制轮廓，按 SCALE = 1220/600 = 2.03333 等比缩放，
    advance 按 600 的整数倍归到 N*1220；名字统一加 lg_ 前缀并把点换成下划线；
  - 246 个 lookup 深拷贝后重写全部字形名与 SubstLookupRecord.LookupListIndex，
    追加到基底 GSUB 末尾，不改动原有 18 个 lookup；
  - 新特性 calt 与 liga 指向同一批新 lookup，挂到所有 Script 的
    DefaultLangSys 与 LangSysRecord，让浏览器、编辑器与终端都认。
"""
import copy, time
from collections import Counter, defaultdict
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import DecomposingRecordingPen

BASE = Path(__file__).resolve().parent.parent
SRC = BASE / 'AnthropicMono-Regular-CJK-NF-Full.ttf'
MAPLE = Path('/data/inputs/MapleMono-NF-CN-Regular.txt')
OUT = BASE / 'AnthropicMono-Regular-CJK-NF-Full-Lig.ttf'
CELL = 1220
SCALE = CELL / 600.0


def log(*a):
    print(*a, flush=True)


def main():
    t0 = time.time()
    base = TTFont(SRC)
    maple = TTFont(MAPLE)
    bcm = base.getBestCmap()
    mcm = maple.getBestCmap()
    mrev = defaultdict(list)
    for c, n in mcm.items():
        mrev[n].append(c)

    bgs = base['GSUB'].table
    mgs = maple['GSUB'].table
    mll = mgs.LookupList.Lookup

    # ------------------------------------------------------------ 1. 收集 lookup
    calt_idx = []
    for fr in mgs.FeatureList.FeatureRecord:
        if fr.FeatureTag == 'calt':
            calt_idx.extend(fr.Feature.LookupListIndex)
    ref_idx = set()
    for li in calt_idx:
        for st in mll[li].SubTable:
            for r in getattr(st, 'SubstLookupRecord', []) or []:
                ref_idx.add(r.LookupListIndex)
    src_idx = sorted(set(calt_idx) | ref_idx)
    log('calt 上下文 lookup', len(calt_idx), '| 单替换 lookup', len(ref_idx),
        '| 合计待迁', len(src_idx))

    # ------------------------------------------------------------ 2. 收集字形名
    names = set()

    def collect(o, depth=0):
        if depth > 14:
            return
        if isinstance(o, str):
            names.add(o)
            return
        if isinstance(o, (list, tuple)):
            for x in o:
                collect(x, depth + 1)
            return
        if isinstance(o, dict):
            names.update(k for k in o if isinstance(k, str))
            for v in o.values():
                if isinstance(v, str):
                    names.add(v)
            return
        if not hasattr(o, '__dict__'):
            return
        for k, v in vars(o).items():
            if k in ('Format', 'LookupType', 'LookupFlag', 'MarkFilteringSet',
                     'LookupListIndex', 'SequenceIndex', 'SubstLookupRecord'):
                if k == 'SubstLookupRecord':
                    collect(v, depth + 1)
                continue
            collect(v, depth + 1)

    for i in src_idx:
        for st in mll[i].SubTable:
            collect(st)
    log('lookup 中出现字形名', len(names))

    aux = sorted(n for n in names if not mrev.get(n))
    base_names = sorted(n for n in names if mrev.get(n))
    log('  有 Unicode（按码位映射）', len(base_names),
        '| 无 Unicode（复制轮廓）', len(aux))

    def newname(n):
        return 'lg_' + n.replace('.', '_')

    aux_new = {n: newname(n) for n in aux}
    longest = max(len(x) for x in aux_new.values())
    assert longest < 60, '字形名过长: %d' % longest

    # 映射表：Maple 字形名 -> 合并字体字形名 / 新复制字形名
    gm = {}
    unmapped = []
    for n in names:
        if n in aux_new:
            gm[n] = aux_new[n]
        else:
            cps = mrev.get(n)
            target = None
            for c in cps or []:
                if c in bcm:
                    target = bcm[c]
                    break
            if target:
                gm[n] = target
            else:
                unmapped.append(n)
    log('  可映射', len(gm), '| 无法映射', len(unmapped), unmapped[:8])
    assert not unmapped, '存在无法映射的输入字形'

    # ------------------------------------------------------------ 3. 复制辅助字形
    glyf, hmtx = base['glyf'], base['hmtx']
    order = base.getGlyphOrder()
    mhm = maple['hmtx'].metrics
    mglyf = maple['glyf']
    mgs_set = maple.getGlyphSet()
    adv_stat = Counter()
    failed = []
    for n in aux:
        nm = aux_new[n]
        src_adv = mhm.get(n, (600, 0))[0]
        cells = round(src_adv / 600.0) if src_adv else 0
        new_adv = CELL * cells
        adv_stat[new_adv] += 1
        pen = TTGlyphPen(None)
        try:
            rec = DecomposingRecordingPen(mgs_set)
            mgs_set[n].draw(rec)          # 复合字形在此展开成简单轮廓
            rec.replay(pen)
        except Exception as e:
            log('  [跳过]', n, type(e).__name__)
            failed.append(n)
            continue
        g = pen.glyph()
        coords = getattr(g, 'coordinates', None)
        if coords is not None and len(coords):
            coords.scale((SCALE, SCALE))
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
    log('辅助字形复制完成', len(aux) - len(failed), '| advance 分布', dict(adv_stat),
        '| 展开失败', len(failed), failed[:8], f'{time.time()-t0:.0f}s')
    for n in failed:
        gm.pop(n, None)

    # ------------------------------------------------------------ 4. 复制并重写 lookup
    start = len(bgs.LookupList.Lookup)
    idx_map = {old: start + k for k, old in enumerate(src_idx)}
    log('原 lookup', start, '| 新 lookup 起点', start,
        '| 合计', start + len(src_idx))
    assert start + len(src_idx) < 65535

    def rewrite(o, depth=0):
        if depth > 18:
            return
        if isinstance(o, (list, tuple)):
            for x in o:
                rewrite(x, depth + 1)
            return
        if isinstance(o, dict):
            return
        if not hasattr(o, '__dict__'):
            return
        for k, v in list(vars(o).items()):
            if k == 'glyphs' and isinstance(v, list):
                o.__dict__[k] = [gm[x] for x in v if isinstance(x, str) and x in gm]
            elif k == 'mapping' and isinstance(v, dict):
                nm = {}
                for a, b in v.items():
                    ga, gb = gm.get(a), gm.get(b)
                    if ga and gb and ga not in nm:
                        nm[ga] = gb
                o.__dict__[k] = nm
            elif k in ('Input', 'Backtrack', 'LookAhead') and isinstance(v, list):
                o.__dict__[k] = [gm[x] if isinstance(x, str) and x in gm else x
                                 for x in v]
            elif k == 'SubstLookupRecord' and isinstance(v, list):
                for r in v:
                    rewrite(r, depth + 1)
            elif k == 'LookupListIndex' and isinstance(v, int):
                o.__dict__[k] = idx_map.get(v, v)
            elif isinstance(v, (list, tuple)) or hasattr(v, '__dict__'):
                rewrite(v, depth + 1)

    new_lookups = []
    for old in src_idx:
        lk = copy.deepcopy(mll[old])
        for st in lk.SubTable:
            rewrite(st)
        new_lookups.append(lk)
    bgs.LookupList.Lookup.extend(new_lookups)
    bgs.LookupList.LookupCount = len(bgs.LookupList.Lookup)

    # ------------------------------------------------------------ 5. 注册特性
    new_calt = [idx_map[i] for i in calt_idx]
    fl = bgs.FeatureList
    from fontTools.ttLib.tables import otTables

    def add_feature(tag, lookups):
        for fr in fl.FeatureRecord:
            if fr.FeatureTag == tag:
                for li in lookups:
                    if li not in fr.Feature.LookupListIndex:
                        fr.Feature.LookupListIndex.append(li)
                fr.Feature.LookupIndexCount = len(fr.Feature.LookupListIndex)
                return fr
        fr = otTables.FeatureRecord()
        fr.FeatureTag = tag
        f = otTables.Feature()
        f.FeatureParams = None
        f.LookupListIndex = list(lookups)
        f.LookupIndexCount = len(lookups)
        fr.Feature = f
        fl.FeatureRecord.append(fr)
        return fr

    fr_calt = add_feature('calt', new_calt)
    fr_liga = add_feature('liga', new_calt)
    fl.FeatureCount = len(fl.FeatureRecord)
    idx_calt = fl.FeatureRecord.index(fr_calt)
    idx_liga = fl.FeatureRecord.index(fr_liga)
    log('特性: calt idx', idx_calt, '| liga idx', idx_liga,
        '| 各挂 lookup', len(new_calt))

    # 把新特性挂到所有 Script 的默认语言系统与各 LangSys
    scripts = 0
    for sr in bgs.ScriptList.ScriptRecord:
        ls = sr.Script.DefaultLangSys
        if ls is not None:
            for fi in (idx_calt, idx_liga):
                if fi not in ls.FeatureIndex:
                    ls.FeatureIndex.append(fi)
            ls.FeatureIndexCount = len(ls.FeatureIndex)
        for lr in getattr(sr.Script, 'LangSysRecord', []) or []:
            for fi in (idx_calt, idx_liga):
                if fi not in lr.LangSys.FeatureIndex:
                    lr.LangSys.FeatureIndex.append(fi)
            lr.LangSys.FeatureIndexCount = len(lr.LangSys.FeatureIndex)
        scripts += 1
    bgs.ScriptList.ScriptCount = len(bgs.ScriptList.ScriptRecord)
    log('已挂到', scripts, '个 Script')

    # ------------------------------------------------------------ 6. 元数据
    base['maxp'].numGlyphs = len(order)
    try:
        base['maxp'].recalc(base)
    except Exception as e:
        log('  maxp.recalc warn', e)
    base['hhea'].numberOfHMetrics = len(order)

    FAM, PS = 'Anthropic Mono CJK NF Full Lig', 'AnthropicMono-CJK-NF-Full-Lig-Regular'
    CREDIT = ('Latin glyphs: Anthropic Mono. CJK, Nerd Font icons and programming '
              'ligatures (c) 2022 The Maple Mono Project Authors, SIL OFL 1.1. '
              'Additional CJK, Hangul and symbol glyphs: Noto Sans CJK / '
              'Source Han Sans (c) 2014-2022 Adobe, SIL OFL 1.1.')
    for r in base['name'].names:
        i = r.nameID
        def enc(s):
            return (s.encode('mac_roman', 'replace') if r.platformID == 1
                    else s.encode('utf-16-be', 'replace'))
        if i == 1: r.string = enc(FAM)
        elif i == 2: r.string = enc('Regular')
        elif i == 3: r.string = enc(FAM + ' Regular; programming ligatures: Maple Mono NF CN calt')
        elif i == 4: r.string = enc(FAM + ' Regular')
        elif i == 5: r.string = enc('Version 1.2.0')
        elif i == 6: r.string = enc(PS)
        elif i == 16: r.string = enc(FAM)
        elif i == 17: r.string = enc('Regular')
        elif i == 0: r.string = enc(CREDIT)
    base['name'].setName(CREDIT, 0, 3, 1, 0x409)
    base['name'].setName(CREDIT, 0, 1, 0, 0)

    # 显式同步字形顺序，并清掉 fontTools 缓存的反向映射
    base.glyphOrder = list(order)
    base['maxp'].numGlyphs = len(base.glyphOrder)
    base._reverseGlyphMap = None
    gid = base.getReverseGlyphMap(rebuild=True)

    # OpenType 规范要求 Coverage 按 glyph id 升序；Maple 原来的顺序在新字体里已失效。
    # 只排序 Coverage.glyphs（集合语义），不碰 ChainSubRule 的 Input/Backtrack（序列语义）。
    def sort_coverages(o, depth=0):
        if depth > 20:
            return
        if isinstance(o, (list, tuple)):
            for x in o:
                sort_coverages(x, depth + 1)
            return
        if isinstance(o, dict):
            return
        if not hasattr(o, '__dict__'):
            return
        gl = getattr(o, 'glyphs', None)
        if isinstance(gl, list) and gl:
            valid = [x for x in gl if isinstance(x, str) and x in gid]
            o.glyphs = sorted(set(valid), key=lambda n: gid[n])
        for k, v in list(vars(o).items()):
            if k in ('glyphs', 'mapping', 'classDefs', 'LookupListIndex'):
                continue
            sort_coverages(v, depth + 1)

    for lk in new_lookups:
        for st in lk.SubTable:
            sort_coverages(st)

    missing = sorted({v for v in gm.values() if v not in set(base.glyphOrder)})
    log('保存前检查：glyphOrder', len(base.glyphOrder), '| 悬空引用', len(missing),
        missing[:8])
    assert not missing, 'GSUB 里仍有不存在的字形名: %s' % missing[:8]

    base.save(OUT)
    log('saved', OUT.name, OUT.stat().st_size // 1024, 'KB',
        f'{time.time()-t0:.1f}s')
    base.close()
    maple.close()


if __name__ == '__main__':
    main()
