"""心形酬勞袋 v3：改成和三摺口袋同一種三摺結構（三個矩形＋一條黏貼片）。

決定（2026-12-16 晚，使用者）：
- 摺法同三摺口袋：P2 是本體，P3 摺進來用黏貼片黏成口袋，P1 當封面蓋上。
- 原本心形信封的正面圖印在第 1 面（封面），背面圖印在第 3 面（本體外側）。
- 沿用明細卡（第 5 面）、直排謝詞與落款（第 2 面）、衣櫃吊牌（剪下心後本體可掛、口袋放香包）。

結構推論：心形原本跨在正、背面之間的摺線上，所以 P1 的鉸鏈放在封面左邊（和 P2 相接），
P3 的鉸鏈在右邊。心形剪裁線（只印線，不做齒孔壓模）印在 P1 和 P2 兩層，剪下來是一整顆心；P3（面 5）另印心形與明細框兩道剪裁線。
2026-12-17 修改：P3（面 5）拉高到心形最上緣 y = 23，明細卡寬度不變、往左上移（v 8..102、y 29..178），
口袋面印兩道剪裁線：心形、U 形。先沿 U 形把整張明細葉剪掉（只剪口袋面），再闔上封面剪心形，留下左側約 6 mm、右側約 8 mm 與底部約 40 mm 的 U 形，成為裝香片的掛牌包。

座標（mm）：
- 闔起正面座標：P1 與 P2 的摺線在 x = 0，P3 的摺線在 x = 120。
- 原心形印刷檔座標：正面 0..120、背面 -117.8..0，摺線 x = 0（kb/v23/v23_V4_print.svg）。
- A 面（外側）攤平：P3 0..118（y 23..220）｜P2 118..238｜P1 238..358，黏貼片在 P2 下緣 118..236。
- B 面（內側）是 A 面左右鏡射：X_B = 358 - X_A。

輸出：網站 partials（顏色用 CSS 變數）、各面 A4 實尺 PDF、展開刀模 PDF（預設酒紅配色）。
"""
import os, re, sys, subprocess
from shapely.geometry import Polygon, LineString
from shapely.ops import unary_union

sys.path.insert(0, '/home/claude/kb/v42')
_o = sys.stdout; sys.stdout = open(os.devnull, 'w')
import card7 as V
sys.stdout = _o
SITE = '/home/claude/site/'
PART = SITE + 'src/partials/'
PDF = '/home/claude/out/heart3/'
os.makedirs(PDF, exist_ok=True)
FONT = 'Noto Sans TC, Noto Sans CJK TC, sans-serif'
CREAM, INK, GREY = '#F5F1E8', '#1D2B4A', '#595757'
CUT, FOLD, BLEED, NOTE = '#1A1A1A', '#E60012', '#00A651', '#0068B7'
Y3 = 23                       # 口袋口（P3 上緣）＝心形最上緣（2026-12-17 起；原本 51）
KR, KB = 112, 167          # 明細葉剪除區：v 2..KR、y 23..KB（右側留 9、底部留 53 的 U 形）
CUT_S = 13.5   # 2026-12-17：拿掉「致」那一列（背面已有謹致），內容整體上移，卡片變矮
CDX, CDY = -8, (Y3 + KB) / 2 - (66 + (149 - CUT_S) / 2) + 3.25   # 明細卡（原位 v16..110、y66..215，94 × 149）在剪除區內水平、垂直置中
CUTM = 2.5                    # 明細剪裁框離卡片的邊距
def P(pts): return ' '.join(f'{x:.2f},{y:.2f}' for x, y in pts)

# ---- 心形外框（簡化成約 300 點），座標同原印刷檔 ----
q = open('/home/claude/kb/v23/v23_V4_proof.svg').read()
cream = re.search(r'<path d="([^"]+)" fill="#F5F1E8"/>', q).group(1)
nums = list(map(float, re.findall(r'-?\d+\.?\d*', cream)))
heart = Polygon(list(zip(nums[0::2], nums[1::2]))).buffer(0).simplify(0.08)
HP = 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in list(heart.exterior.coords)[:-1]) + ' Z'
print('heart bounds', [round(v, 1) for v in heart.bounds], len(heart.exterior.coords), 'pts')

