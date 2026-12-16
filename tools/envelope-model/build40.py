# 3D fold simulator for v34 (3 pages, double-sided). Tab fix: the napkin-corner tab goes through a slit in P3's band.
import math, json, re, os
ROT = float(os.environ.get('ROT', '-118'))
src = open('/home/claude/kb/v31/pocket34.py').read().replace("open('pocket33.py')", "open('/home/claude/kb/v31/pocket33.py')")
src = src.replace("TB0, TB1, TL = (12, e(12, Y1)), (40, e(40, Y1)), 27", "TB0, TB1, TL = (12, e(12, Y1)), (40, e(40, Y1)), 15")
src = src.replace("add(add(TB0, N, TL - 7), D, 5)", "add(add(TB0, N, TL - 5), D, 4)").replace("add(add(TB1, N, TL - 7), D, -5)", "add(add(TB1, N, TL - 5), D, -4)")
src = src[:src.index('# ---------------- flat, side A')]
src = src.replace("Y3, Y1, HM = 55, 77, 18", "Y3, Y1, HM = 51, 73, 18")
src = src.replace("F = 'Noto Sans CJK TC'", "F = 'Noto Sans CJK TC, Noto Sans TC, PingFang TC, Microsoft JhengHei, sans-serif'")
exec(src)

# ---- v36 content (user decisions 2026-12-15) ----
def art_P1in():   # face 2, opened page coords
    return (t(12, 140, '謝謝您的時間與指導', 7.2, 600, CREAM, 'start')
            + t(12, 150, '承蒙賜教，謹致微意，敬請查收。', 3.8, 400, CREAM, 'start')
            + t(12, 200, '東海大學餐旅管理學系　敬上', 3.6, 500, CREAM, 'start'))
art_back = (t(60, 199, '東海大學餐旅管理學系　407224 臺中市西屯區臺灣大道四段1727號', 2.6, 400, CREAM)
            + t(60, 204.5, 'T 04-2359-0121 #37703　thotel.thu.edu.tw', 2.6, 400, CREAM))
art_P2in = f'<rect width="{W}" height="{H}" fill="url(#lin)"/><polygon points="{P(*TRI)}" fill="{CREAM}"/>'   # face 4: blank triangle
_ang = -math.degrees(TH); _cx = 54; _cy = (e(_cx, Y3) + e(_cx, Y1)) / 2
NAMETAG = (f'<g transform="rotate({_ang:.2f} {_cx} {_cy:.2f})"><rect x="{_cx-36}" y="{_cy-5.5:.2f}" width="72" height="11" rx="2" fill="{CREAM}"/>'
           + t(_cx - 32, _cy + 1.9, '致', 4.6, 600, INK, 'start') + f'<path d="M{_cx-25},{_cy+2.6:.2f} H{_cx+32}" stroke="{GREY}" stroke-width="0.35"/>'
           + t(_cx - 22, _cy + 1.6, '王大明 老師', 4.8, 500, GREY, 'start', 'font-style="italic"') + '</g>')
def _row(y, label, body): return t(18, y, label, 4.3, 600, INK, 'start') + body
_ln = lambda x0, x1, y: f'<path d="M{x0},{y} H{x1}" stroke="{GREY}" stroke-width="0.35"/>'
art_P3face = (stitch(under(Y3, 3.5, 2, 116)) + NAMETAG + f'<rect x="10" y="116" width="98" height="92" rx="3" fill="{CREAM}"/>'
              + t(18, 129, '酬勞明細', 4.8, 700, INK, 'start') + t(100, 129, '（系辦填寫）', 3, 400, GREY, 'end')
              + _row(146, '金額', t(32, 146, '新臺幣', 3.6, 400, INK, 'start') + _ln(44, 90, 147) + t(100, 146, '元整', 3.6, 400, INK, 'end'))
              + _row(161, '項目', _ln(32, 100, 162))
              + _row(176, '日期', _ln(32, 50, 177) + t(51, 176, '年', 3.6, 400, INK, 'start') + _ln(56, 68, 177) + t(69, 176, '月', 3.6, 400, INK, 'start') + _ln(74, 86, 177) + t(87, 176, '日', 3.6, 400, INK, 'start'))
              + _row(191, '承辦', _ln(32, 100, 192)))

