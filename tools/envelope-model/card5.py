"""Face 5 rethink, paired with face 2 direction D. Renders three opened spreads:
v40 card (current) | E1 single-column, grouped | E2 two-column folio (應付 / 扣除)."""
import sys, os
sys.path.insert(0, '/home/claude/kb/v42')
_o = sys.stdout; sys.stdout = open(os.devnull, 'w')
import spread as S                       # geometry, face-2 helpers, v40 art
sys.stdout = _o
ns = S.ns
CREAM, INK, GREY, BLUE, YEL = S.CREAM, '#1D2B4A', '#595757', '#0066A1', S.YEL
DOT, HW = '#9C978D', '#2B4C7E'
SANS, SERIF = S.SANS, S.SERIF
CX0, CX1, CY0, CY1 = 16, 110, 66, 215
L, R = 23, 103                            # card text block
stitch = ns['stitch'](ns['under'](51, 3.5, 2, 116))
CARD = f'<rect x="{CX0}" y="{CY0}" width="{CX1-CX0}" height="{CY1-CY0}" rx="3" fill="{CREAM}"/>'

def t(x, y, s, size, w=400, col=INK, a='start', extra=''):
    return (f'<text x="{x:.2f}" y="{y:.2f}" font-family="{SANS}" font-size="{size}" font-weight="{w}" '
            f'fill="{col}" text-anchor="{a}" {extra}>{s}</text>')
def hw(x, y, s, size=4.0, a='start'): return t(x, y, s, size, 500, HW, a, 'font-style="italic"')
def ln(x0, x1, y, col='#B9B4AA', w=0.28): return f'<path d="M{x0:.2f},{y:.2f} H{x1:.2f}" stroke="{col}" stroke-width="{w}"/>'
def vln(x, y0, y1, col='#D9D4CA', w=0.25): return f'<path d="M{x:.2f},{y0:.2f} V{y1:.2f}" stroke="{col}" stroke-width="{w}"/>'
def dots(x0, x1, y): return (f'<path d="M{x0:.2f},{y:.2f} H{x1:.2f}" stroke="{DOT}" stroke-width="0.55" '
                             f'stroke-linecap="round" stroke-dasharray="0 1.45"/>') if x1 > x0 + 1 else ''
tw = lambda s, size: len(s) * size

def header():
    """致 / 日期 / 承辦, then a strong rule. Returns (svg, y of the rule)."""
    DSEG = [(L + 9, L + 19), (L + 23, L + 30), (L + 34, L + 41)]
    s = t(L, CY0 + 13, '致', 5, 600) + ln(L + 8, R, CY0 + 13.6) + hw(L + 10, CY0 + 12.4, '王大明 老師', 4.6)
    s += t(L, CY0 + 22.5, '日期', 3.1, 500, GREY) + ''.join(ln(a, b, CY0 + 23.1) for a, b in DSEG)
    s += ''.join(t((DSEG[i][1] + DSEG[i + 1][0]) / 2, CY0 + 22.5, '/', 3.4, 400, GREY, 'middle') for i in range(2))
    s += ''.join(hw((a + b) / 2, CY0 + 22, v, 3.8, 'middle') for (a, b), v in zip(DSEG, ['115', '12', '17']))
    s += t(L + 46, CY0 + 22.5, '承辦', 3.1, 500, GREY) + ln(L + 54.5, R, CY0 + 23.1) + hw(L + 57, CY0 + 22, '王小美', 3.8)
    return s + ln(L, R, CY0 + 27.2, INK, 0.6), CY0 + 27.2

# sample: a 24,000 lecture fee is above the 20,000 withholding line, so both deductions show
SAMPLE = {'講座鐘點費': '24,000', '交通費': '1,200'}