def t(x, y, s, size, w=400, col=INK, a='middle', extra=''):
    return f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size}" font-weight="{w}" style="fill:{col}" text-anchor="{a}" {extra}>{s}</text>'

# ---- 各面內容（顏色變數：--cz-ground 底色、--cz-line 線稿、--cz-mark 小字重點、--cz-on-ground 底上的文字） ----
G, L, M, OG = 'var(--cz-ground)', 'var(--cz-line)', 'var(--cz-mark)', 'var(--cz-on-ground)'
# 面 2：P1 內頁（打開後左頁，鉸鏈在右邊 w = 120）。心形在 w 26..120，謝詞放左側窄條與心尖下方
f2 = f'<rect x="0" y="0" width="120" height="220" style="fill:{G}"/>'
# 2026-12-17：兩頁內側的心形不印（剪下的心背面與內頁同色）；謝詞改成橫排放在心尖下方（y > 158），不會被剪掉
f2 += t(12, 180, ''.join(V.S.L1), 8.5, 700, OG, 'start', 'letter-spacing="0.9"')
f2 += f'<path d="M12,187 h12" style="stroke:{L}" stroke-width="0.8"/>'
f2 += t(12, 196, ''.join(V.S.L2), 3.6, 400, OG, 'start', 'letter-spacing="0.35"')
f2 += t(12, 208, V.S.SIGN, 3.2, 700, OG, 'start', 'letter-spacing="0.13"')
# 面 4：P2 內頁（打開後右頁，左邊 v = 0 接 P1）：不印心形，整頁底色，被面 5 蓋住
f4 = f'<rect x="0" y="0" width="120" height="220" style="fill:{G}"/>'
# 面 5：P3 口袋面（打開後疊在面 4 上，v 2..120、y 23..220）：明細卡＋心形與明細框剪裁線
V.R = 115; V.L = 21  # 表格 v13..107（寬 94）；  # 2026-12-17：表格左緣內縮 9.5 mm（左側留白減半），右緣不動，表格變寬
card, _ = V.card(pin='corner')
card = card.replace(f'fill="{V.BLUE}"', f'style="fill:{M}"') if hasattr(V, 'BLUE') else card
card = re.sub(r'(<text[^>]*?)fill="#0066A1"', rf'\1style="fill:{M}"', card)
card = card.replace(f'font-family="{V.FONT}"', f'font-family="{FONT}"')
card = re.sub(r'<circle cx="16" cy="66" r="2.0" fill="[^"]*"/>', '', card)
card = re.sub(r'<text[^>]*>致</text>', '', card)
_m = re.match(r'(<rect[^>]*?)height="149"([^>]*/>)', card); assert _m
card = _m.group(1) + f'height="{149 - CUT_S}"' + _m.group(2) + f'<g transform="translate(0,{-CUT_S})">' + card[_m.end():] + '</g>'   # 原本左上角的圓點拿掉，換成小愛心
card += f'<path d="{HP}" transform="translate({V.L + 3},70.5) scale(.03) translate(0,-90.7)" style="fill:{G}"/>'
CARD = (CX := (16 + CDX, 110 + CDX, 66 + CDY, 215 - CUT_S + CDY))
cx0, cx1, cy0, cy1 = CARD
kx0, kx1, ky0, ky1 = 8, KR, Y3, KB   # 2026-12-17：剪除區改成置中的方框（左右各留約 6～8 mm 的邊），上緣是頁面邊
_unused = None   # 整張明細葉剪掉：從左緣、上緣剪到框線，留下右側與底部的 U 形
DASH = 'stroke-dasharray="1.6 1.2" stroke-linecap="round" fill="none"'
# 剪除區做成一張「要被剪掉的紙」：奶油色整頁、實線剪裁線（兩邊是頁面邊緣，不用線）
sheet = f'<rect x="{kx0}" y="{ky0}" width="{kx1 - kx0}" height="{ky1 - ky0}" style="fill:{CREAM}"/>'
guide_line = (f'<path d="M{kx0},{ky0} V{ky1} H{kx1} V{ky0}" fill="none" style="stroke:{L}" stroke-width="0.7"/>')
tx = (cx0 + cx1) / 2
GX, GS, GB = V.L + CDX, 5.8, 208   # 靠左（對齊明細表文字左緣）、行距、最後一行基線＝左頁落款基線（y 208）
guide_txt = (t(GX, GB - 3 * GS, '三步，把這份心意帶回家', 3.2, 700, OG, 'start')
             + t(GX, GB - 2 * GS, '① 點收完畢，沿黃線剪下這頁明細，留下 U 形小口袋', 3.2, 400, OG, 'start')
             + t(GX, GB - GS, '② 闔上封面，沿心形外緣剪下，這顆心送給您', 3.2, 400, OG, 'start')
             + t(GX, GB, '③ 放進一片香片，掛上衣櫃，讓好心情陪著您', 3.2, 400, OG, 'start'))
