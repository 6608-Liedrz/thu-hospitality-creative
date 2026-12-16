"""v44: no writing lines on 致 / 日期 / 承辦 / 新臺幣; the whole envelope uses two text sizes and two weights.
S = 3.2 mm (all small text), L = 7.5 mm (餐旅管理學系 on face 1, 承蒙您的指導 on face 2).  Weights 400 / 600."""
import sys, os, re
sys.path.insert(0, '/home/claude/kb/v42')
_o = sys.stdout; sys.stdout = open(os.devnull, 'w')
import spread as S
import card5 as C
sys.stdout = _o
ns = S.ns
CREAM, INK, GREY, BLUE, YEL, HW = S.CREAM, '#1D2B4A', '#595757', '#0066A1', S.YEL, '#2B4C7E'
FONT = 'Noto Sans CJK TC'
SM, LG = 3.2, 7.5
HWS = 4.5                                    # simulated handwriting (not printed), one size everywhere
HAIR, INKW = '#C9C3B6', 0.5
CX0, CX1, CY0, CY1 = 16, 110, 66, 215
L, R = 23, 103
stitch = ns['stitch'](ns['under'](51, 3.5, 2, 116))
CARD = f'<rect x="{CX0}" y="{CY0}" width="{CX1-CX0}" height="{CY1-CY0}" rx="3" fill="{CREAM}"/>'
sizes = {}                                   # inventory of printed sizes per face

def t(x, y, s, size, w=400, col=INK, a='start', face=None, extra=''):
    if face: sizes.setdefault(face, []).append((size, w, s))
    return (f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size}" font-weight="{w}" '
            f'fill="{col}" text-anchor="{a}" {extra}>{s}</text>')
BLANK = True                                 # show the card as printed, nothing filled in
def hw(x, y, s, a='start'): return '' if BLANK else t(x, y, s, HWS, 400, HW, a)
def hair(x0, x1, y): return f'<path d="M{x0:.2f},{y:.2f} H{x1:.2f}" stroke="{HAIR}" stroke-width="0.25"/>'
def rule(y): return f'<path d="M{L},{y:.2f} H{R}" stroke="{INK}" stroke-width="{INKW}"/>'
tw = lambda s, size: len(s) * size

RH = 8.25                                    # 致 row grew 1.5x (9 -> 13.5 mm); rows give back 0.25 mm each
CH = 14                                      # chamfer: top-right corner cut along the pocket-mouth slope (0.6)
def card_shape(chamfer):
    r = 3
    if not chamfer: return CARD
    xa, ya = CX0 + CH, CY0 + CH * 0.6         # top-left corner cut, parallel to the pocket mouth above it
    d = (f'M{CX0},{ya} L{xa},{CY0} H{CX1-r} A{r},{r} 0 0 1 {CX1},{CY0+r} V{CY1-r} A{r},{r} 0 0 1 {CX1-r},{CY1} '
         f'H{CX0+r} A{r},{r} 0 0 1 {CX0},{CY1-r} Z')
    return f'<path d="{d}" fill="{CREAM}"/>'
