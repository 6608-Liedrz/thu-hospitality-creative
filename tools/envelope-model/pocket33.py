# v32: three-step napkin pocket envelope. The tri-fold's own layers ARE the three diagonal steps:
#   deepest -> top:  P2 inner (unprinted cream)  |  PF pocket flap  |  P3 inner flap  |  P1 front cover
# Front-view coords (mm, y down), closed 120 x 220. Flat (side A up): P1 [2,120] | P2 [120,240] | P3 [240,358]; PF hangs below P2.
#   P1 flat = front; P3 flat = front + 240; PF flat = (240 - x, 440 - y) (printed rotated 180 deg); P2 back view = flat - 120.
import json, math
BLUE, LIN, CREAM, YEL, GREY, INK, RED, MONEY = '#0066A1', '#2A80B3', '#F5F1E8', '#FDDB5D', '#595757', '#1D2B4A', '#E60012', '#8DBF9A'
F = 'Noto Sans CJK TC'; W, H = 120, 220
R = 72; S = 22                      # rise of each diagonal across the width; vertical step between edges
Y_PF, Y_P3, Y_P1 = 55, 55 + S, 55 + 2 * S
def e(x, y0): return y0 - R * x / W
TH = math.atan2(R, W); D = (math.cos(TH), -math.sin(TH)); N = (-math.sin(TH), -math.cos(TH))   # edge direction, up-normal
def P(*pts): return ' '.join(f'{x:.2f},{y:.2f}' for x, y in pts)
def t(x, y, s, size=5, w=400, col=INK, a='middle', extra=''):
    return f'<text x="{x:.2f}" y="{y:.2f}" font-family="{F}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{a}" {extra}>{s}</text>'
LV = json.load(open('/home/claude/kb/v17/logo_vec.json'))
xs = [v['rect'][0] for v in LV] + [v['rect'][2] for v in LV]; ys = [v['rect'][1] for v in LV] + [v['rect'][3] for v in LV]
def logo(cx, cy, width):   # original logo, unchanged, scale only
    s = width / (max(xs) - min(xs)); ox, oy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2; out = ''
    for v in LV:
        d = []
        for op, p in v['segs']:
            if op == 'Z': d.append('Z'); continue
            d.append(op + ' '.join(f'{cx + (p[i] - ox) * s:.2f},{cy + (p[i + 1] - oy) * s:.2f}' for i in range(0, len(p), 2)))
        out += f'<path d="{" ".join(d)}" fill="{YEL if v["fill"][0] - v["fill"][2] > 0.3 else GREY}" fill-rule="{"evenodd" if v["even_odd"] else "nonzero"}"/>'
    return out
DEFS = (f'<defs><pattern id="lin" width="1.2" height="1.2" patternUnits="userSpaceOnUse"><rect width="1.2" height="1.2" fill="{BLUE}"/>'
        f'<path d="M0,0.3 H1.2 M0.3,0 V1.2" stroke="{LIN}" stroke-width="0.2"/></pattern>'
        '<pattern id="glue" width="2.5" height="2.5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="2.5" height="2.5" fill="#fff"/><line x1="0" y1="0" x2="0" y2="2.5" stroke="#999" stroke-width="1"/></pattern>'
        '<filter id="sh" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="1.1" stdDeviation="1.0" flood-opacity="0.5"/></filter></defs>')