f5 = (f'<rect x="2" y="{Y3}" width="118" height="{220 - Y3}" style="fill:{G}"/>' + sheet
      + f'<g transform="translate({CDX},{CDY})">{card}</g>' + guide_line + guide_txt)

# 第 5 面兩道剪裁的聯集（給 3D：剪下心形後，口袋面那塊要一起被剪掉）
p3box = Polygon(R(2, Y3, 120, 220)) if 'R' in globals() else Polygon([(2, Y3), (120, Y3), (120, 220), (2, 220)])
from shapely import affinity
heart_v = affinity.scale(heart, xfact=-1, yfact=1, origin=(0, 0))
cutrect = Polygon([(kx0, ky0), (kx1, ky0), (kx1, ky1), (kx0, ky1)])
hole = unary_union([heart_v.intersection(p3box), cutrect.intersection(p3box)])
def hole_path(g, mirror):
    out = []
    for gg in (g.geoms if hasattr(g, 'geoms') else [g]):
        pts = [((118 - (x - 2) if mirror else (x - 2)) * 3.7795, (y - Y3) * 3.7795) for x, y in list(gg.exterior.coords)[:-1]]
        out.append('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z')
    return ''.join(out)
HOLE_F, HOLE_B = hole_path(hole, False), hole_path(hole, True)
print('P3 hole bounds', [round(v, 1) for v in hole.bounds], '口袋剩餘高度', round(220 - ky1, 1))

# 原心形印刷圖：正面 0..120（第 1 面）、背面 -120..0（第 3 面），用 <use href="#heart-art">
USE = '<use href="#heart-art"/>'
def clip_use(cid, x0, w):
    return f'<clipPath id="{cid}"><rect x="{x0}" y="0" width="{w}" height="220"/></clipPath><g clip-path="url(#{cid})">{USE}</g>'

# ---- 網站：共用 defs（面 2、4、5 與心形） ----
defs = (f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
        f'<path id="h3-heart" d="{HP}"/><g id="h3-f2">{f2}</g><g id="h3-f4">{f4}</g><g id="h3-f5">{f5}</g></defs></svg>')
open(PART + 'heart3-defs.svg', 'w').write(defs)

