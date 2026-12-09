# -*- coding: utf-8 -*-
"""把方头 Hangul 磨成圆头，与 Maple / 文圆体系列中文的圆头收笔对齐。

不引入任何新字体源：直接在现有 glyf 二次轮廓上做几何手术。

做法分两遍，顺序不能反：
  1) 端面圆帽：找出「笔画末端那条平切短边」（长约笔画宽 w，两侧各接
     一条反平行的长边），把它换成向外凸的半圆（两段二次贝塞尔）。
     圆帽半径 r = 该短边的一半，与中文圆头同量级。
  2) 外角圆化：剩下的 on-curve 直角（两条长直线相交，且为凸角）沿两边
     回退 r_corner，用原角点当控制点拉一段二次曲线。
     端面替换后，切点前后已带 off-curve，自动不会被二次处理。

只改 glyf 坐标；cmap / hmtx / GSUB / GPOS / 连字 / 步进一概不动。
"""
import math

# 端面短边的长度窗口（单位：字体 UPM=2000，Hangul 笔画宽约 130~170）
W_MIN, W_MAX = 96.0, 215.0
LONG_RATIO = 2.2          # 两侧长边至少是端面的 2.2 倍
PARALLEL_DOT = -0.72      # 两侧长边需近似反平行
PERP_TOL = 0.32           # 端面方向须与长边垂直
CORNER_MIN_DEG = 65.0     # 只磨近直角，避开 ㅅ 之类的斜笔交叉
CORNER_MAX_DEG = 115.0
CORNER_R = 0.46           # 外角圆角半径 = 笔画宽 × 此系数


def expand(points, flags):
    """展开 TrueType 隐含 on-curve 中点，返回 [(x,y,on)]（环形）。"""
    out = []
    for (x, y), fg in zip(points, flags):
        on = bool(fg & 1)
        if (not on) and out and (not out[-1][2]):
            px, py, _ = out[-1]
            out.append(((px + x) / 2.0, (py + y) / 2.0, True))
        out.append((float(x), float(y), on))
    return out


def unit(v):
    n = math.hypot(v[0], v[1])
    return (v[0] / n, v[1] / n) if n > 1e-9 else (0.0, 0.0)


def signed_area(pts):
    a = 0.0
    n = len(pts)
    for i in range(n):
        x0, y0, _ = pts[i]; x1, y1, _ = pts[(i + 1) % n]
        a += x0 * y1 - x1 * y0
    return a / 2.0


def add_round_caps(pts):
    """第一遍：平切端面 -> 半圆帽。返回新点序列。"""
    n = len(pts)
    if n < 4:
        return pts, 0
    # 找 on-curve 点之间的直线段（相邻两个 on 点，中间无 off）
    on_idx = [i for i, p in enumerate(pts) if p[2]]
    if len(on_idx) < 3:
        return pts, 0
    caps = []          # (seg_start_index, seg_end_index, r, ux,uy, vx,vy, O)
    for k, i in enumerate(on_idx):
        j = on_idx[(k + 1) % len(on_idx)]
        # 中间是否全是 off（即一段曲线）；只允许 0 个 off
        mid = []
        t = (i + 1) % n
        while t != j:
            mid.append(pts[t]); t = (t + 1) % n
        if mid:
            continue
        P, Q = pts[i], pts[j]
        dx, dy = Q[0] - P[0], Q[1] - P[1]
        L = math.hypot(dx, dy)
        if not (W_MIN <= L <= W_MAX):
            continue
        # 前一段长边：上一个 on 点 -> P，且中间无 off
        i_prev = on_idx[k - 1]
        mid_prev = []
        t = (i_prev + 1) % n
        while t != i:
            mid_prev.append(pts[t]); t = (t + 1) % n
        if mid_prev:
            continue
        A = pts[i_prev]
        # 后一段长边：Q -> 下一个 on 点，且中间无 off
        j_next = on_idx[(k + 2) % len(on_idx)]
        mid_next = []
        t = (j + 1) % n
        while t != j_next:
            mid_next.append(pts[t]); t = (t + 1) % n
        if mid_next:
            continue
        B = pts[j_next]
        d_prev = (P[0] - A[0], P[1] - A[1])
        d_next = (B[0] - Q[0], B[1] - Q[1])
        lp, ln = math.hypot(*d_prev), math.hypot(*d_next)
        if lp < LONG_RATIO * L or ln < LONG_RATIO * L:
            continue
        up, un = unit(d_prev), unit(d_next)
        if up[0] * un[0] + up[1] * un[1] > PARALLEL_DOT:
            continue
        u = unit((dx, dy))
        # 端面须垂直于长边
        if abs(up[0] * u[0] + up[1] * u[1]) > PERP_TOL:
            continue
        v = up                       # 外凸方向 = 进入端面的长边方向
        r = L / 2.0
        O = ((P[0] + Q[0]) / 2.0, (P[1] + Q[1]) / 2.0)
        caps.append((i, j, r, u[0], u[1], v[0], v[1], O))
    if not caps:
        return pts, 0
    # 按 i 从小到大插入；同一段不重复
    cap_by_i = {c[0]: c for c in caps}
    out = []
    i = 0
    while i < n:
        out.append(pts[i])
        if i in cap_by_i:
            _, _, r, ux, uy, vx, vy, O = cap_by_i[i]
            P = pts[i]
            C1 = (P[0] + r * vx, P[1] + r * vy, False)
            M = (O[0] + r * vx, O[1] + r * vy, True)
            Q = pts[cap_by_i[i][1]]
            C2 = (Q[0] + r * vx, Q[1] + r * vy, False)
            out.extend([C1, M, C2])
        i += 1
    return out, len(caps)