def stitch(pts): return f'<polyline points="{P(*pts)}" fill="none" stroke="{CREAM}" stroke-width="0.35" stroke-dasharray="1.6 1.2" opacity="0.85"/>'
def under(y0, d=3.5, x0=0, x1=W): return [(x0, e(x0, y0) + d / math.cos(TH)), (x1, e(x1, y0) + d / math.cos(TH))]
# ---------------- panel outlines (front coords) ----------------
P1x0 = 2; P3x1 = 118
P1_poly = [(P1x0, e(P1x0, Y_P1)), (W, e(W, Y_P1)), (W, H), (P1x0, H)]
P3_poly = [(0, e(0, Y_P3)), (P3x1, e(P3x1, Y_P3)), (P3x1, H), (0, H)]
XC = Y_PF * W / R
PF_poly = [(0, e(0, Y_PF)), (XC, 0), (W, 0), (W, H), (0, H)]
# tongue on P1's top edge near the free (left) side -> slit on P3, 5 mm above P1's edge
def onedge(x, y0, off=0.0): return (x + N[0] * off, e(x, y0) + N[1] * off)
TB0, TB1, TL = 10, 40, 16
_m = (TB0 + TB1) / 2
tongue = [onedge(TB0, Y_P1), onedge(_m - 4, Y_P1, TL), onedge(_m - 1.5, Y_P1, TL + 2), onedge(_m + 1.5, Y_P1, TL + 2), onedge(_m + 4, Y_P1, TL), onedge(TB1, Y_P1)]
TL = 16
SLIT = [onedge(12, Y_P1, 6), onedge(38, Y_P1, 6)]
# ---------------- artwork per panel (front coords, printed side A) ----------------
art_P1 = (stitch(under(Y_P1, 3.5, P1x0 + 2, W - 2)) + stitch([(P1x0 + 4, e(P1x0 + 4, Y_P1) + 8), (P1x0 + 4, H - 4), (W - 4, H - 4), (W - 4, e(W, Y_P1) + 8)])
          + t(12, 186, '東海大學', 3.6, 500, CREAM, 'start') + t(12, 196, '餐旅管理學系', 7.5, 600, CREAM, 'start')
          + t(12, 204, 'THU Hospitality', 3.4, 400, CREAM, 'start') + logo(96, 192, 26))
art_P3 = (stitch(under(Y_P3, 3.5, 2, P3x1 - 2)) + f'<circle cx="16" cy="121" r="2.2" fill="{YEL}"/>'
          + t(12, 138, '今天，', 8, 600, CREAM, 'start') + t(12, 149, '謝謝您。', 8, 600, CREAM, 'start')
          + t(12, 162, '您分享的，就是我們想教給學生的款待。', 3.6, 400, CREAM, 'start')
          + t(12, 168, 'Your time is the best hospitality lesson.', 3.1, 400, CREAM, 'start')
          + t(12, 200, '東海大學餐旅管理學系　敬上', 3.4, 500, CREAM, 'start'))
art_PF = (stitch(under(Y_PF, 3.5, 2, W - 2)) + f'<rect x="10" y="113" width="100" height="94" rx="3" fill="{CREAM}"/>'
          + t(18, 126, '酬勞明細', 4.8, 700, INK, 'start') + t(102, 126, '（系辦填寫）', 3, 400, GREY, 'end')
          + ''.join(t(18, 143 + i * 15, s, 4.3, 500, INK, 'start') + f'<path d="M34,{144 + i * 15} H102" stroke="{GREY}" stroke-width="0.35"/>'
                    for i, s in enumerate(['金額', '項目', '日期', '承辦'])))
art_back = (logo(60, 150, 26) + t(60, 182, '東海大學餐旅管理學系', 4, 700, CREAM) + t(60, 189, '407224 臺中市西屯區臺灣大道四段1727號', 2.8, 400, CREAM)
            + t(60, 194.5, 'T 04-2359-0121 #37703', 2.8, 400, CREAM))
def panel(poly, art, cid, extra=''):
    return (f'<clipPath id="{cid}"><polygon points="{P(*poly)}"/></clipPath><polygon points="{P(*poly)}" fill="url(#lin)" filter="url(#sh)"/>'
            f'<g clip-path="url(#{cid})">{art}</g><polyline points="{P(poly[0], poly[1])}" stroke="#7DB6D8" stroke-width="0.45"/>{extra}')