# ---- 網站：訂製頁三個預覽（正面、背面、打開） ----
prev = {
  'a': f'<svg class="cz-art" viewBox="-3 -3 126 226" role="img" aria-label="心形酬勞袋正面">{clip_use("h3c-a", 0, 120)}</svg>',
  'b': f'<svg class="cz-art" viewBox="-123 -3 126 226" role="img" aria-label="心形酬勞袋背面">{clip_use("h3c-b", -120, 120)}</svg>',
  'c': ('<svg class="cz-art" viewBox="-3 -3 246 226" role="img" aria-label="心形酬勞袋打開後：謝詞與明細卡">'
        '<use href="#h3-f2"/><g transform="translate(120.6,0)"><use href="#h3-f4"/>'
        '<g filter="drop-shadow(0 0.6px 0.8px rgba(0,0,0,.35))"><use href="#h3-f5"/></g></g>'
        '<path d="M120.3,0 V220" stroke="rgba(0,0,0,.25)" stroke-width="0.6"/></svg>'),
}
for k, v in prev.items():
    open(PART + f'heart3-view-{k}.svg', 'w').write(v)

# ---- 網站：3D 檢視器的零件（同三摺口袋的 .piece 結構） ----
def face(vb, body, w, h): return f'<svg width="{w}mm" height="{h}mm" viewBox="{vb}" style="overflow:hidden">{body}</svg>'
pieces = [
  ('p2', 'left:0mm;top:0mm;width:120mm;height:220mm', face('0 0 120 220', '<use href="#h3-f4"/>', 120, 220), face('-120 0 120 220', clip_use('h3v-3', -120, 120), 120, 220)),
  ('bills', 'left:4mm;top:59mm;width:74mm;height:160mm', face('4 59 74 160', ''.join(f'<rect x="{4 + i * 1.5}" y="59" width="70" height="160" rx="1.2" fill="#8DBF9A" stroke="#5E8F6B" stroke-width="0.3"/>' for i in range(3)) + f'<text x="41" y="140" font-family="{FONT}" font-size="6" font-weight="700" fill="#3F6B4C" text-anchor="middle">NT$1000</text>', 74, 160), face('4 59 74 160', '', 74, 160)),
  ('p3', f'left:2mm;top:{Y3}mm;width:118mm;height:{220 - Y3}mm', face(f'2 {Y3} 118 {220 - Y3}', '<use href="#h3-f5"/>', 118, 220 - Y3), face(f'0 {Y3} 118 {220 - Y3}', f'<rect x="0" y="{Y3}" width="118" height="{220 - Y3}" fill="#FBFAF7"/>', 118, 220 - Y3)),
  ('flap', 'left:2mm;top:220mm;width:118mm;height:14mm;transform-origin:50% 0%', face('2 220 118 14', '<polygon points="2,220 120,220 102,234 20,234" fill="#FBFAF7" stroke="#C9C3B6" stroke-width="0.3"/>', 118, 14), face('2 220 118 14', '<polygon points="2,220 120,220 102,234 20,234" fill="#FBFAF7"/>', 118, 14)),
  ('p1', 'left:0mm;top:0mm;width:120mm;height:220mm', face('0 0 120 220', clip_use('h3v-1', 0, 120), 120, 220), face('0 0 120 220', '<use href="#h3-f2"/>', 120, 220)),
]
html = ''.join(f'<div class="piece" data-part="{n}"' + (f' data-hole-f="{HOLE_F}" data-hole-b="{HOLE_B}"' if n == 'p3' else '') + f' style="{st}"><div class="face front">{a}</div><div class="face back">{b}</div></div>' for n, st, a, b in pieces)
open(PART + 'heart3-viewer.html', 'w').write(html)

# ---- 展開刀模（A 面、B 面），網站與 PDF 共用 ----
def dim(x0, y0, x1, y1, label):
    s = f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}" stroke="#333" stroke-width="0.25"/>'
    if y0 == y1:
        return s + f'<path d="M{x0:.2f},{y0-1.6:.2f} v3.2 M{x1:.2f},{y0-1.6:.2f} v3.2" stroke="#333" stroke-width="0.25"/>' + t((x0 + x1) / 2, y0 - 1.4, label, 3.2, 600, '#333')
    cx, cy = x0 + 1.6, (y0 + y1) / 2
    return s + f'<path d="M{x0-1.6:.2f},{y0:.2f} h3.2 M{x0-1.6:.2f},{y1:.2f} h3.2" stroke="#333" stroke-width="0.25"/>' + t(cx, cy, label, 3.2, 600, '#333', extra=f'transform="rotate(90 {cx:.2f} {cy:.2f})"')