def E1():
    """single column, grouped by meaning with space instead of labels; totals renamed."""
    s, y0 = header(); RH = 7.0; y = y0 + 3
    rows = ([(n, 'item') for n in ['出席費', '審查費', '評稿費', '稿費', '講座鐘點費']] + [('gap', 2.5)]
            + [(n, 'item') for n in ['膳雜費', '交通費']] + [('', 'item'), ('應付合計', 'sum', '25,200'), ('gap', 2.5),
            ('代扣所得稅', 'rate', '2,400', '10'), ('健保補充保費', 'rate', '506', '2.11'), ('', 'item'),
            ('扣除合計', 'sum', '2,906')])
    for r in rows:
        if r[0] == 'gap': y += r[1]; continue
        lab, kind = r[0], r[1]; base = y + 5.0
        if kind == 'sum': s += ln(L, R, y + 0.6, INK, 0.4)
        s += t(L, base, lab, 3.1, 600 if kind == 'sum' else 400, INK if kind == 'sum' else GREY)
        x = L + tw(lab, 3.1) + (2 if lab else 0)
        if kind == 'rate':
            s += ln(x, x + 9, base + 0.5) + hw(x + 4.5, base - 0.4, r[3], 3.4, 'middle') + t(x + 10, base, '%', 3.1, 400, GREY); x += 14
        val = SAMPLE.get(lab) or (r[2] if len(r) > 2 else '')
        if val: s += hw(R - 5.5, base - 0.6, val, 3.8, 'end')
        s += dots(x, R - 5, base) + t(R, base, '元', 2.9, 400, GREY, 'end'); y += RH
    s += ln(L, R, y + 1.2, INK, 0.4) + ln(L, R, y + 2.1, INK, 0.4)
    yb = y + 10.5
    s += (t(L, yb, '實發金額', 4.2, 700, BLUE) + t(L + 20, yb, '新臺幣', 3.2, 500) + dots(L + 31, R - 9, yb + 0.4)
          + hw(R - 10, yb - 0.5, '22,294', 5.4, 'end') + t(R, yb, '元整', 3.2, 500, INK, 'end'))
    return s, yb

def E2():
    """two-column folio: amounts in 應付 or 扣除, one 合計 row carries both totals."""
    s, y0 = header()
    C1, C2 = 79, 103                      # right edges of the 應付 / 扣除 columns
    B1, B2 = 57, 81                       # left edges
    yh = y0 + 5.6
    s += (t(L, yh, '項目', 2.7, 500, GREY) + t(C1, yh, '應付', 2.7, 500, GREY, 'end') + t(C2, yh, '扣除', 2.7, 500, GREY, 'end')
          + ln(L, R, yh + 1.8, '#CFCABF', 0.3))
    RH = 7.5; y = yh + 2.2; top_rows = y
    rows = ([(n, 1) for n in ['出席費', '審查費', '評稿費', '稿費', '講座鐘點費']] + [('gap', 2.5)]
            + [(n, 1) for n in ['膳雜費', '交通費']] + [('', 1), ('gap', 2.5),
            ('代扣所得稅', 2, '2,400', '10'), ('健保補充保費', 2, '506', '2.11'), ('', 2)])
    for r in rows:
        if r[0] == 'gap': y += r[1]; continue
        lab, col = r[0], r[1]; base = y + 5.2
        s += t(L, base, lab, 3.1, 400, GREY)
        x = L + tw(lab, 3.1) + (2 if lab else 0)
        if len(r) > 3:
            s += ln(x, x + 9, base + 0.5) + hw(x + 4.5, base - 0.4, r[3], 3.4, 'middle') + t(x + 10, base, '%', 3.1, 400, GREY); x += 14
        end = C1 if col == 1 else C2
        s += dots(x, end, base)
        val = SAMPLE.get(lab) or (r[2] if len(r) > 2 else '')
        if val: s += hw(end - 1, base - 0.6, val, 3.8, 'end')
        y += RH
    s += vln(B1 - 0.5, top_rows, y + 8.5) + vln(B2 - 0.5, top_rows, y + 8.5)
    s += ln(L, R, y + 0.8, INK, 0.4)
    base = y + 6.2
    s += (t(L, base, '合計', 3.3, 700) + ln(B1 + 2, C1, base + 0.6, INK, 0.3) + ln(B2 + 2, C2, base + 0.6, INK, 0.3)
          + hw(C1 - 1, base - 0.6, '25,200', 3.8, 'end') + hw(C2 - 1, base - 0.6, '2,906', 3.8, 'end'))
    y += 8.5
    s += ln(L, R, y + 1.2, INK, 0.4) + ln(L, R, y + 2.1, INK, 0.4)
    yb = y + 10.5
    s += (t(L, yb, '實發金額', 4.2, 700, BLUE) + t(L + 20, yb, '新臺幣', 3.2, 500) + dots(L + 31, R - 9, yb + 0.4)
          + hw(R - 10, yb - 0.5, '22,294', 5.4, 'end') + t(R, yb, '元整', 3.2, 500, INK, 'end'))
    return s, yb