# ---- v37 face 5: sentence-style card (C) with the full fee list from the old envelope ----
def hw(x, y, s, size=4.2): return t(x, y, s, size, 500, '#2B4C7E', 'start', 'font-style="italic"')
def hwr(x, y, v, size=3.8, a='end'): return t(x, y, v, size, 500, '#2B4C7E', a, 'font-style="italic"')
def _ln2(x0, x1, y, col='#B9B4AA', w=0.28): return f'<path d="M{x0},{y:.2f} H{x1}" stroke="{col}" stroke-width="{w}"/>'
CX0, CX1, CY0, CY1 = 16, 110, 66, 215
L5, R5 = CX0 + 7, CX1 - 7
AMT0 = L5 + 34                                   # amount column starts here
ROWS = [('出席費', ''), ('審查費', ''), ('評稿費', ''), ('稿費', ''), ('講座鐘點費', '6,000'), ('膳雜費', ''), ('交通費', '1,200'),
        ('', ''), ('小計', '7,200', 'b'), ('代扣所得稅', '%', 't'), ('', ''), ('', ''), ('小計', '7,200', 'b')]
RH = 7.0; RY = CY0 + 31
def _rows():
    o = ''
    for i, r in enumerate(ROWS):
        y = RY + i * RH; lab, val = r[0], r[1]; kind = r[2] if len(r) > 2 else ''
        o += t(L5, y + 4.8, lab, 3.3, 600 if kind == 'b' else 400, INK if kind == 'b' else GREY, 'start')
        if kind == 't':
            o += t(AMT0 + 14, y + 4.8, '%', 3.3, 400, GREY, 'start') + _ln2(AMT0, AMT0 + 12, y + 5.3) + t(R5, y + 4.8, '元', 3, 400, GREY, 'end')
        else:
            if val: o += hwr(R5 - 5, y + 4.9, val)
            o += t(R5, y + 4.8, '元', 3, 400, GREY, 'end')
        o += _ln2(L5, R5, y + RH, INK if kind == 'b' else '#B9B4AA', 0.4 if kind == 'b' else 0.28)
    return o
_ry = RY + len(ROWS) * RH
art_P3face = (stitch(under(Y3, 3.5, 2, 116)) + f'<rect x="{CX0}" y="{CY0}" width="{CX1-CX0}" height="{CY1-CY0}" rx="3" fill="{CREAM}"/>'
    + t(L5, CY0 + 9, '酬勞明細', 4.6, 700, INK, 'start') + _ln2(L5, R5, CY0 + 12, INK, 0.5)
    + t(L5, CY0 + 21.5, '致', 4.4, 500, INK, 'start') + hw(L5 + 9, CY0 + 21.8, '王大明 老師') + _ln2(L5 + 7, R5, CY0 + 23.5)
    + t(L5, CY0 + 29, '謹致下列酬勞：', 3.1, 400, GREY, 'start')
    + _rows()
    + _ln2(L5, R5, _ry + 0.9, INK, 0.5)
    + t(L5, _ry + 9, '實發', 4.4, 700, INK, 'start') + t(L5 + 12, _ry + 9, '新臺幣', 3.6, 500, INK, 'start') + hwr(R5 - 10, _ry + 9.4, '7,200', 5.6)
    + _ln2(L5 + 25, R5 - 9, _ry + 10.5) + t(R5, _ry + 9, '元整', 3.6, 500, INK, 'end')
    + _ln2(L5, R5, _ry + 14.5, INK, 0.5)
    + t(L5, _ry + 21, '日期', 3, 500, GREY, 'start') + hw(L5 + 9, _ry + 21.3, '115.12.17') + t(L5 + 46, _ry + 21, '承辦', 3, 500, GREY, 'start') + hw(L5 + 55, _ry + 21.3, '王小美'))
def hw(x, y, s, size=4.2): return t(x, y, s, size, 500, '#2B4C7E', 'start', 'font-style="italic"')