HATCH = (f'<pattern id="h3-hatch" width="2" height="2" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         f'<rect width="2" height="2" fill="#fff"/><path d="M0,0 V2" stroke="{NOTE}" stroke-width="0.35"/></pattern>')
def legend(x, y):
    return (f'<g transform="translate({x},{y})">'
            f'<path d="M0,0 h8" stroke="{CUT}" stroke-width="0.5"/>' + t(10, 1.1, '裁切線（刀模）', 3, 400, '#333', 'start')
            + f'<path d="M48,0 h8" stroke="{FOLD}" stroke-width="0.5" stroke-dasharray="2 1.5"/>' + t(58, 1.1, '摺線（壓線）', 3, 400, '#333', 'start')
            + f'<path d="M92,0 h8" stroke="{BLEED}" stroke-width="0.4"/>' + t(102, 1.1, '出血線 3 mm', 3, 400, '#333', 'start')
            + f'<path d="M134,0 h8" stroke="{FOLD}" stroke-width="0.5" stroke-dasharray="1 0.6"/>' + t(144, 1.1, '心形剪裁線（印線，非壓模）', 3, 400, '#333', 'start')
            + f'<rect x="176" y="-2" width="7" height="4" fill="url(#h3-hatch)" stroke="{NOTE}" stroke-width="0.2"/>' + t(185, 1.1, '不印墨・上膠', 3, 400, '#333', 'start') + '</g>')
def outline(polys):
    u = unary_union([Polygon(p) for p in polys])
    path = lambda g: 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in list(g.exterior.coords)[:-1]) + ' Z'
    return path(u), path(u.buffer(3, join_style=2)), u

R = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
# A 面（外側）
A3, A2, A1 = R(0, Y3, 118, 220), R(118, 0, 238, 220), R(238, 0, 358, 220)
AF = [(118, 220), (236, 220), (218, 234), (136, 234)]
cutA, bleedA, _ = outline([A3, A2, A1, AF])
sideA = (f'<path d="{outline([A3, A2, A1])[1]}" style="fill:{G}"/>'
         f'<clipPath id="h3a-21"><rect x="118" y="0" width="240" height="220"/></clipPath><g clip-path="url(#h3a-21)"><g transform="translate(238,0)">{USE}</g></g>'
         f'<g transform="translate(-2,0)"><use href="#h3-f5"/></g>'
         f'<polygon points="{P(AF)}" fill="url(#h3-hatch)"/>'
         f'<path d="{bleedA}" fill="none" stroke="{BLEED}" stroke-width="0.35"/><path d="{cutA}" fill="none" stroke="{CUT}" stroke-width="0.45"/>'
         f'<use href="#h3-heart" transform="translate(238,0)" fill="none" stroke="{FOLD}" stroke-width="0.35" stroke-dasharray="1 0.6"/>'
         + ''.join(f'<path d="M{a},{b} L{c},{d}" stroke="{FOLD}" stroke-width="0.45" stroke-dasharray="2 1.5"/>' for a, b, c, d in [(118, Y3, 118, 220), (238, 0, 238, 220), (118, 220, 236, 220)])
         + t(59, 250, '面 5　明細卡', 3.4, 700, '#333') + t(59, 256, '摺進來成為口袋，打開封面後看到', 3, 400, '#333')
         + t(178, 250, '面 3　背面', 3.4, 700, '#333') + t(178, 241, '黏貼片：不印墨、上膠', 3, 400, NOTE)
         + t(298, 250, '面 1　封面', 3.4, 700, '#333') + t(298, 256, '闔起來時最外層', 3, 400, '#333')
         + dim(0, -10, 358, -10, '358') + dim(0, -4.5, 118, -4.5, '118') + dim(118, -4.5, 238, -4.5, '120') + dim(238, -4.5, 358, -4.5, '120')
         + dim(365, 0, 365, 220, '220') + dim(372, 0, 372, 234, '234') + dim(-8, Y3, -8, 220, str(220 - Y3)) + legend(0, 268))