def hand(x, y, s): return t(x, y, s, 5.4, 500, GREY, 'start', 'font-style="italic"')
NAME = hand(5, 17, '致 王大明 老師')
def tongue_vis(cid):   # the part of the tongue lying on top of P3 (between P1's edge and the slit)
    clip = [onedge(0, Y_P1, -1), onedge(60, Y_P1, -1), onedge(60, Y_P1, 6), onedge(0, Y_P1, 6)]
    return (f'<clipPath id="{cid}"><polygon points="{P(*clip)}"/></clipPath><g clip-path="url(#{cid})"><polygon points="{P(*tongue)}" fill="url(#lin)" stroke="#7DB6D8" stroke-width="0.45" filter="url(#sh)"/></g>'
            f'<polyline points="{P(*SLIT)}" stroke="{INK}" stroke-width="0.5"/>')
def view(kind, k):
    s = f'<rect width="{W}" height="{H}" fill="{CREAM}"/>' + NAME   # P2 inner face, unprinted
    if kind in ('closed', 'p1open', 'p3open'):
        s += panel(PF_poly, art_PF, f'pf{k}')
    if kind == 'p3open':
        s += f'<rect x="25" y="62" width="70" height="158" fill="none" stroke="{INK}" stroke-width="0.4" stroke-dasharray="2 1.5"/>' + t(60, 70, '鈔票直放在口袋裡', 3.4, 500, CREAM)
    if kind in ('closed', 'p1open'):
        s += panel(P3_poly, art_P3, f'p3{k}', f'<polyline points="{P(*SLIT)}" stroke="{RED if kind == "p1open" else INK}" stroke-width="{0.9 if kind == "p1open" else 0.5}"/>')
    if kind == 'closed':
        s += panel(P1_poly, art_P1, f'p1{k}') + tongue_vis(f'tg{k}')
    if kind == 'back':
        s = f'<rect width="{W}" height="{H}" fill="url(#lin)"/>' + art_back
    return s
# ---------------- flat dieline (side A) ----------------
def mapP3(pts): return [(x + 240, y) for x, y in pts]
def mapPF(pts): return [(240 - x, 440 - y) for x, y in pts]
tab_y0 = lambda x: max(e(x, Y_PF), 0) + 10
tabL = [(0, tab_y0(0)), (-8, tab_y0(0) + 6), (-8, H - 10), (0, H - 6)]
tabR = [(W, tab_y0(W)), (W + 8, tab_y0(W) + 6), (W + 8, H - 10), (W, H - 6)]
flat = ''
flat += f'<clipPath id="fP1"><polygon points="{P(*P1_poly)}"/></clipPath><polygon points="{P(*P1_poly)}" fill="url(#lin)"/><g clip-path="url(#fP1)">{art_P1}</g>'
flat += f'<polygon points="{P(*tongue)}" fill="url(#lin)"/>'
flat += f'<rect x="120" y="0" width="120" height="{H}" fill="url(#lin)"/><g transform="translate(120,0)">{art_back}</g>'
flat += f'<g transform="translate(240,0)"><clipPath id="fP3"><polygon points="{P(*P3_poly)}"/></clipPath><polygon points="{P(*P3_poly)}" fill="url(#lin)"/><g clip-path="url(#fP3)">{art_P3}</g></g>'
flat += f'<g transform="translate(240,440) scale(-1,-1)"><clipPath id="fPF"><polygon points="{P(*PF_poly)}"/></clipPath><polygon points="{P(*PF_poly)}" fill="url(#lin)"/><g clip-path="url(#fPF)">{art_PF}</g>'
flat += f'<polygon points="{P(*tabL)}" fill="url(#glue)" stroke="{INK}" stroke-width="0.35"/><polygon points="{P(*tabR)}" fill="url(#glue)" stroke="{INK}" stroke-width="0.35"/></g>'
# cut outline (one closed path, side A)
pf = mapPF(PF_poly); tl = mapPF(tabL); tr = mapPF(tabR); p3 = mapP3(P3_poly)
outline = [(120, 0), (240, 0), (240, e(0, Y_P3)), p3[1], p3[2], (240, H)] + [tl[i] for i in (3, 2, 1, 0)] + [pf[0], pf[1], pf[2]] + [tr[i] for i in (0, 1, 2, 3)] \
          + [(120, H), (P1x0, H), P1_poly[0]] + list(tongue) + [(120, e(120, Y_P1))]