def card(chamfer=False, dot=False, pin=None):
    F = '5'
    if pin:                                   # square-cornered card pinned at its top-left corner
        s = f'<rect x="{CX0}" y="{CY0}" width="{CX1-CX0}" height="{CY1-CY0}" fill="{CREAM}"/>'
        px, py, pr = {'corner': (CX0, CY0, 2.0), 'inset': (CX0 + 4.5, CY0 + 4.5, 1.6)}[pin]
        s += f'<circle cx="{px}" cy="{py}" r="{pr}" fill="{YEL}"/>'
    else:
        s = card_shape(chamfer)
    yb = CY0 + 12.5
    s += t(L, yb, '致', SM, 600, INK, face=F) + hw(L + 8, yb, '王大明 老師')
    if dot:                                  # yellow dot in the blue corner the chamfer leaves, at its incentre
        a, b = CH, CH * 0.6; c = (a * a + b * b) ** 0.5; P_ = a + b + c
        ix = (c * CX0 + b * (CX0 + a) + a * CX0) / P_; iy = (c * CY0 + b * CY0 + a * (CY0 + b)) / P_
        s += f'<circle cx="{ix:.2f}" cy="{iy:.2f}" r="1.6" fill="{YEL}"/>'
    yd = yb + 13.5
    SL = [L + 22, L + 33]                    # two fixed slashes: 年 ／ 月 ／ 日
    s += t(L, yd, '日期', SM, 400, GREY, face=F) + ''.join(t(x, yd, '／', SM, 400, GREY, 'middle', face=F) for x in SL)
    s += hw(L + 15, yd, '115', 'middle') + hw(L + 27.5, yd, '12', 'middle') + hw(L + 38.5, yd, '17', 'middle')
    s += t(L + 50, yd, '承辦', SM, 400, GREY, face=F) + hw(L + 59, yd, 'Amy')
    y = yd + 5; s += rule(y)
    rows = [('出席費',), ('審查費',), ('評稿費',), ('稿費',), ('講座鐘點費', '24,000'), ('膳雜費',), ('交通費', '1,200'),
            ('',), ('應付合計', '25,200', None, 'sum'),
            ('代扣所得稅', '2,400', None, 'rate', '10'), ('健保補充保費', '506', None, 'rate', '2.11'), ('',)]
    for i, r in enumerate(rows):
        lab = r[0]; val = r[1] if len(r) > 1 else ''; note = r[2] if len(r) > 2 else None
        kind = r[3] if len(r) > 3 else ''; base = y + RH - 2.4
        if lab: s += t(L, base, lab, SM, 600 if kind == 'sum' else 400, INK if kind == 'sum' else GREY, face=F)
        if note: s += hw(L, base, note)
        if kind == 'rate':
            xp = L + tw('健保補充保費', SM) + 13   # same % position on both rate rows
            s += hw(xp - 1.5, base, r[4], 'end') + t(xp, base, '%', SM, 400, GREY, face=F)
        if val: s += hw(R, base, val, 'end')
        y += RH
        s += rule(y) if i in (7, len(rows) - 1) else hair(L, R, y)
    yb = y + 9.5
    s += (t(L, yb, '實發金額', SM, 600, BLUE, face=F) + t(L + 16, yb, '新臺幣', SM, 400, INK, face=F)
          + hw(R - 9, yb, '22,294', 'end') + t(R, yb, '元整', SM, 400, INK, 'end', face=F))
    return s, yb

def face2(sign_base):
    F = '2'; step = LG * 1.12; s = ''
    for i, c in enumerate(S.L1): s += t(40, CY0 + i * step + 0.88 * LG, c, LG, 600, CREAM, 'middle', face=F if i == 0 else None)
    s += f'<path d="M40,{CY0 + 6*step + 3:.1f} v9" stroke="{YEL}" stroke-width="0.8"/>'
    for i, c in enumerate(S.L2):
        s += t(29.5, CY0 + 0.6 + i * SM * 1.45 + 0.88 * SM, S.VERT.get(c, c), SM, 400, CREAM, 'middle', face=F if i == 0 else None)
    return s + t(14, sign_base, S.SIGN, SM, 600, CREAM, face=F, extra='letter-spacing="0.13"')

def face1():
    a = ns['art_P1out']
    a = a.replace('font-size="3.6" font-weight="500"', 'font-size="3.2" font-weight="400"')
    a = a.replace('font-size="3.4" font-weight="400"', 'font-size="3.2" font-weight="400"')
    for m in re.finditer(r'font-size="([\d.]+)" font-weight="(\d+)"[^>]*>([^<]*)<', a): sizes.setdefault('1', []).append((float(m.group(1)), int(m.group(2)), m.group(3)))
    return a + ns['band_art']