# B 面（內側）
B1, B2, B3 = R(0, 0, 120, 220), R(120, 0, 240, 220), R(240, Y3, 358, 220)
BF = [(122, 220), (240, 220), (222, 234), (140, 234)]
cutB, bleedB, _ = outline([B1, B2, B3, BF])
sideB = (f'<path d="{outline([B1, B2])[1]}" style="fill:{G}"/>'
         f'<use href="#h3-f2"/><g transform="translate(120,0)"><use href="#h3-f4"/></g>'
         f'<polygon points="{P(B3)}" fill="url(#h3-hatch)" opacity=".55"/><polygon points="{P(BF)}" fill="url(#h3-hatch)"/>'
         f'<path d="{bleedB}" fill="none" stroke="{BLEED}" stroke-width="0.35"/><path d="{cutB}" fill="none" stroke="{CUT}" stroke-width="0.45"/>'
         f'<use href="#h3-heart" transform="translate(120,0) scale(-1,1)" fill="none" stroke="{FOLD}" stroke-width="0.35" stroke-dasharray="1 0.6"/>'
         + ''.join(f'<path d="M{a},{b} L{c},{d}" stroke="{FOLD}" stroke-width="0.45" stroke-dasharray="2 1.5"/>' for a, b, c, d in [(120, 0, 120, 220), (240, Y3, 240, 220), (122, 220, 240, 220)])
         + t(60, 250, '面 2　謝詞', 3.4, 700, '#333') + t(60, 256, '兩頁內側不印心形；謝詞橫排在心尖下方', 3, 400, '#333')
         + t(180, 250, '面 4　內頁', 3.4, 700, '#333') + t(180, 241, '黏貼片：不印墨、上膠', 3, 400, NOTE)
         + t(299, 250, '面 6　不印墨', 3.4, 700, NOTE) + t(299, 256, '朝內貼在面 4 上，看不到', 3, 400, '#333')
         + dim(0, -10, 358, -10, '358') + dim(0, -4.5, 120, -4.5, '120') + dim(120, -4.5, 240, -4.5, '120') + dim(240, -4.5, 358, -4.5, '118')
         + dim(365, 0, 365, 220, '220') + dim(372, 0, 372, 234, '234') + legend(0, 268))
sheet = lambda cls, label, body: f'<svg class="cz-dl {cls}" viewBox="-14 -18 396 292" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
web_print = (f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{HATCH}</defs></svg>'
             + sheet('is-a', '心形酬勞袋 A 面（外側）展開刀模圖', sideA) + sheet('is-b', '心形酬勞袋 B 面（內側）展開刀模圖', sideB))
open(PART + 'custom-print-v2.svg', 'w').write(web_print)

# ---- PDF：把 CSS 變數換成預設酒紅配色，連同心形原圖一起輸出 ----
DEF = {'--cz-ground': '#7C2032', '--cz-line': '#FDDB5D', '--cz-mark': '#7C2032', '--cz-on-ground': CREAM}
art = open('/home/claude/kb/v23/v23_V4_print.svg').read()
art = re.sub(r'<g id="glue_knockout">.*?</g>', '', art, flags=re.S)
art_body = re.sub(r'^<svg[^>]*>', '', art).replace('</svg>', '').replace('id="front"', 'id="hz-front"').replace('id="back"', 'id="hz-back"').replace('url(#front)', 'url(#hz-front)').replace('url(#back)', 'url(#hz-back)')
STATIC_DEFS = f'<defs><g id="heart-art">{art_body}</g><path id="h3-heart" d="{HP}"/><g id="h3-f2">{f2}</g><g id="h3-f4">{f4}</g><g id="h3-f5">{f5}</g>{HATCH}</defs>'
def static(s):
    for k, v in DEF.items(): s = s.replace(f'var({k})', v)
    return re.sub(r'style="(fill|stroke):(#[0-9A-Fa-f]{6})"', r'\1="\2"', s)