# ---- v39 face 5: guest-folio layout with dot leaders (no title row, no folio number, Chinese only) ----
DOT = '#9C978D'
def dots(x0, x1, y): return f'<path d="M{x0:.2f},{y:.2f} H{x1:.2f}" stroke="{DOT}" stroke-width="0.55" stroke-linecap="round" stroke-dasharray="0 1.45"/>' if x1 > x0 + 1 else ''
def tw(s, size): return len(s) * size * 1.0
RH = 7.5; RY = CY0 + 31
def _rows():
    o = ''
    for i, r in enumerate(ROWS):
        y = RY + i * RH; lab, val = r[0], r[1]; kind = r[2] if len(r) > 2 else ''; base = y + 5.2
        if kind == 'b': o += _ln2(L5, R5, y + 0.6, INK, 0.4)
        o += t(L5, base, lab, 3.3, 600 if kind == 'b' else 400, INK if kind == 'b' else GREY, 'start')
        x = L5 + tw(lab, 3.3) + (2 if lab else 0)
        if kind == 't':
            o += dots(x, x + 13, base) + t(x + 15, base, '%', 3.3, 400, GREY, 'start'); x += 20
        if val and kind != 't': o += hwr(R5 - 5.5, base - 0.6, val)
        o += dots(x, R5 - 5, base) + t(R5, base, '元', 3, 400, GREY, 'end')
    return o
_ry = RY + len(ROWS) * RH
# date: three fixed segments separated by slashes (year / month / day)
DSEG = [(L5 + 9, L5 + 19), (L5 + 23, L5 + 30), (L5 + 34, L5 + 41)]
DATE = ''.join(_ln2(a, b, CY0 + 23.1) for a, b in DSEG) + ''.join(t((DSEG[i][1] + DSEG[i + 1][0]) / 2, CY0 + 22.5, '/', 3.4, 400, GREY, 'middle') for i in range(2))
DATE += ''.join(hw((a + b) / 2 - len(v) * 1.05, CY0 + 22, v, 3.8) for (a, b), v in zip(DSEG, ['115', '12', '17']))
art_P3face = (stitch(under(Y3, 3.5, 2, 116)) + f'<rect x="{CX0}" y="{CY0}" width="{CX1-CX0}" height="{CY1-CY0}" rx="3" fill="{CREAM}"/>'
    + t(L5, CY0 + 13, '致', 5, 600, INK, 'start') + _ln2(L5 + 8, R5, CY0 + 13.6) + hw(L5 + 10, CY0 + 12.4, '王大明 老師', 4.6)
    + t(L5, CY0 + 22.5, '日期', 3.1, 500, GREY, 'start') + DATE
    + t(L5 + 46, CY0 + 22.5, '承辦', 3.1, 500, GREY, 'start') + _ln2(L5 + 54.5, R5, CY0 + 23.1) + hw(L5 + 57, CY0 + 22, '王小美', 3.8)
    + _ln2(L5, R5, CY0 + 27.2, INK, 0.6)
    + _rows()
    + _ln2(L5, R5, _ry + 1.2, INK, 0.4) + _ln2(L5, R5, _ry + 2.1, INK, 0.4)
    + t(L5, _ry + 11.5, '實發金額', 4.4, 700, INK, 'start') + t(L5 + 21, _ry + 11.5, '新臺幣', 3.4, 500, INK, 'start')
    + dots(L5 + 33, R5 - 9, _ry + 11.9) + hwr(R5 - 10, _ry + 11, '7,200', 5.6) + t(R5, _ry + 11.5, '元整', 3.4, 500, INK, 'end'))
SL = 6
SLIT = [add(TB0, N, SL), add(TB1, N, SL)]; SLIT = [add(SLIT[0], D, -2), add(SLIT[1], D, 2)]
TABV = [TB0, add(TB0, N, SL) , add(TB1, N, SL), TB1]          # tab part still visible once tucked
HEMflat = [refl(p) for p in HEMf]
def bbox(pts, pad=0.5):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; return [min(xs) - pad, min(ys) - pad, max(xs) - min(xs) + 2 * pad, max(ys) - min(ys) + 2 * pad]
def svg(box, body, back=False):
    x0, y0, w, h = box
    return f'<svg width="{w:.2f}mm" height="{h:.2f}mm" viewBox="{x0:.2f} {y0:.2f} {w:.2f} {h:.2f}" style="overflow:visible">{body}</svg>'
