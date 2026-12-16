# v34: three pages only (P1 front cover | P2 back | P3 pocket), printed on both sides.
#  - P3 folds onto P2 and is glued (bottom + right tabs) -> its diagonal top edge IS the pocket mouth.
#  - P1's diagonal top edge has a hem band folded OUTWARD (its inner side, printed, shows) -> third diagonal step.
#  - A pointed tab is cut through P1's hem fold; it stays up and tucks into P3's pocket mouth (= napkin corner).
import math
src = open('pocket33.py').read(); exec(src[:src.index('# ---------------- panel outlines')])
R = 72; K_ = R / W; TH = math.atan(K_); D = (math.cos(TH), -math.sin(TH)); N = (-math.sin(TH), -math.cos(TH))
def e(x, y0): return y0 - K_ * x
Y3, Y1, HM = 55, 77, 18                      # P3 pocket mouth, P1 fold edge, hem width (perpendicular)
Y1L = Y1 + HM / math.cos(TH)                  # hem's lower edge once folded
XC = Y3 / K_
P3f = [(0, Y3), (XC, 0), (118, 0), (118, H), (0, H)]
P1f = [(2, e(2, Y1)), (W, e(W, Y1)), (W, H), (2, H)]
HEMf = [(2, e(2, Y1)), (W, e(W, Y1)), (W, e(W, Y1L)), (2, e(2, Y1L))]   # folded position, front coords
def add(p, v, k): return (p[0] + v[0] * k, p[1] + v[1] * k)
def refl(p):                                  # mirror across P1's fold line
    A = (0, Y1); px, py = p[0] - A[0], p[1] - A[1]; d = px * D[0] + py * D[1]
    return (2 * (A[0] + d * D[0]) - p[0], 2 * (A[1] + d * D[1]) - p[1])
TB0, TB1, TL = (12, e(12, Y1)), (40, e(40, Y1)), 27
MID = ((TB0[0] + TB1[0]) / 2, (TB0[1] + TB1[1]) / 2)
TAB = [TB0, add(add(TB0, N, TL - 7), D, 5), add(add(MID, N, TL), D, -2.5), add(add(MID, N, TL), D, 2.5), add(add(TB1, N, TL - 7), D, -5), TB1]
def along(a, b, k):                          # point on segment a->b whose distance from the fold line is k
    da = -((a[0] - 0) * N[0] + (a[1] - Y1) * N[1]) * -1; db = ((b[0]) * N[0] + (b[1] - Y1) * N[1])
    da = (a[0]) * N[0] + (a[1] - Y1) * N[1]; u = (k - da) / (db - da); return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
CL, CR = along(TAB[0], TAB[1], HM), along(TAB[5], TAB[4], HM)   # where the tab's sides cross the hem's far edge (flat)
NOTCH = [TB0, refl(CL), refl(CR), TB1]                              # hole left in the folded hem
# ---------------- artwork ----------------
art_P1out = (stitch([(6, e(6, Y1L) + 6), (6, H - 4), (W - 4, H - 4), (W - 4, e(W, Y1L) + 6)])
             + t(12, 186, '東海大學', 3.6, 500, CREAM, 'start') + t(12, 196, '餐旅管理學系', 7.5, 600, CREAM, 'start')
             + t(12, 204, 'THU Hospitality', 3.4, 400, CREAM, 'start') + logo(96, 192, 26))
art_P3face = (stitch(under(Y3, 3.5, 2, 116)) + f'<rect x="10" y="116" width="98" height="92" rx="3" fill="{CREAM}"/>'
              + t(18, 129, '酬勞明細', 4.8, 700, INK, 'start') + t(100, 129, '（系辦填寫）', 3, 400, GREY, 'end')
              + ''.join(t(18, 146 + i * 15, s, 4.3, 500, INK, 'start') + f'<path d="M34,{147 + i * 15} H100" stroke="{GREY}" stroke-width="0.35"/>'
                        for i, s in enumerate(['金額', '項目', '日期', '承辦'])))