def pdf(name, body, w=210, h=297, vb=None):
    svg = static(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}mm" height="{h}mm" viewBox="{vb or f"0 0 {w} {h}"}">{STATIC_DEFS}<rect x="-500" y="-500" width="2000" height="2000" fill="#fff"/>{body}</svg>')
    svg = svg.replace('<use href=', '<use xlink:href=')
    p = PDF + name + '.svg'; open(p, 'w').write(svg)
    subprocess.run(['rsvg-convert', '-f', 'pdf', '-o', PDF + name + '.pdf', p], check=True)
    subprocess.run(['rsvg-convert', '-d', '40', '-p', '40', '-o', PDF + name + '.png', p], check=True)

# 各面 A4（1:1）
bar = ''.join(f'<path d="M{55 + i * 10},276 v{4 if i % 5 == 0 else 2.5}" stroke="#222" stroke-width="0.25"/>' for i in range(11))
def a4(n, name, poly, inner, w, desc):
    ox, oy = 45, 38
    body = (f'<g transform="translate({ox},{oy})"><clipPath id="k"><polygon points="{P(poly)}"/></clipPath><g clip-path="url(#k)">{inner}</g>'
            f'<polygon points="{P(poly)}" fill="none" stroke="#222" stroke-width="0.2"/></g>'
            + t(105, 20, f'東海餐旅酬勞袋（心形三摺）　第 {n} 面（{name}）實際尺寸', 4.2, 400, '#222')
            + t(105, 26, f'整面 {w} × {220 - (Y3 if n in "56" else 0)} mm　{desc}', 3, 400, GREY)
            + t(105, 31, '列印時請選「實際大小 100%」，勿選「符合頁面」', 3, 400, GREY)
            + f'<path d="M55,276 H155" stroke="#222" stroke-width="0.25"/>{bar}' + t(55, 288, '0', 2.6, 400, '#222') + t(105, 288, '50', 2.6, 400, '#222')
            + t(160, 288, '100 mm（量尺，應剛好 10 cm）', 2.6, 400, '#222', 'start'))
    pdf(f'東海餐旅心形信封 第{n}面{name} A4實際尺寸', body)
a4('1', '封面', R(0, 0, 120, 220), USE, 120, '原心形信封的正面圖；心形剪裁線印在第 1、3 面')
a4('2', '謝詞', R(0, 0, 120, 220), '<use href="#h3-f2"/>', 120, '掀開封面後的左頁')
a4('3', '背面', R(0, 0, 120, 220), f'<g transform="translate(120,0)">{USE}</g>', 120, '原心形信封的背面圖')
a4('4', '內頁', R(0, 0, 120, 220), '<use href="#h3-f4"/>', 120, '口袋後方，口袋口上方露出')
a4('5', '明細卡', R(0, Y3, 118, 220), '<g transform="translate(-2,0)"><use href="#h3-f5"/></g>', 118, '口袋正面，打開封面後看到')
a4('6', '口袋背面', R(0, Y3, 118, 220), '', 118, '不印墨：朝內貼在第 4 面上')
# 展開刀模（A3 橫式 1:1）
for side, body in (('A面外側', sideA), ('B面內側', sideB)):
    pdf(f"東海餐旅心形信封 展開刀模 {side} A3實際尺寸", f"<g transform=\"translate(16,26)\">{body}</g>"
        + t(18, 7, f'東海餐旅酬勞袋（心形三摺）展開刀模　{side}　A3 橫式 1:1，單位 mm', 4, 700, '#222', 'start'), 420, 297)
print('done', sorted(os.listdir(PDF))[:4])
