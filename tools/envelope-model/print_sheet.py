"""訂製配色頁的「送印規格」展開圖：兩款酬勞袋的刀模、出血、摺線與尺寸，顏色用 CSS 變數，跟著使用者的配色變。

輸出：src/partials/custom-print-v1.svg（三摺口袋 A 面與 B 面）、src/partials/custom-print-v2.svg（心形）
版面來源：kb/v42/card7.py（v46 各面）、kb/v23/v23_V4_proof.svg（心形印刷檔與刀模層）。
座標單位 mm。三摺口袋 A 面（外側）由左到右：P1 封面｜P2 背面｜P3 明細卡；B 面是 A 面左右鏡射。
和其他存檔腳本一樣，路徑是當時工作環境的絕對路徑。
"""
import os, re, sys
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

sys.path.insert(0, '/home/claude/kb/v42')
_o = sys.stdout; sys.stdout = open(os.devnull, 'w')
import card7 as V
sys.stdout = _o
ns, S = V.ns, V.S
OUT = '/home/claude/site/src/partials/'
FONT = 'Noto Sans TC, Noto Sans CJK TC, sans-serif'
CUT, FOLD, BLEED, NOTE = '#1A1A1A', '#E60012', '#00A651', '#0068B7'

def P(pts): return ' '.join(f'{x:.2f},{y:.2f}' for x, y in pts)
def path(poly): return 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in list(poly.exterior.coords)[:-1]) + ' Z'
def t(x, y, s, size=3.4, w=400, col='#333', a='middle', extra=''):
    return f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{a}" {extra}>{s}</text>'
def dim(x0, y0, x1, y1, label, side='top'):
    """尺寸線：兩端短擋線＋中間標字。"""
    s = f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}" stroke="#333" stroke-width="0.25"/>'
    if y0 == y1:
        s += f'<path d="M{x0:.2f},{y0-1.6:.2f} v3.2 M{x1:.2f},{y0-1.6:.2f} v3.2" stroke="#333" stroke-width="0.25"/>'
        s += t((x0 + x1) / 2, y0 - 1.4, label, 3.2, 600)
    else:
        s += f'<path d="M{x0-1.6:.2f},{y0:.2f} h3.2 M{x0-1.6:.2f},{y1:.2f} h3.2" stroke="#333" stroke-width="0.25"/>'
        cx, cy = x0 + 1.6, (y0 + y1) / 2
        s += t(cx, cy, label, 3.2, 600, extra=f'transform="rotate(90 {cx:.2f} {cy:.2f})"')
    return s

def recolor(s, suffix):
    """把 v46 的固定色換成訂製頁的 CSS 變數（與 custom-v1-*.svg 同一套規則）。"""
    s = s.replace('id="lin"', f'id="lin-{suffix}"').replace('url(#lin)', f'url(#lin-{suffix})')
    s = s.replace('<rect width="1.2" height="1.2" fill="#0066A1"/>', '<rect width="1.2" height="1.2" style="fill:var(--cz-body)"/>')
    s = s.replace('stroke="#2A80B3"', 'style="stroke:var(--cz-grid)"')
    s = re.sub(r'(<text[^>]*?)fill="#0066A1"', r'\1style="fill:var(--cz-accent)"', s)
    s = re.sub(r'(<rect x="16" y="66" width="94" height="149") fill="#F5F1E8"', r'\1 style="fill:var(--cz-card)"', s)
    s = re.sub(r'(<text[^>]*?)fill="#F5F1E8"', r'\1style="fill:var(--cz-on-body)"', s)
    s = s.replace('stroke="#F5F1E8"', 'style="stroke:var(--cz-on-body)"')
    return s.replace("font-family=\"Noto Sans CJK TC\"", f'font-family="{FONT}"')

