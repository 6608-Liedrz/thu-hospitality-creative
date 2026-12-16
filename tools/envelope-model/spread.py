"""Face 2 rethink: render the opened spread (face 4 + face 5 on the left, face 2 on the right)
with four layout directions, and check every text box against cut edges and the spine."""
import math, os, sys
os.chdir('/home/claude/sim34')
ns = {}
_out = sys.stdout; sys.stdout = open(os.devnull, 'w')
exec(compile(open('build40.py').read(), 'b40', 'exec'), ns)
sys.stdout = _out

DEFS, P3f, art_P3face, art_P2in = ns['DEFS'], ns['P3f'], ns['art_P3face'], ns['art_P2in']
CREAM, YEL, BLUE = '#F5F1E8', '#FDDB5D', '#0066A1'
SERIF = 'Noto Serif CJK TC'; SANS = 'Noto Sans CJK TC'
K = 0.6; COS = math.cos(math.atan(K))
top = lambda u: 1 + K * u                     # face-2 top edge, u = distance from the spine
PAGE = [(0, top(0)), (118, top(118)), (118, 220), (0, 220)]
P = lambda pts: ' '.join(f'{x:.2f},{y:.2f}' for x, y in pts)
CARD_TOP, CARD_BOT = ns['CY0'], ns['CY1']        # 66, 215 on face 5 -> shared horizon
VERT = {'，': '︐', '。': '︒', '、': '︑'}

boxes = []                                     # (label, u0, y0, u1, y1) for the margin check
def t(u, y, s, size, w=400, fam=SANS, a='start', col=CREAM, track=0.0, label=None):
    n = len(s); wdt = n * size * (1 + track)
    u0 = u if a == 'start' else u - wdt if a == 'end' else u - wdt / 2
    boxes.append((label or s, u0, y - 0.88 * size, u0 + wdt, y + 0.12 * size))
    ls = f' letter-spacing="{size*track:.2f}"' if track else ''
    return (f'<text x="{u:.2f}" y="{y:.2f}" font-family="{fam}" font-size="{size}" font-weight="{w}" '
            f'fill="{col}" text-anchor="{a}"{ls}>{s}</text>')
def vt(u, ytop, s, size, w=400, fam=SERIF, gap=1.15, col=CREAM, bottom=None):
    """vertical column centred on u; ytop = top of first glyph cell (or give bottom)."""
    s = ''.join(VERT.get(c, c) for c in s); step = size * gap
    if bottom is not None: ytop = bottom - len(s) * step + (step - size)
    boxes.append((s, u - size / 2, ytop, u + size / 2, ytop + len(s) * step - (step - size)))
    return ''.join(f'<text x="{u:.2f}" y="{ytop + i*step + 0.88*size:.2f}" font-family="{fam}" font-size="{size}" '
                   f'font-weight="{w}" fill="{col}" text-anchor="middle">{c}</text>' for i, c in enumerate(s))

L1, L1a, L1b = '承蒙您的指導', '承蒙', '您的指導'
L2, L2a, L2b = '謹致微意，敬請笑納。', '謹致微意，', '敬請笑納。'
SIGN, SIGN_ORG, SIGN_END = '東海大學餐旅管理學系　敬上', '東海大學餐旅管理學系', '敬上'

def A():   # horizontal, two-line serif headline; top aligned to the card top, signature to the card foot
    y1 = CARD_TOP + 9.5 * 0.88
    return (t(14, y1, L1a, 9.5, 700, SERIF) + t(14, y1 + 12.5, L1b, 9.5, 700, SERIF)
            + f'<path d="M14,{y1+20:.1f} H26" stroke="{YEL}" stroke-width="0.8"/>'
            + t(14, y1 + 29, L2, 3.9, 400, SANS, track=0.08)
            + t(14, CARD_BOT - 4, SIGN, 3.4, 500, SANS, track=0.04))

def B():   # stepped: horizontal lines whose right ends follow the diagonal (glyphs stay upright)
    off = 13 / COS                     # 13 mm perpendicular from the cut edge
    end = lambda y: (y - 1 - off) / K  # right end allowed at baseline y
    s = ''; y = 42
    for txt, size, w, fam, lead in [(L1a, 9.5, 700, SERIF, 12.5), (L1b, 9.5, 700, SERIF, 14),
                                     (L2a, 3.9, 400, SANS, 6.2), (L2b, 3.9, 400, SANS, 0)]:
        s += t(end(y - 0.88 * size), y, txt, size, w, fam, 'end'); y += lead
    return s + t(14, CARD_BOT - 4, SIGN, 3.4, 500, SANS, track=0.04)