def mirror_pts(pts, box): x0, y0, w, h = box; return [(2 * x0 + w - x, y) for x, y in pts]
def mirror_g(box, body): x0, y0, w, h = box; return f'<g transform="translate({2*x0+w:.2f},0) scale(-1,1)">{body}</g>'
def polyf(pts, fill='url(#lin)', extra=''): return f'<polygon points="{P(*pts)}" fill="{fill}" {extra}/>'
pieces = {}
def badge(x, y, n, r=6.5, rot=0):
    return (f'<g class="num"><circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="#E60012" stroke="#fff" stroke-width="0.8"/>'
            f'<text x="{x:.2f}" y="{y + r*0.42:.2f}" font-family="{F}" font-size="{r*1.25:.2f}" font-weight="700" fill="#fff" text-anchor="middle" transform="rotate({rot} {x:.2f} {y:.2f})">{n}</text></g>')
# P2: front (+z) = inner face, back = outside (back of envelope)
B2 = [0, 0, W, H]
pieces['p2'] = dict(box=B2, front=svg(B2, art_P2in + badge(13, 36, 4)), back=svg(B2, polyf([(0,0),(W,0),(W,H),(0,H)]) + art_back + badge(60, 40, 3)))
# P3: closed = A face up (amount card + slit); flat = B face (unprinted)
B3 = [0, 0, 118, H]
p3A = f'<clipPath id="k3"><polygon points="{P(*P3f)}"/></clipPath>' + polyf(P3f, extra='filter="url(#sh)"') + f'<g clip-path="url(#k3)">{art_P3face}</g>' \
      + f'<polyline points="{P(P3f[0], P3f[1])}" stroke="{HI}" stroke-width="0.45"/>' 
pieces['p3'] = dict(box=B3, front=svg(B3, p3A + badge(95, 64, 5)), back=svg(B3, polyf(mirror_pts(P3f, B3)) + badge(60, 140, 6)))
# P1: closed = A (outside art); flat = B (thank-you, authored in u = 120 - x)
B1 = [0, 0, W, H]
_HMv = HM / math.cos(TH)          # band height measured vertically
_n = (math.sin(TH), math.cos(TH))  # perpendicular, pointing down into P1
BAND = [(2, e(2, Y1)), (W, e(W, Y1)), (W, e(W, Y1 + _HMv)), (2, e(2, Y1 + _HMv))]
SHAD = [(2, e(2, Y1 + _HMv)), (W, e(W, Y1 + _HMv)), (W, e(W, Y1 + _HMv + 4)), (2, e(2, Y1 + _HMv + 4))]
_g0 = (60, e(60, Y1)); _g1 = (60 + _n[0] * HM, e(60, Y1) + _n[1] * HM); _s1 = (_g1[0] + _n[0] * 3.5, _g1[1] + _n[1] * 3.5)
GRAD = (f'<linearGradient id="bandG" gradientUnits="userSpaceOnUse" x1="{_g0[0]:.2f}" y1="{_g0[1]:.2f}" x2="{_g1[0]:.2f}" y2="{_g1[1]:.2f}">'
        '<stop offset="0" stop-color="#fff" stop-opacity="0.30"/><stop offset="0.18" stop-color="#fff" stop-opacity="0.10"/>'
        '<stop offset="0.6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.16"/></linearGradient>'
        f'<linearGradient id="shadG" gradientUnits="userSpaceOnUse" x1="{_g1[0]:.2f}" y1="{_g1[1]:.2f}" x2="{_s1[0]:.2f}" y2="{_s1[1]:.2f}">'
        '<stop offset="0" stop-color="#00223a" stop-opacity="0.55"/><stop offset="1" stop-color="#00223a" stop-opacity="0"/></linearGradient>')
band_art = (f'<polyline points="{P(BAND[3], BAND[2])}" stroke="{CREAM}" stroke-width="0.35" opacity="0.7"/>'
            + stitch([(2, e(2, Y1 + _HMv) - 3.5 / math.cos(TH)), (W, e(W, Y1 + _HMv) - 3.5 / math.cos(TH))]))
