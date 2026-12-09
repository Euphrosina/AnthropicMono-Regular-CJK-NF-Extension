# -*- coding: utf-8 -*-
"""Soft 分支：把方头韩文磨成圆头，并换掉不好区分的 1 / l。

基底 AnthropicMono-Regular-CJK-NF-Full-Lig.ttf（功能最全、带编程连字），
另起一炉输出 -Soft.ttf，原先三枚一个点都不动。

两处手术：
  A. 1 / l：改用同源 Maple Mono v7.9 的圆头造型（UPM 1000 -> 2000，
     倍率 1220/600 = 2.03333，基线 y=0 对齐）。1 有斜旗与底座，
     l 有下弯钩尾，I 仍是带上下横的衬线 I，三者一眼分开。
     0 / O 与其余西文一字未动。
  B. Hangul：U+AC00-D7A3 音节、U+1100-11FF Jamo、U+3130-318F 兼容 Jamo，
     用 round_hangul.py 把平切端面换成半圆帽、近直角磨成圆角，
     与 Maple / 文圆体系列中文的圆头收笔同款。中文、假名、NF 图标不动。

只改 glyf 坐标与 name 表；cmap / hmtx / GSUB / GPOS / maxp / 步进零变化。
"""
import json
import os
import shutil
import sys
from collections import Counter
from pathlib import Path

from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
sys.path.insert(0, str(HERE))
from round_hangul import soften_glyph  # noqa: E402

SRC = BASE / 'AnthropicMono-Regular-CJK-NF-Full-Lig.ttf'
MAPLE = Path(os.environ.get('MAPLE_SRC', '/data/inputs/MapleMono-NF-CN-Regular.txt'))
OUT = BASE / 'AnthropicMono-Regular-CJK-NF-Full-Lig-Soft.ttf'
REPORT = BASE / 'build_soft_report.json'

SCALE = 1220 / 600.0                 # Maple UPM 1000, 1 cell 600 -> 目标 1 cell 1220
FAMILY = 'Anthropic Mono CJK NF Full Lig Soft'
FULLNAME = 'Anthropic Mono CJK NF Full Lig Soft Regular'
PSNAME = 'AnthropicMonoCJKNF-FullLigSoft'

HANGUL_CPS = lambda cp: (
    0xAC00 <= cp <= 0xD7A3 or
    0x1100 <= cp <= 0x11FF or
    0x3130 <= cp <= 0x318F
)


def replace_latin(dst, src, chars=('1', 'l')):
    """把 Maple 的 one / l 等比缩放后替换到基底，字形名保持不变。"""
    sc = src.getBestCmap(); sg = src['glyf']
    dc = dst.getBestCmap(); dg = dst['glyf']
    done = {}
    for ch in chars:
        cp = ord(ch)
        dgn, sgn = dc[cp], sc[cp]
        g = sg[sgn]
        assert not g.isComposite() and g.numberOfContours > 0
        from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
        from fontTools.ttLib.tables.ttProgram import Program
        # 复用目标 glyph 对象（保留其表内引用），只换轮廓；清空缩放后失效的 hinting
        t = dg[dgn]
        t.coordinates = GlyphCoordinates(
            [(int(round(x * SCALE)), int(round(y * SCALE))) for x, y in g.coordinates])
        t.flags = type(t.flags)(list(g.flags))
        t.endPtsOfContours = list(g.endPtsOfContours)
        t.numberOfContours = g.numberOfContours
        t.program = Program()
        t.recalcBounds(dg)
        dst['hmtx'][dgn] = (1220, dst['hmtx'][dgn][1])
        done[ch] = dict(from_glyph=sgn, to_glyph=dgn,
                        src_bbox=(g.xMin, g.yMin, g.xMax, g.yMax),
                        dst_bbox=(t.xMin, t.yMin, t.xMax, t.yMax))
    return done


def rename(dst):
    """只改 name 表，内部家族名与 PostScript 名。"""
    nt = dst['name']
    for rec in nt.names:
        if rec.nameID in (1, 4, 6, 16, 17, 18, 21):
            try:
                s = rec.toUnicode()
            except Exception:
                continue
            if rec.nameID == 1:
                v = FAMILY
            elif rec.nameID == 4:
                v = FULLNAME
            elif rec.nameID == 6:
                v = PSNAME
            elif rec.nameID == 16:
                v = FAMILY
            elif rec.nameID == 21:
                v = 'Anthropic Mono CJK NF'
            else:
                v = s.replace('Anthropic Mono CJK NF Full Lig', FAMILY)
            rec.string = v.encode(rec.getEncoding()) if hasattr(rec, 'getEncoding') else v
    # nameID 3（Unique identifier）也带一句
    for rec in nt.names:
        if rec.nameID == 3:
            rec.string = f'{FAMILY} Regular; Soft branch; 2026'.encode(rec.getEncoding())