def art_P1in():   # opened page coords: u = 120 - x
    return (f'<circle cx="16" cy="121" r="2.2" fill="{YEL}"/>' + t(12, 138, '今天，', 8, 600, CREAM, 'start') + t(12, 149, '謝謝您。', 8, 600, CREAM, 'start')
            + t(12, 162, '您分享的，就是我們想教給學生的款待。', 3.6, 400, CREAM, 'start')
            + t(12, 168, 'Your time is the best hospitality lesson.', 3.1, 400, CREAM, 'start')
            + t(12, 200, '東海大學餐旅管理學系　敬上', 3.4, 500, CREAM, 'start'))
TRI = [(0, 0), (XC, 0), (0, Y3)]
def hand(x, y, s): return t(x, y, s, 5.4, 500, GREY, 'start', 'font-style="italic"')
art_back = (logo(60, 150, 26) + t(60, 182, '東海大學餐旅管理學系', 4, 700, CREAM) + t(60, 189, '407224 臺中市西屯區臺灣大道四段1727號', 2.8, 400, CREAM) + t(60, 194.5, 'T 04-2359-0121 #37703', 2.8, 400, CREAM))
art_P2in = f'<rect width="{W}" height="{H}" fill="url(#lin)"/><polygon points="{P(*TRI)}" fill="{CREAM}"/>' + hand(5, 17, '致 王大明 老師')
HI = '#7DB6D8'
def poly(pts, fill='url(#lin)', sh=True, cid=None, art=''):
    f = ' filter="url(#sh)"' if sh else ''
    s = f'<polygon points="{P(*pts)}" fill="{fill}"{f}/>'
    if cid: s = f'<clipPath id="{cid}"><polygon points="{P(*pts)}"/></clipPath>' + s + f'<g clip-path="url(#{cid})">{art}</g>'
    return s
def closed(k):
    s = art_P2in + poly(P3f, cid=f'c3{k}', art='') + f'<polyline points="{P(P3f[0], P3f[1])}" stroke="{HI}" stroke-width="0.45"/>'
    s += f'<g clip-path="url(#c3{k})">{stitch(under(Y3, 3.5, 2, 116))}</g>'
    s += poly(P1f, cid=f'c1{k}', art=art_P1out)
    s += poly(HEMf, cid=f'ch{k}', art=stitch([(2, e(2, Y1L) - 3.5 / math.cos(TH)), (W, e(W, Y1L) - 3.5 / math.cos(TH))]))
    s += f'<polygon points="{P(*NOTCH)}" fill="url(#lin)" stroke="{HI}" stroke-width="0.35"/>'
    s += f'<polyline points="{P(HEMf[0], HEMf[1])}" stroke="{HI}" stroke-width="0.5"/>'
    vis = [add((0, Y3), N, 0.0), (0, Y1 + 30), (60, e(60, Y1) + 30), (60, e(60, Y3))]   # region below P3's mouth
    s += f'<clipPath id="tv{k}"><polygon points="{P((0, Y3), (60, e(60, Y3)), (60, 230), (0, 230))}"/></clipPath>'
    s += f'<g clip-path="url(#tv{k})"><polygon points="{P(*TAB)}" fill="url(#lin)" stroke="{HI}" stroke-width="0.45" filter="url(#sh)"/></g>'
    return s
def opened(k):   # body on the left (0..120), P1 inner page on the right (120..240)
    s = art_P2in + poly(P3f, cid=f'o3{k}', art=art_P3face) + f'<polyline points="{P(P3f[0], P3f[1])}" stroke="{HI}" stroke-width="0.45"/>'
    pg = [(120 + (120 - x), y) for x, y in P1f + list(reversed(TAB))]
    page = [(120 + (120 - x), y) for x, y in [P1f[0]] + TAB[::-1][::-1] + [P1f[1], P1f[2], P1f[3]]]
    page = [(240 - x, y) for x, y in [(2, e(2, Y1))] + TAB + [(W, e(W, Y1)), (W, H), (2, H)]]
    s += poly(page, cid=f'op{k}', art=f'<g transform="translate(120,0)">{art_P1in()}</g>')
    return s