p1A = f'<clipPath id="k1"><polygon points="{P(*P1f)}"/></clipPath>' + polyf(P1f, extra='filter="url(#sh)"') + f'<g clip-path="url(#k1)">{art_P1out}{band_art}</g>'
p1B = f'<clipPath id="k1b"><polygon points="{P(*mirror_pts(P1f, B1))}"/></clipPath>' + polyf(mirror_pts(P1f, B1)) + f'<g clip-path="url(#k1b)">{art_P1in()}</g>'
pieces['p1'] = dict(box=B1, front=svg(B1, p1A + badge(60, 125, 1)), back=svg(B1, p1B + badge(100, 108, 2)))
# bottom glue flap on P3: folds behind P3 and is glued to P2, closing the pocket floor
FL = [(0, 220), (118, 220), (100, 234), (18, 234)]; BF = [0, 220, 118, 14]
pieces['flap'] = dict(box=BF, front=svg(BF, polyf(FL, extra=f'stroke="{HI}" stroke-width="0.3"')), back=svg(BF, polyf(mirror_pts(FL, BF), extra=f'stroke="{HI}" stroke-width="0.3"')))
# bills
BB = [25, 59, 70, 160]
bills = ''.join(f'<rect x="{4+i*1.5}" y="{59}" width="70" height="160" rx="1.2" fill="{MONEY}" stroke="#5E8F6B" stroke-width="0.3"/>' for i in range(3)) + t(41, 140, 'NT$1000', 6, 700, '#3F6B4C')
pieces['bills'] = dict(box=[4, 59, 74, 160], front=svg([4, 59, 74, 160], bills), back=svg([4, 59, 74, 160], ''))
defs = DEFS.replace('</defs>', GRAD + '</defs>').replace('<defs>', '<svg width="0" height="0" style="position:absolute"><defs>').replace('</defs>', '</defs></svg>')
data = {k: dict(box=v['box'], origin=v.get('origin')) for k, v in pieces.items()}
data['D'] = D; data['W'] = W; data['H'] = H
faces = {k: (v['front'], v['back']) for k, v in pieces.items()}
tpl = open('page40_template.html').read()
html = tpl.replace('/*DATA*/', json.dumps({k: v for k, v in data.items() if k != 'flap'})).replace('<!--DEFS-->', defs)
for k, (f, b) in faces.items():
    html = html.replace(f'<!--{k}F-->', f).replace(f'<!--{k}B-->', b)
html = html.replace('<div class="piece" id="flap">', '<div class="piece" id="flap" style="left:0mm;top:220mm;width:118mm;height:14mm;transform-origin:50% 0%">')
open('envelope_v40.html', 'w').write(html)
print('ok')

open('/home/claude/kb/v40/card5.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{(CX1-CX0+16)*8}" height="{(CY1-CY0+16)*8}" viewBox="{CX0-8} {CY0-8} {CX1-CX0+16} {CY1-CY0+16}">' + DEFS + '<rect x="0" y="0" width="130" height="230" fill="#0066A1"/>' + art_P3face + '</svg>')

print('card rows end', _ry, 'card bottom', CY1, 'needed', _ry + 24)
print('P1 edge at card corner', e(CX0, Y1), 'card top', CY0, '| mouth at x=0', Y3, 'bill top', 59)

print('--- writable sizes (mm) ---')
print('致', round(R5 - (L5 + 8), 1), 'x', round(13.6 - 4, 1))
print('date segs', [round(b - a, 1) for a, b in DSEG], '承辦', round(R5 - (L5 + 54.5), 1))
for lab, *rest in ROWS:
    kind = rest[1] if len(rest) > 1 else ''
    x = L5 + tw(lab, 3.3) + (2 if lab else 0)
    if kind == 't': print(lab, '% blank 13 ; amount', round((R5 - 5) - (x + 20), 1))
    else: print(lab or '(blank row)', round((R5 - 5) - x, 1))
print('實發', round((R5 - 9) - (L5 + 33), 1), 'row pitch', RH)