def faceD(sign_base):
    S.boxes.clear()
    return (S.vt(40, CY0, S.L1, 9, 700, SERIF, 1.12)
            + f'<path d="M40,{CY0 + 6*9*1.12 + 4:.1f} v9" stroke="{YEL}" stroke-width="0.8"/>'
            + S.vt(27, CY0 + 1, S.L2, 4.1, 400, SERIF, 1.32)
            + S.t(14, sign_base, S.SIGN, 3.4, 500, SANS, track=0.04))

def spread(face5, face2, ox, oy, title, notes):
    s = f'<g transform="translate({ox},{oy})">'
    s += f'<svg x="0" y="0" width="120" height="220" viewBox="0 0 120 220" overflow="hidden">{ns["art_P2in"]}</svg>'
    s += (f'<clipPath id="p3{ox}{oy}"><polygon points="{S.P(S.P3f)}"/></clipPath>'
          f'<polygon points="{S.P(S.P3f)}" fill="url(#lin)"/><g clip-path="url(#p3{ox}{oy})">{face5}</g>')
    s += (f'<g transform="translate(120.6,0)"><clipPath id="f2{ox}{oy}"><polygon points="{S.P(S.PAGE)}"/></clipPath>'
          f'<polygon points="{S.P(S.PAGE)}" fill="url(#lin)"/><g clip-path="url(#f2{ox}{oy})">{face2}</g></g>')
    s += '<path d="M120.3,0 V220" stroke="#00000033" stroke-width="0.6"/>'
    s += f'<text x="0" y="-8" font-family="{SANS}" font-size="7" font-weight="700" fill="#1D2B4A">{title}</text>'
    s += ''.join(f'<text x="0" y="{231 + i*6.2}" font-family="{SANS}" font-size="4" fill="#444">{n}</text>'
                 for i, n in enumerate(notes))
    return s + '</g>'

e1, b1 = E1(); e2, b2 = E2()
v40 = ns['art_P3face']
items = [('現行 v40', v40, 206, ['13 列連點一樣重，看不出哪裡要算', '兩個「小計」，扣除和應付混在同一欄']),
         ('E1　單欄・分組', stitch + CARD + header()[0] + e1, b1, ['用留白分成應付、扣除兩組，加入補充保費', '要塞 13 列，列距被壓到 7 mm']),
         ('E2　帳單雙欄', stitch + CARD + header()[0] + e2, b2, ['金額分成「應付」「扣除」兩欄，只需要一個合計', '連點只走到該寫的那一欄，列距維持 7.5 mm'])]
body = ''
for i, (title, f5, sb, notes) in enumerate(items):
    body += spread(f5, faceD(sb - 0 if i else 206), 14 + i * 262, 24, title, notes)
    print(title, '實發 baseline', round(sb, 1))
W, H = 800, 290
open('/home/claude/kb/v42/card5.svg', 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*3}" height="{H*3}" viewBox="0 0 {W} {H}">{ns["DEFS"]}'
    f'<rect width="100%" height="100%" fill="#ECEAE4"/>{body}</svg>')
# close-up of the E2 card at print scale for legibility
open('/home/claude/kb/v42/card5_E2.svg', 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{(CX1-CX0+12)*12}" height="{(CY1-CY0+12)*12}" '
    f'viewBox="{CX0-6} {CY0-6} {CX1-CX0+12} {CY1-CY0+12}">{ns["DEFS"]}<rect x="0" y="0" width="130" height="230" fill="{BLUE}"/>'
    f'{CARD}{header()[0]}{e2}</svg>')