HATCH = lambda i: (f'<pattern id="{i}" width="2" height="2" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                   f'<rect width="2" height="2" fill="#fff"/><path d="M0,0 V2" stroke="{NOTE}" stroke-width="0.35"/></pattern>')
LEGEND = lambda x, y: (f'<g transform="translate({x},{y})">'
                       f'<path d="M0,0 h8" stroke="{CUT}" stroke-width="0.5"/>' + t(10, 1.1, '裁切線（刀模）', 3, a='start')
                       + f'<path d="M48,0 h8" stroke="{FOLD}" stroke-width="0.5" stroke-dasharray="2 1.5"/>' + t(58, 1.1, '摺線（壓線）', 3, a='start')
                       + f'<path d="M92,0 h8" stroke="{BLEED}" stroke-width="0.4"/>' + t(102, 1.1, '出血線 3 mm', 3, a='start')
                       + f'<rect x="134" y="-2" width="7" height="4" fill="url(#hatch-lg)" stroke="{NOTE}" stroke-width="0.2"/>' + t(143, 1.1, '不印墨・上膠', 3, a='start')
                       + '</g>')

# ---------------- 版本一：三摺口袋 ----------------
P1, P3, PAGE = ns['P1f'], ns['P3f'], S.PAGE
f5, yb = V.card(pin='corner')
FACE1, FACE3, FACE5, FACE2, FACE4 = V.face1(), V.face3(), V.stitch + f5, V.face2(yb), ns['art_P2in']

def side(name, panels, flap, printed, folds, labels, dims):
    """panels: [(polygon, art, dx)]；printed: 要印底色、需要出血的面板。"""
    sheet = unary_union([Polygon(p) for p, _, _ in panels] + [Polygon(flap)])
    bleed = unary_union([Polygon(p) for p, _, _ in printed]).buffer(3, join_style=2)
    s = f'<path d="{path(bleed)}" fill="url(#lin-{name})"/>'                     # 滿版底色延伸到出血
    for i, (poly, art, dx) in enumerate(panels):
        cid = f'pc-{name}-{i}'
        if art is None:                                                           # 不印墨的面板
            s += f'<polygon points="{P(poly)}" fill="#fff"/><polygon points="{P(poly)}" fill="url(#hatch-{name})" opacity=".55"/>'
            continue
        s += (f'<clipPath id="{cid}"><polygon points="{P(poly)}"/></clipPath>'
              f'<polygon points="{P(poly)}" fill="url(#lin-{name})"/>'
              f'<g clip-path="url(#{cid})"><g transform="translate({dx},0)">{art}</g></g>')
    s += f'<polygon points="{P(flap)}" fill="#fff"/><polygon points="{P(flap)}" fill="url(#hatch-{name})"/>'
    s += f'<path d="{path(sheet.buffer(3, join_style=2))}" fill="none" stroke="{BLEED}" stroke-width="0.35"/>'
    s += f'<path d="{path(sheet)}" fill="none" stroke="{CUT}" stroke-width="0.45"/>'
    s += ''.join(f'<path d="M{a[0]},{a[1]} L{b[0]},{b[1]}" stroke="{FOLD}" stroke-width="0.45" stroke-dasharray="2 1.5"/>' for a, b in folds)
    s += ''.join(t(x, y, txt, 3.4, 700 if i == 0 else 400, NOTE if '不印' in txt or '上膠' in txt else '#333') for x, y, txt, i in labels)
    s += ''.join(dim(*d) for d in dims)
    return s, sheet.bounds

def mirror(pts, k=358): return [(k - x, y) for x, y in pts]
P3A = [(x + 240, y) for x, y in P3]
FLAP_A = [(240, 220), (122, 220), (140, 234), (222, 234)]
A, bA = side('a',
    [(P1, FACE1, 0), ([(120, 0), (240, 0), (240, 220), (120, 220)], FACE3, 120), (P3A, FACE5, 240)],
    FLAP_A, [(P1, 0, 0), ([(120, 0), (240, 0), (240, 220), (120, 220)], 0, 0), (P3A, 0, 0)],
    [((120, 1), (120, 220)), ((240, 51), (240, 220)), ((122, 220), (240, 220))],
    [(61, 250, '面 1　封面', 0), (180, 250, '面 3　背面', 0), (299, 250, '面 5　明細卡', 0),
     (61, 256, '闔起後在最外層', 1), (180, 241, '黏貼片：不印墨、上膠', 1), (299, 256, '摺進口袋後朝上', 1)],
    [(2, -10, 358, -10, '356'), (2, -4.5, 120, -4.5, '118'), (120, -4.5, 240, -4.5, '120'), (240, -4.5, 358, -4.5, '118'),
     (365, 0, 365, 220, '220'), (372, 0, 372, 234, '234')])
P3B, P2B, P1B = mirror(P3A), [(118, 0), (238, 0), (238, 220), (118, 220)], [(x + 238, y) for x, y in PAGE]
B, bB = side('b',
    [(P3B, None, 0), (P2B, FACE4, 118), (P1B, FACE2, 238)],
    mirror(FLAP_A), [(P2B, 0, 0), (P1B, 0, 0)],
    [((238, 1), (238, 220)), ((118, 51), (118, 220)), ((118, 220), (236, 220))],
    [(59, 250, '面 6　不印墨', 0), (178, 250, '面 4　內頁', 0), (297, 250, '面 2　謝詞', 0),
     (59, 256, '背面朝內，貼在面 4 上', 1), (178, 241, '黏貼片：不印墨、上膠', 1), (297, 256, '掀開封面後看到', 1)],
    [(0, -10, 356, -10, '356'), (0, -4.5, 118, -4.5, '118'), (118, -4.5, 238, -4.5, '120'), (238, -4.5, 356, -4.5, '118'),
     (363, 0, 363, 220, '220'), (370, 0, 370, 234, '234')])
print('v1 A bounds', bA, 'B bounds', bB)

def sheet_svg(cls, label, body, vb, defs=''):
    return (f'<svg class="cz-dl {cls}" viewBox="{vb}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">'
            f'<defs>{defs}</defs>{body}</svg>')
lin = lambda n: recolor(ns['DEFS'].split('<pattern id="glue"')[0].replace('<defs>', ''), n)   # 只取細格紋 pattern
v1 = (sheet_svg('is-a', '三摺口袋 A 面（外側）展開刀模圖', recolor(A, 'a') + LEGEND(2, 268),
                '-8 -18 392 292', lin('a') + HATCH('hatch-a') + HATCH('hatch-lg'))
      + sheet_svg('is-b', '三摺口袋 B 面（內側）展開刀模圖', recolor(B, 'b') + LEGEND(0, 268),
                  '-10 -18 392 292', lin('b') + HATCH('hatch-b')))
v1 = v1.replace('url(#tk1)', 'url(#tk1)')   # face1 內的 clip id 已在 card7 內唯一
open(OUT + 'custom-print-v1.svg', 'w').write(v1)

# ---------------- 版本二：心形（中式 12K 側糊） ----------------
q = open('/home/claude/kb/v23/v23_V4_proof.svg').read()
layer = q[q.index('<g id="glue_knockout">'):q.rindex('</svg>')]
layer = re.sub(r'<text x="0" y="163.4"[^>]*>[^<]*</text>', '', layer)
layer = layer.replace('font-family="Noto Sans CJK TC"', f'font-family="{FONT}"').replace('id="glue_knockout"', 'class="ko"').replace('id="01_dieline_刀模"', 'class="dl"')
dims2 = (dim(-117.8, -30, 140, -30, '257.8') + dim(-117.8, -25, 0, -25, '117.8') + dim(0, -25, 120, -25, '120') + dim(120, -25, 140, -25, '20')
         + dim(158, -20, 158, 240, '260') + dim(151, -20, 151, 0, '20') + dim(151, 0, 151, 220, '220') + dim(151, 220, 151, 240, '20')
         + t(-59, 252, '背面', 3.4, 700) + t(60, 252, '正面', 3.4, 700) + t(131, 252, '黏貼條', 3.4, 700)
         + t(60, 258, '封口蓋與底蓋連在正面，各 20 mm', 3, 400))
legend2 = LEGEND(-117.8, 268) + (f'<path d="M-117.8,276 h8" stroke="{FOLD}" stroke-width="0.5" stroke-dasharray="1 0.6"/>' + t(-107.8, 277.1, '心形齒孔易撕線（穿過正背兩層，摺線那段不打孔）', 3, a='start'))
v2 = (f'<svg class="cz-dl" viewBox="-132 -40 304 322" role="img" aria-label="心形酬勞袋展開刀模圖" xmlns="http://www.w3.org/2000/svg">'
      f'<defs>{HATCH("hatch-lg")}</defs><use href="#heart-art"/>{layer}{dims2}{legend2}</svg>')
# 12/16 起心形改為三摺結構，custom-print-v2.svg 改由 heart3.py 產生，這裡不再覆寫
# open(OUT + 'custom-print-v2.svg', 'w').write(v2)
print('v2', len(v2))

# ---------------- 闔起來的正面（三層疊起：P2 內頁、P3 口袋、P1 封面），viewBox 剛好 120 × 220 ----------------
def closed_front(suffix):
    d = ns['DEFS'].replace('id="lin"', f'id="lin-{suffix}"').replace('id="glue"', f'id="glue-{suffix}"').replace('id="sh"', f'id="sh-{suffix}"')
    s = (f'<svg x="0" y="0" width="120" height="220" viewBox="0 0 120 220" overflow="hidden">{FACE4}</svg>'.replace('url(#lin)', f'url(#lin-{suffix})')
         + f'<clipPath id="c3-{suffix}"><polygon points="{P(P3)}"/></clipPath><polygon points="{P(P3)}" fill="url(#lin)" filter="url(#sh)"/>'
         + f'<g clip-path="url(#c3-{suffix})">{FACE5}</g>'
         + f'<clipPath id="c1-{suffix}"><polygon points="{P(P1)}"/></clipPath><polygon points="{P(P1)}" fill="url(#lin)" filter="url(#sh)"/>'
         + f'<g clip-path="url(#c1-{suffix})">{FACE1}</g>')
    s = s.replace('url(#lin)', f'url(#lin-{suffix})').replace('url(#sh)', f'url(#sh-{suffix})')
    return d, s
d, s = closed_front('cf')
open(OUT + 'envelope-closed-front.svg', 'w').write(f'<svg class="env-thumb" viewBox="0 0 120 220" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">{d}{s}</svg>')
d, s = closed_front('czf')
art = recolor(f'<svg xmlns="http://www.w3.org/2000/svg" class="cz-art" role="img" aria-label="三摺口袋酬勞袋正面" viewBox="-3 -3 126 226">{d}{s}</svg>', 'czf')
open(OUT + 'custom-v1-front.svg', 'w').write(art)
print('closed front written')