def round_corners(pts, w_est):
    """第二遍：凸直角 -> 圆角。只在角点前后均为 on（两段都是直线）时动。"""
    n = len(pts)
    if n < 4:
        return pts, 0
    out = []
    done = 0
    for i, P in enumerate(pts):
        if not P[2]:
            out.append(P); continue
        A = pts[(i - 1) % n]; B = pts[(i + 1) % n]
        if not (A[2] and B[2]):
            out.append(P); continue
        d_in = (P[0] - A[0], P[1] - A[1])
        d_out = (B[0] - P[0], B[1] - P[1])
        li, lo = math.hypot(*d_in), math.hypot(*d_out)
        if li < 1e-6 or lo < 1e-6:
            out.append(P); continue
        ui, uo = unit(d_in), unit(d_out)
        dot = max(-1.0, min(1.0, ui[0] * uo[0] + ui[1] * uo[1]))
        ang = math.degrees(math.acos(dot))
        if not (CORNER_MIN_DEG <= ang <= CORNER_MAX_DEG):
            out.append(P); continue
        # 内外直角一律磨圆：沿两边回退，原角点当二次控制点，
        # 凸角被切圆、凹角被填圆，与中文圆头的「口」同款。
        r = min(w_est * CORNER_R, li * 0.28, lo * 0.28)
        if r < 12:
            out.append(P); continue
        Ap = (P[0] - r * ui[0], P[1] - r * ui[1], True)
        Bp = (P[0] + r * uo[0], P[1] + r * uo[1], True)
        out.append(Ap)
        out.append((P[0], P[1], False))     # 原角点当二次控制点
        out.append(Bp)
        done += 1
    return out, done


def contour_segments(glyph):
    """拆出每个轮廓的 (coordinates, flags)，已展开隐含点。"""
    co, ends, fl = glyph.getCoordinates(glyph.parent) if hasattr(glyph, 'parent') else (None, None, None)
    return co, ends, fl


def soften_glyph(glyph, glyf, w_est=150.0):
    """就地改一个 simple glyph；返回 (端面数, 角数, 是否改动)。"""
    if glyph.isComposite() or glyph.numberOfContours <= 0:
        return 0, 0, False
    co = glyph.coordinates; fl = glyph.flags; ends = list(glyph.endPtsOfContours)
    new_co = []; new_fl = []; new_ends = []
    st = 0; caps = corners = 0
    for e in ends:
        pts = expand(list(co[st:e + 1]), list(fl[st:e + 1])); st = e + 1
        pts, c = add_round_caps(pts); caps += c
        pts, k = round_corners(pts, w_est); corners += k
        for x, y, on in pts:
            new_co.append((int(round(x)), int(round(y))))
            new_fl.append(1 if on else 0)
        new_ends.append(len(new_co) - 1)
    glyph.coordinates = type(co)(new_co)
    glyph.flags = type(fl)(new_fl)
    glyph.endPtsOfContours = new_ends
    glyph.numberOfContours = len(new_ends)
    glyph.recalcBounds(glyf)
    return caps, corners, (caps + corners) > 0


def rebuild_glyph(glyph, contours_pts):
    """从 [(x,y,on), ...] 列表重建 simple glyph（备用接口）。"""
    co = []; fl = []; ends = []
    for pts in contours_pts:
        for x, y, on in pts:
            co.append((int(round(x)), int(round(y))))
            fl.append(1 if on else 0)
        ends.append(len(co) - 1)
    glyph.coordinates = type(glyph.coordinates)(co)
    glyph.flags = type(glyph.flags)(fl)
    glyph.endPtsOfContours = ends
    glyph.numberOfContours = len(ends)
    glyph.program = None
    glyph.recalcBounds(type(glyph.coordinates))