back = f'<rect width="{W}" height="{H}" fill="url(#lin)"/>' + art_back
# ---------------- flat, side A (outside) and side B (inside) ----------------
def P3flat(pts): return [(x + 240, y) for x, y in pts]
HEMflat = [refl(p) for p in HEMf]                    # hem lies above the fold in the flat sheet
gB = [(240 + 2, H), (240 + 6, H + 12), (240 + 112, H + 12), (240 + 116, H)]
gR = [(358, 8), (366, 14), (366, 204), (358, 210)]
outline = ([(120, 0), (240, 0), (240, Y3)] + [P3flat([p])[0] for p in P3f[1:3]] + gR + [(358, H)] + list(reversed(gB)) + [(240, H), (120, H), (2, H), (2, e(2, Y1)),
           HEMflat[3]] + [CL, TAB[1], TAB[2], TAB[3], TAB[4], CR] + [HEMflat[2], (W, e(W, Y1)), (120, 0)])
inner_cuts = f'<polyline points="{P(TB0, CL)}" fill="none" stroke="{INK}" stroke-width="0.55"/><polyline points="{P(TB1, CR)}" fill="none" stroke="{INK}" stroke-width="0.55"/>'
FOLD = lambda pts, w=0.55: f'<polyline points="{P(*pts)}" fill="none" stroke="{RED}" stroke-width="{w}" stroke-dasharray="3 2"/>'
folds = (FOLD([(120, e(120, Y1)), (120, H)]) + FOLD([(240, Y3), (240, H)]) + FOLD([(2, e(2, Y1)), TB0]) + FOLD([TB1, (W, e(W, Y1))])
         + FOLD([(242, H), (356, H)], 0.45) + FOLD([(358, 8), (358, 210)], 0.45))
def sideA():
    s = poly(P1f + [], sh=False, cid='fa1', art=art_P1out) + poly(TAB, sh=False) + poly(HEMflat, sh=False)
    s += f'<rect x="120" y="0" width="120" height="{H}" fill="url(#lin)"/><g transform="translate(120,0)">{art_back}</g>'
    s += f'<g transform="translate(240,0)">{poly(P3f, sh=False, cid="fa3", art=art_P3face)}</g>'
    s += poly(gB, fill='url(#glue)', sh=False) + poly(gR, fill='url(#glue)', sh=False)
    return s + f'<polygon points="{P(*outline)}" fill="none" stroke="{INK}" stroke-width="0.55"/>' + inner_cuts + folds
KM = 357
def mir(pts): return [(KM - x, y) for x, y in pts]
def sideB():   # seen from the inside: x -> KM - x
    s = f'<g transform="translate({KM-120},0)">' + poly([(120 - x, y) for x, y in P1f], sh=False, cid='fb1', art=art_P1in()) + poly([(120 - x, y) for x, y in TAB], sh=False) + '</g>'
    s += f'<g transform="translate({KM-240},0)">{art_P2in}</g>'
    s += poly(mir(P3flat(P3f)), fill=CREAM, sh=False) + poly(mir(gB), fill=CREAM, sh=False) + poly(mir(gR), fill=CREAM, sh=False)
    hs = [add(HEMflat[2], N, -3.5), add(HEMflat[3], N, -3.5)]
    s += poly(mir(HEMflat), sh=False) + stitch(mir([refl(p) for p in [(2, e(2, Y1L) - 3.5 / math.cos(TH)), (W, e(W, Y1L) - 3.5 / math.cos(TH))]]))
    s += t(KM - 300, 120, 'P3 背面：黏在 P2 上', 3.6, 500, GREY, 'middle') + t(KM - 300, 127, '不印刷', 3.6, 500, GREY, 'middle')
    return s + f'<polygon points="{P(*mir(outline))}" fill="none" stroke="{INK}" stroke-width="0.55"/>' + f'<polyline points="{P(*mir([TB0, CL]))}" stroke="{INK}" stroke-width="0.55"/><polyline points="{P(*mir([TB1, CR]))}" stroke="{INK}" stroke-width="0.55"/>'
