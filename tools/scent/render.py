"""系的味道：產品家族示意圖（向量繪製，非 AI 生成）。

和旅行牙刷盒同一套外觀語言：白與米白、霧面材質、品牌只用一行很小的 THU HOSPITALITY。
由左至右：藤枝擴香（系辦常駐）、香片卡（夾進信封與資料）、香包（衣櫃）、精油滾珠（隨身）。
尺寸單位 mm，比例接近實物。輸出 src/partials/sachet-hero.svg 與 src/partials/scent-items.html
"""
OUT = '/home/claude/site/src/partials/'
FONT = 'Noto Sans TC, Noto Sans CJK TC, sans-serif'
LINE, ENG = '#D6D3CC', '#A9A6A0'

def t(x, y, s, size, col=ENG, w=400, a='middle', ls=0, extra=''):
    return (f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size}" font-weight="{w}" fill="{col}" '
            f'text-anchor="{a}" letter-spacing="{ls}" {extra}>{s}</text>')
def mark(cx, y, size):                       # 雷雕或壓印的一行小字
    return t(cx, y + .1, 'THU HOSPITALITY', size, '#FFFFFF', ls=round(size * .42, 2)) + t(cx, y, 'THU HOSPITALITY', size, ENG, ls=round(size * .42, 2))

def defs(p):
    return (f'<linearGradient id="{p}-w" x1="0" x2="1"><stop offset="0" stop-color="#E4E2DD"/><stop offset=".3" stop-color="#F8F7F4"/>'
            f'<stop offset=".55" stop-color="#FFFFFF"/><stop offset="1" stop-color="#DEDBD5"/></linearGradient>'
            f'<linearGradient id="{p}-glass" x1="0" x2="1"><stop offset="0" stop-color="#E6E8E6"/><stop offset=".35" stop-color="#F7F8F7"/>'
            f'<stop offset=".6" stop-color="#FDFDFC"/><stop offset="1" stop-color="#DCDFDC"/></linearGradient>'
            f'<linearGradient id="{p}-oil" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#F3E7C8"/><stop offset="1" stop-color="#E9D7A8"/></linearGradient>'
            f'<linearGradient id="{p}-linen" x1="0" x2="1"><stop offset="0" stop-color="#E3DCCD"/><stop offset=".45" stop-color="#F1ECE2"/><stop offset="1" stop-color="#DDD5C4"/></linearGradient>'
            f'<pattern id="{p}-weave" width="1.4" height="1.4" patternUnits="userSpaceOnUse"><path d="M0,.7 H1.4 M.7,0 V1.4" stroke="#CFC6B3" stroke-width=".18" opacity=".55"/></pattern>'
            f'<radialGradient id="{p}-sh"><stop offset="0" stop-color="#000" stop-opacity=".2"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>')

def shadow(p, cx, y, rx): return f'<ellipse cx="{cx}" cy="{y}" rx="{rx}" ry="3.2" fill="url(#{p}-sh)"/>'

def diffuser(p, x, y):
    """藤枝擴香：方圓角霧面玻璃瓶 64 × 92 mm，六支藤枝。y 為瓶底。"""
    w, h = 62, 92
    g = shadow(p, x + w / 2, y + 1, w * .62)
    for i, (dx, top) in enumerate([(-14, 150), (-6, 168), (2, 158), (9, 176), (15, 146), (-1, 140)]):
        g += f'<path d="M{x + w / 2 + dx * .3},{y - h + 6} L{x + w / 2 + dx},{y - h - top + 92}" stroke="#B9A47E" stroke-width="1.6" stroke-linecap="round"/>'
    g += (f'<path d="M{x + 6},{y} Q{x},{y} {x},{y - 6} V{y - h + 26} Q{x},{y - h + 18} {x + 8},{y - h + 18} H{x + w - 8} '
          f'Q{x + w},{y - h + 18} {x + w},{y - h + 26} V{y - 6} Q{x + w},{y} {x + w - 6},{y} Z" fill="url(#{p}-glass)" stroke="{LINE}" stroke-width=".4"/>')
    g += f'<rect x="{x + 4}" y="{y - 44}" width="{w - 8}" height="40" rx="3" fill="url(#{p}-oil)" opacity=".55"/>'
    g += f'<rect x="{x + w / 2 - 9}" y="{y - h + 6}" width="18" height="13" rx="2" fill="#FBFAF8" stroke="{LINE}" stroke-width=".4"/>'
    return g + mark(x + w / 2, y - 14, 2.2)