def face3():
    F = '3'
    return (t(60, 193, '東海大學餐旅管理學系', SM, 600, CREAM, 'middle', face=F)
            + t(60, 198.5, '407224 臺中市西屯區臺灣大道四段1727號', SM, 400, CREAM, 'middle', face=F)
            + t(60, 204, 'T 04-2359-0121 #37703　thotel.thu.edu.tw', SM, 400, CREAM, 'middle', face=F))

f5, yb = card(); f2 = face2(yb); f1 = face1(); f3 = face3()
P = S.P
def panel(poly, art, ox, oy, cid, title):
    return (f'<g transform="translate({ox},{oy})"><clipPath id="{cid}"><polygon points="{P(poly)}"/></clipPath>'
            f'<polygon points="{P(poly)}" fill="url(#lin)"/><g clip-path="url(#{cid})">{art}</g>'
            f'<text x="0" y="-6" font-family="{FONT}" font-size="6" font-weight="700" fill="#1D2B4A">{title}</text></g>')
body = (panel(ns['P1f'], f1, 10, 24, 'q1', '1 號面')
        + C.spread(stitch + f5, f2, 150, 24, '', []).replace('<text x="0" y="-8"', '<text x="0" y="-8"')
        + f'<text x="150" y="18" font-family="{FONT}" font-size="6" font-weight="700" fill="#1D2B4A">5 號面＋2 號面（打開後）</text>'
        + panel([(0, 0), (120, 0), (120, 220), (0, 220)], f3, 410, 24, 'q3', '3 號面'))
W, H = 540, 256
open('/home/claude/kb/v42/v44.svg', 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*4}" height="{H*4}" viewBox="0 0 {W} {H}">{ns["DEFS"]}'
    f'<rect width="100%" height="100%" fill="#ECEAE4"/>{body}</svg>')
open('/home/claude/kb/v42/card44.svg', 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{(CX1-CX0+12)*12}" height="{(CY1-CY0+12)*12}" '
    f'viewBox="{CX0-6} {CY0-6} {CX1-CX0+12} {CY1-CY0+12}"><rect x="0" y="0" width="130" height="230" fill="{BLUE}"/>{f5}</svg>')
allsz = sorted({(sz, w) for v in sizes.values() for sz, w, _ in v})
print('printed size/weight combos:', allsz)
for k in sorted(sizes): print(k, sorted({(sz, w) for sz, w, _ in sizes[k]}))

def closeup(f5, ox, title):
    return (f'<g transform="translate({ox},0)"><rect x="{CX0-6}" y="{CY0-6}" width="{CX1-CX0+12}" height="{CY1-CY0+12}" fill="{BLUE}"/>'
            f'{f5}<text x="{CX0-6}" y="{CY0-10}" font-family="{FONT}" font-size="5" font-weight="700" fill="#1D2B4A">{title}</text></g>')
vs = [('A 圓點壓在角上', card(pin='corner')[0]), ('B 圓點在角內', card(pin='inset')[0])]
sheet = ''.join(closeup(f, i * 112, tt) for i, (tt, f) in enumerate(vs))
open('/home/claude/kb/v42/card45_variants.svg', 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{224*6}" height="{(CY1-CY0+30)*6}" viewBox="{CX0-8} {CY0-18} 224 {CY1-CY0+30}">'
    f'<rect x="{CX0-8}" y="{CY0-18}" width="224" height="{CY1-CY0+30}" fill="#ECEAE4"/>{sheet}</svg>')
f5r, ybr = card(pin='corner')
sp = C.spread(stitch + f5r, face2(ybr), 14, 24, '', [])
open('/home/claude/kb/v42/spread45.svg', 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{268*5}" height="{256*5}" viewBox="0 0 268 256">{ns["DEFS"]}'
    f'<rect width="100%" height="100%" fill="#ECEAE4"/>{sp}</svg>')
print('實發 baseline', ybr)