cut = f'<polygon points="{P(*outline)}" fill="none" stroke="{INK}" stroke-width="0.55"/>'
folds = (f'<path d="M120,{e(120, Y_P1):.2f} V{H} M240,{e(0, Y_P3):.2f} V{H} M120,{H} H240" stroke="{RED}" stroke-width="0.55" stroke-dasharray="3 2"/>'
         + f'<path d="M{240 - 0},{440 - tab_y0(0):.2f} V{440 - (H - 6):.2f} M{240 - W},{440 - tab_y0(W):.2f} V{440 - (H - 6):.2f}" stroke="{RED}" stroke-width="0.45" stroke-dasharray="3 2"/>'
         + f'<polyline points="{P(*mapP3(SLIT))}" stroke="{RED}" stroke-width="1"/>')
flab = (t(61, -6, 'P1 正面封面', 4.6, 700) + t(180, -6, 'P2 背面（外側）', 4.6, 700) + t(299, -6, 'P3 內摺頁', 4.6, 700)
        + t(180, 372, 'PF 口袋片', 4.6, 700, CREAM) + t(180, 379, '（圖文上下顛倒印）', 3.4, 500, CREAM)
        + t(261, 85, '插舌切縫', 3.4, 700, RED, 'start') + t(4, 74, '插舌', 3.4, 700, RED, 'start'))
flat_g = flat + cut + folds + flab
# ---------------- compose sheet ----------------
FX, FY = 24, 30
sheet = DEFS + f'<g transform="translate({FX},{FY})">{flat_g}</g>'
sheet += t(FX, FY + 452, '展開圖（印刷面）：約 358 × 440 mm，單面印刷；四開紙可排一個。黑實線＝裁切，紅虛線＝摺線，紅粗線＝切縫，斜線區＝上膠。', 4.2, 400, INK, 'start')
sheet += t(FX, FY + 459, '口袋片和 P3 摺進去後印刷面朝內；P2 內側不印刷（米色），露在最上方，給承辦人手寫受贈者。', 4.2, 400, INK, 'start')
VX, VY, GAP = FX + 400, FY + 4, 18
names = [('closed', '闔起來：三道斜帶'), ('p1open', '掀開 P1（先抽出插舌）'), ('p3open', '再掀開 P3：口袋與明細'), ('back', '背面')]
notes = [['左上米色是 P2 內側，手寫名字', '三道約 31° 的斜帶：口袋片、P3、P1', '尖角插舌＝塞進口袋的布角'],
         ['P3 上是謝詞', '明細仍被 P3 蓋住', ''], ['金額欄這時才看得到', '鈔票整張藏在口袋片裡', ''], ['系名、地址、電話', '', '']]
for i, (k, title) in enumerate(names):
    x = VX + i * (W + GAP)
    sheet += f'<g transform="translate({x},{VY})">{view(k, i)}<rect width="{W}" height="{H}" fill="none" stroke="#ccc" stroke-width="0.3"/></g>'
    sheet += t(x + W / 2, VY - 8, title, 5, 700) + ''.join(t(x + W / 2, VY + H + 10 + j * 6.2, n, 3.8, 400, '#444') for j, n in enumerate(notes[i]))
TW = VX + 4 * (W + GAP); TH_ = FY + 470
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{TW*3}" height="{TH_*3}" viewBox="0 0 {TW} {TH_}"><rect width="100%" height="100%" fill="#fff"/>{sheet}</svg>'
open('pocket33_dieline.svg', 'w').write(svg)