def card(p, x, y):
    """香片卡：90 × 54 mm 厚卡，斜靠著。y 為底。"""
    g = shadow(p, x + 27, y + 1, 32)
    g += (f'<g transform="translate({x},{y})"><rect x="0" y="-80" width="54" height="80" rx="1.5" fill="url(#{p}-w)" stroke="{LINE}" stroke-width=".4"/>'
          f'<path d="M6,-74 H48" stroke="#E7E4DE" stroke-width=".35"/>' + mark(27, -10, 1.8) + '</g>')
    return g

def sachet(p, x, y):
    """香包：亞麻小袋 70 × 92 mm，束口。y 為底。"""
    w, h = 70, 92
    g = shadow(p, x + w / 2, y + 1, w * .6)
    body = (f'M{x + 6},{y - h + 24} Q{x + w / 2},{y - h + 18} {x + w - 6},{y - h + 24} Q{x + w + 2},{y - 40} {x + w - 3},{y - 6} '
            f'Q{x + w / 2},{y + 2} {x + 3},{y - 6} Q{x - 2},{y - 40} {x + 6},{y - h + 24} Z')
    g += f'<path d="{body}" fill="url(#{p}-linen)" stroke="#CFC6B3" stroke-width=".4"/><path d="{body}" fill="url(#{p}-weave)"/>'
    # 束口：繩子以上是一圈抓皺的布邊
    top = y - h + 24
    ruffle = f'M{x + 12},{top}' + ''.join(f' L{x + 12 + i * 4.6:.1f},{top - (12 if i % 2 else 7)}' for i in range(1, 11)) + f' L{x + w - 12},{top} Z'
    g += f'<path d="{ruffle}" fill="url(#{p}-linen)" stroke="#CFC6B3" stroke-width=".4" stroke-linejoin="round"/><path d="{ruffle}" fill="url(#{p}-weave)"/>'
    g += f'<path d="M{x + 9},{top + 1} Q{x + w / 2},{top - 3} {x + w - 9},{top + 1}" stroke="#BFB49D" stroke-width="1.3" fill="none"/>'
    g += f'<path d="M{x + w / 2 + 4},{top} q3,9 -1,16 M{x + w / 2 + 4},{top} q7,7 6,17" stroke="#BFB49D" stroke-width=".9" fill="none" stroke-linecap="round"/>'
    return g + mark(x + w / 2, y - 16, 2)

def roller(p, x, y):
    """精油滾珠：10 ml 霧面瓶 20 × 82 mm。y 為底。"""
    w = 20
    g = shadow(p, x + w / 2, y + 1, 14)
    g += f'<rect x="{x}" y="{y - 52}" width="{w}" height="52" rx="4" fill="url(#{p}-glass)" stroke="{LINE}" stroke-width=".4"/>'
    g += f'<rect x="{x + 2}" y="{y - 30}" width="{w - 4}" height="27" rx="2.5" fill="url(#{p}-oil)" opacity=".6"/>'
    g += f'<rect x="{x - .5}" y="{y - 82}" width="{w + 1}" height="31" rx="5" fill="url(#{p}-w)" stroke="{LINE}" stroke-width=".4"/>'
    return g + t(x + w / 2, y - 10, 'THU', 1.8, ENG, ls=.6)

p = 'sc'
hero = (f'<svg viewBox="0 34 300 196" role="img" aria-labelledby="sc-t" xmlns="http://www.w3.org/2000/svg">'
        f'<title id="sc-t">系的味道產品家族示意：左起藤枝擴香、香片卡、香包、精油滾珠，白與米白，只有一行很小的 THU HOSPITALITY</title>'
        f'<defs>{defs(p)}</defs>'
        + diffuser(p, 14, 222) + card(p, 92, 222) + sachet(p, 160, 222) + roller(p, 252, 222) + '</svg>')
open(OUT + 'sachet-hero.svg', 'w').write(hero)
print('ok')