# ---------------- sheet ----------------
out = DEFS
def lab(x, y, s, size=5, w=700, a='middle'): return t(x, y, s, size, w, INK, a)
X0, Y0 = 30, 40
out += lab(X0 + 180, Y0 - 22, 'A 面（外側）', 5.4) + f'<g transform="translate({X0},{Y0})">{sideA()}</g>'
out += t(X0 + 61, Y0 + 236, 'P1 正面封面', 4, 600, INK) + t(X0 + 180, Y0 + 236, 'P2 背面', 4, 600, INK) + t(X0 + 299, Y0 + 236, 'P3 口袋（摺入黏住）', 4, 600, INK)
out += t(X0 + 20, Y0 + 30, '布角插舌', 3.4, 700, RED, 'start') + t(X0 - 10, Y0 + 52, '摺邊帶', 3.4, 700, RED, 'start')
X1 = X0 + 410
out += lab(X1 + 180, Y0 - 22, 'B 面（內側）', 5.4) + f'<g transform="translate({X1},{Y0})">{sideB()}</g>'
out += t(X1 + 299 - 238, Y0 + 236, '', 4)
out += t(X0, Y0 + 252, '展開約 383 × 237 mm（33 × 48 cm 數位紙可排）。黑實線＝裁切，紅虛線＝摺線，斜線區＝上膠。布角插舌是在摺邊帶的摺線上切出來的，摺邊帶往外摺時它會留在原位立起來。', 4, 400, INK, 'start')
VY = Y0 + 290; GAP = 22
views = [(closed('a'), W, '闔起來：三道斜帶', ['米色三角＝手寫受贈者', '斜帶：P3 口袋口、P1 摺邊、摺邊帶下緣', '布角插舌塞進口袋口']),
         (opened('b'), 240, '掀開 P1：左頁明細、右頁謝詞', ['鈔票整張在 P3 口袋裡', '闔上時明細被 P1 蓋住', '']),
         (back, W, '背面', ['系名、地址、電話', '', ''])]
x = X0
for g, w, tt, ns in views:
    out += f'<g transform="translate({x},{VY})">{g}<rect width="{w}" height="{H}" fill="none" stroke="#ccc" stroke-width="0.3"/></g>' + lab(x + w / 2, VY - 8, tt)
    out += ''.join(t(x + w / 2, VY + H + 10 + j * 6.2, n, 3.8, 400, '#444') for j, n in enumerate(ns))
    x += w + GAP + (30 if w == 240 else 0)
out += t(x + 10, VY + 30, '製作分工', 4.6, 700, INK, 'start')
for j, n in enumerate(['印刷廠：雙面印刷、刀模、', 'P3 摺入並黏好（變成口袋）、', '摺邊帶預摺。', '', '系辦：鈔票放進口袋 → 蓋上 P1', '→ 把布角插舌塞進口袋口。']):
    out += t(x + 10, VY + 40 + j * 6.5, n, 3.9, 400, '#444', 'start')
TW = max(X1 + 400, x + 140); THh = VY + H + 40
open('pocket34_dieline.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{TW*3}" height="{THh*3}" viewBox="0 0 {TW} {THh}"><rect width="100%" height="100%" fill="#fff"/>{out}</svg>')
print('flat bbox x', min(p[0] for p in outline), max(p[0] for p in outline), 'y', min(p[1] for p in outline), max(p[1] for p in outline))
print('tab tip', TAB[2], 'P3 mouth at tab x', e(TAB[2][0], Y3), 'notch', NOTCH)