def C():   # vertical, clustered by the spine, read right->left so the eye ends at the card
    return (vt(40, CARD_TOP, L1, 9, 700, SERIF, 1.12)
            + f'<path d="M40,{CARD_TOP + 6*9*1.12 + 4:.1f} v9" stroke="{YEL}" stroke-width="0.8"/>'
            + vt(27, CARD_TOP + 1, L2, 4.1, 400, SERIF, 1.32)
            + vt(15, 0, SIGN, 3.4, 500, SANS, 1.18, bottom=CARD_BOT - 4))

def D():   # vertical headline + body, horizontal signature sitting on the card's bottom line
    return (vt(40, CARD_TOP, L1, 9, 700, SERIF, 1.12)
            + f'<path d="M40,{CARD_TOP + 6*9*1.12 + 4:.1f} v9" stroke="{YEL}" stroke-width="0.8"/>'
            + vt(27, CARD_TOP + 1, L2, 4.1, 400, SERIF, 1.32)
            + t(14, CARD_BOT - 4, SIGN, 3.4, 500, SANS, track=0.04))

def check(name):
    bad = []
    for lab, u0, y0, u1, y1 in boxes:
        for u, y in [(u0, y0), (u1, y0)]:
            d = (y - top(u)) * COS             # perpendicular distance to the diagonal cut
            if d < 6: bad.append(f'{lab[:6]} 離斜邊 {d:.1f}mm')
        if u0 < 8: bad.append(f'{lab[:6]} 離摺線 {u0:.1f}mm')
        if u1 > 118 - 6: bad.append(f'{lab[:6]} 離外緣 {118-u1:.1f}mm')
        if y1 > 220 - 6: bad.append(f'{lab[:6]} 離底邊 {220-y1:.1f}mm')
    print(name, 'OK' if not bad else bad)

def spread(art, ox, oy, title, notes):
    s = f'<g transform="translate({ox},{oy})">'
    s += f'<svg x="0" y="0" width="120" height="220" viewBox="0 0 120 220" overflow="hidden">{art_P2in}</svg>'
    s += (f'<clipPath id="p3{ox}{oy}"><polygon points="{P(P3f)}"/></clipPath>'
          f'<polygon points="{P(P3f)}" fill="url(#lin)"/><g clip-path="url(#p3{ox}{oy})">{art_P3face}</g>')
    s += (f'<g transform="translate(120.6,0)"><clipPath id="f2{ox}{oy}"><polygon points="{P(PAGE)}"/></clipPath>'
          f'<polygon points="{P(PAGE)}" fill="url(#lin)"/><g clip-path="url(#f2{ox}{oy})">{art}</g></g>')
    s += f'<path d="M{120.3},0 V220" stroke="#00000033" stroke-width="0.6"/>'
    s += f'<text x="0" y="-8" font-family="{SANS}" font-size="7" font-weight="700" fill="#1D2B4A">{title}</text>'
    s += ''.join(f'<text x="0" y="{231 + i*6.2}" font-family="{SANS}" font-size="4" fill="#444">{n}</text>'
                 for i, n in enumerate(notes))
    return s + '</g>'

dirs = [('A　橫排兩行', A, ['大字分兩行，上緣對齊明細卡頂', '落款與明細卡底邊同一高度']),
        ('B　階梯對斜邊', B, ['每行的尾端順著斜邊退一格', '字不轉向，斜邊感留在排列裡']),
        ('C　直排靠摺線', C, ['由右往左讀，讀完正好接到明細卡', '三行都在摺線旁，外側留一大片藍']),
        ('D　直排＋橫排落款', D, ['大字與謝詞直排', '落款橫排，和明細卡底邊同一條線'])]
body = ''
for i, (title, fn, notes) in enumerate(dirs):
    boxes.clear(); art = fn(); check(title)
    body += spread(art, 14 + (i % 2) * 266, 24 + (i // 2) * 290, title, notes)
W, H = 532, 600
os.makedirs('/home/claude/kb/v42', exist_ok=True)
open('/home/claude/kb/v42/spread.svg', 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*4}" height="{H*4}" viewBox="0 0 {W} {H}">{DEFS}'
    f'<rect width="100%" height="100%" fill="#ECEAE4"/>{body}</svg>')