def main():
    assert SRC.exists() and MAPLE.exists()
    shutil.copy(SRC, OUT)
    dst = TTFont(OUT)
    src = TTFont(MAPLE)
    cm = dst.getBestCmap(); glyf = dst['glyf']

    # 记录基线，供终检比对
    before = {}
    for cp in [ord('中'), ord('文'), ord('あ'), 0xD55C, 0xAE00, 0xE000, ord('0'), ord('O'), ord('I')]:
        gn = cm[cp]; g = glyf[gn]
        before[cp] = (gn, tuple(int(v) for v in g.coordinates[0]) if len(g.coordinates) else (),
                      (g.xMin, g.yMin, g.xMax, g.yMax))

    print('=== A · 替换 1 / l ===', flush=True)
    latin = replace_latin(dst, src)
    for k, v in latin.items():
        print(f'  {k}: {v["from_glyph"]} -> {v["to_glyph"]} '
              f'bbox {v["src_bbox"]} -> {v["dst_bbox"]}', flush=True)

    print('=== B · 韩文圆化 ===', flush=True)
    cps = sorted(cp for cp in cm if HANGUL_CPS(cp))
    seen = set(); touched = 0; caps_total = corners_total = 0
    skipped = []; oob = []
    for i, cp in enumerate(cps):
        gn = cm[cp]
        if gn in seen:
            continue
        seen.add(gn)
        g = glyf[gn]
        if g.isComposite() or g.numberOfContours <= 0:
            skipped.append((f'U+{cp:05X}', 'composite/empty')); continue
        try:
            caps, corners, ch = soften_glyph(g, glyf, 150.0)
        except Exception as e:
            skipped.append((f'U+{cp:05X}', f'error: {type(e).__name__}: {e}'))
            continue
        caps_total += caps; corners_total += corners
        if ch:
            touched += 1
        # bbox 越界检查：2 cell 宽 2440，行高 2040 / -600
        if g.xMin < -40 or g.xMax > 2480 or g.yMin < -620 or g.yMax > 2080:
            oob.append((f'U+{cp:05X}', (g.xMin, g.yMin, g.xMax, g.yMax)))
        if i % 2000 == 0 and i:
            print(f'  {i}/{len(cps)} 字形已走 | 已改 {touched} | '
                  f'圆帽 {caps_total} 角 {corners_total}', flush=True)
    print(f'  完成：码位 {len(cps)} / 去重字形 {len(seen)} / 实际改动 {touched} | '
          f'圆帽 {caps_total} 角 {corners_total} | 跳过 {len(skipped)} | 越界 {len(oob)}', flush=True)
    if oob:
        print('  越界样例', oob[:8], flush=True)

    rename(dst)
    dst.save(OUT)
    dst.close(); src.close()
    print(f'  输出 {OUT.name} {OUT.stat().st_size//1048576} MiB', flush=True)

    # ---- 终检 ----
    a = TTFont(SRC); b = TTFont(OUT)
    ca, cb = a.getBestCmap(), b.getBestCmap()
    assert ca == cb, 'cmap 变了'
    ha, hb = a['hmtx'].metrics, b['hmtx'].metrics
    diff_adv = [gn for gn in ha if ha[gn][0] != hb[gn][0]]
    assert not diff_adv, f'步进变了: {diff_adv[:5]}'
    assert a['maxp'].numGlyphs == b['maxp'].numGlyphs
    # 未改动区域逐字形比对
    def sig(f, gn):
        g = f['glyf'][gn]
        if g.isComposite() or g.numberOfContours <= 0:
            return ('X',)
        return tuple((int(x), int(y), int(fl)) for (x, y), fl in zip(g.coordinates, g.flags))
    unchanged = {}
    for cp in [ord('中'), ord('文'), ord('あ'), 0xE000, ord('0'), ord('O'), ord('I')]:
        gn = ca[cp]; unchanged[f'U+{cp:05X}'] = (sig(a, gn) == sig(b, gn))
    assert all(unchanged.values()), unchanged
    changed = {}
    for cp in [ord('1'), ord('l'), 0xD55C, 0xAE00, 0xAC00, 0x3141]:
        gn = ca[cp]; changed[f'U+{cp:05X}'] = (sig(a, gn) != sig(b, gn))
    assert all(changed.values()), changed
    # GSUB 特性与 lookup 数量一致（连字未被动过）
    feat_a = sorted(set(r.FeatureTag for r in a['GSUB'].table.FeatureList.FeatureRecord))
    feat_b = sorted(set(r.FeatureTag for r in b['GSUB'].table.FeatureList.FeatureRecord))
    assert feat_a == feat_b
    lookups_a = a['GSUB'].table.LookupList.LookupCount
    lookups_b = b['GSUB'].table.LookupList.LookupCount
    assert lookups_a == lookups_b
    print('  终检 PASS | cmap 一致 / 步进零变化 / 字形数一致 / '
          f'GSUB 特性 {feat_b} / lookup {lookups_b}', flush=True)

    rep = dict(
      source=str(SRC.name), output=str(OUT.name), family=FAMILY,
      scale=SCALE, latin_replaced=latin,
      hangul_codepoints=len(cps), hangul_unique_glyphs=len(seen),
      hangul_glyphs_changed=touched, round_caps=caps_total, round_corners=corners_total,
      skipped=skipped[:20], bbox_oob=oob[:20], bbox_oob_count=len(oob),
      unchanged_checks=unchanged, changed_checks=changed,
      cmap_identical=True, advance_identical=True, numGlyphs=a['maxp'].numGlyphs,
      gsub_features=feat_b, gsub_lookups=lookups_b,
      note='只改 glyf 坐标与 name 表；中文、假名、NF 图标、连字与步进一律不动')
    REPORT.write_text(json.dumps(rep, ensure_ascii=False, indent=2))
    a.close(); b.close()
    print('  报告', REPORT.name, flush=True)


if __name__ == '__main__':
    main()
