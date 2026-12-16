"""旅行牙刷盒：外觀印刷設計（向量繪製，非 AI 生成）。

外型照使用者提供的參考款：橢圓斷面的膠囊、霧面白 PP，三件式：
上蓋（倒過來就是 180 ml 漱口杯）、下層收納（內部約 190 × 51 × 38 mm）、可拆杯底。
外尺寸是由內部尺寸推估的（寬 60、厚 46、高 215、上蓋 90 mm），請用實物量測後更新 W/D/H/CAP。

印刷原則：品牌小到要拿近才看到；只用一次顏色（接縫那一道系徽黃）；資訊全部放到底部；
打開上蓋才看到一句話。杯子內側與上蓋開口 15 mm 內不印（當杯子時嘴唇會碰到）。

輸出：src/partials/toothbrush-hero.svg、src/partials/toothbrush-print.svg
"""
import re
OUT = '/home/claude/site/src/partials/'
W, D, H, CAP = 60, 46, 215, 90          # 外寬、外厚、總高、上蓋高（mm，推估）
FONT = 'Noto Sans TC, Noto Sans CJK TC, sans-serif'
YEL, INK, K50, LINE = '#FDDB5D', '#595757', '#9FA0A0', '#D6D3CC'
logo = open('/home/claude/site/assets/img/thu-hospitality-logo.svg').read()
LOGO = re.search(r'<svg[^>]*>(.*)</svg>', logo, re.S).group(1)     # 原始向量，只縮放
def logo_at(cx, cy, w):                  # 系徽原始 viewBox 0 -19.5 100 139
    s = w / 100
    return f'<g transform="translate({cx - 50 * s:.2f},{cy - (19.5 + 69.5) * s + 19.5 * s:.2f}) scale({s:.4f})">{LOGO}</g>'

def t(x, y, s, size, col=INK, w=400, a='middle', ls=0, extra=''):
    return (f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size}" font-weight="{w}" fill="{col}" '
            f'text-anchor="{a}" letter-spacing="{ls}" {extra}>{s}</text>')

def grads(p):
    return (f'<linearGradient id="{p}-body" x1="0" x2="1"><stop offset="0" stop-color="#E4E2DD"/><stop offset=".28" stop-color="#F7F6F3"/>'
            f'<stop offset=".5" stop-color="#FFFFFF"/><stop offset=".82" stop-color="#F1EFEB"/><stop offset="1" stop-color="#DEDBD5"/></linearGradient>'
            f'<linearGradient id="{p}-in" x1="0" x2="1"><stop offset="0" stop-color="#CFCCC6"/><stop offset=".5" stop-color="#E8E6E1"/><stop offset="1" stop-color="#CBC8C2"/></linearGradient>'
            f'<radialGradient id="{p}-sh"><stop offset="0" stop-color="#000" stop-opacity=".22"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>')

def capsule(x, y, p, closed=True, show_text=True):
    """正面視圖。closed=False 時只畫下層（上蓋拿掉），露出內環與一句話。"""
    g = f'<ellipse cx="{x + W / 2}" cy="{y + H + 1}" rx="{W * .62}" ry="4.2" fill="url(#{p}-sh)"/>'
    body_top = y + CAP - 4 if closed else y + CAP - 14
    # 下層：底角小圓、上緣直
    g += (f'<path d="M{x},{y + CAP - 4} V{y + H - 9} Q{x},{y + H} {x + 9},{y + H} H{x + W - 9} Q{x + W},{y + H} {x + W},{y + H - 9} V{y + CAP - 4} Z" '
          f'fill="url(#{p}-body)" stroke="{LINE}" stroke-width=".35"/>')
    g += f'<path d="M{x + 1.2},{y + H - 10} H{x + W - 1.2}" stroke="{LINE}" stroke-width=".35"/>'     # 可拆杯底的接縫
    if not closed:
        # 內環（上蓋套住的部分），比外殼窄 2.5 mm
        g += (f'<path d="M{x + 2.5},{y + CAP - 4} V{y + CAP - 16} Q{x + 2.5},{y + CAP - 18} {x + 4.5},{y + CAP - 18} H{x + W - 4.5} '
              f'Q{x + W - 2.5},{y + CAP - 18} {x + W - 2.5},{y + CAP - 16} V{y + CAP - 4} Z" fill="url(#{p}-in)" stroke="{LINE}" stroke-width=".35"/>')
        g += t(x + W / 2, y + CAP - 9.4, '款待，帶得走', 3.2, '#8F8D89', 400, ls=.6)
    # 接縫一道黃：印在下層外殼最上緣，闔上時從上蓋下緣露出約 1.2 mm
    g += f'<rect x="{x}" y="{y + CAP - 3}" width="{W}" height="1.8" fill="{YEL}"/>'
    if closed:
        r = 24
        g += (f'<path d="M{x - .5},{y + CAP - 2.8} V{y + r} Q{x - .5},{y} {x + r},{y} H{x + W - r} Q{x + W + .5},{y} {x + W + .5},{y + r} V{y + CAP - 3.2} Z" '
              f'fill="url(#{p}-body)" stroke="{LINE}" stroke-width=".35"/>')
        g += f'<path d="M{x - .2},{y + CAP - 3.4} H{x + W + .2}" stroke="#C9C6BF" stroke-width=".4"/>'
    if show_text:
        g += t(x + W / 2, y + H - 18, 'THU HOSPITALITY', 2.2, K50, 400, ls=.9)
    return g

def cup(x, y, p):
    """上蓋倒過來當杯子：開口朝上，杯身不印字。"""
    r = 24
    g = f'<ellipse cx="{x + W / 2}" cy="{y + CAP + 1}" rx="{W * .6}" ry="3.6" fill="url(#{p}-sh)"/>'
    g += (f'<path d="M{x},{y + 4} V{y + CAP - r} Q{x},{y + CAP} {x + r},{y + CAP} H{x + W - r} Q{x + W},{y + CAP} {x + W},{y + CAP - r} V{y + 4} Z" '
          f'fill="url(#{p}-body)" stroke="{LINE}" stroke-width=".35"/>')
    g += f'<ellipse cx="{x + W / 2}" cy="{y + 4}" rx="{W / 2}" ry="5" fill="url(#{p}-in)" stroke="{LINE}" stroke-width=".35"/>'
    return g

def brush_paste(x, y):
    """打開時露出的牙刷與牙膏（示意）。"""
    return (f'<rect x="{x + 13}" y="{y + 30}" width="4.2" height="70" rx="2.1" fill="#E9E7E2" stroke="{LINE}" stroke-width=".3"/>'
            f'<rect x="{x + 11.6}" y="{y + 18}" width="7" height="14" rx="2" fill="#B9B6B0"/>'
            f'<path d="M{x + 25},{y + 100} V{y + 38} Q{x + 25},{y + 33} {x + 30},{y + 33} H{x + 45} Q{x + 50},{y + 33} {x + 50},{y + 38} V{y + 100} Z" fill="#FBFAF8" stroke="{LINE}" stroke-width=".35"/>'
            f'<rect x="{x + 25}" y="{y + 30}" width="25" height="3.4" fill="#EDEBE6" stroke="{LINE}" stroke-width=".3"/>')

# ---------------- 主視覺：闔起、打開、當杯子 ----------------
p = 'tbh'
hero = (f'<svg viewBox="0 0 252 236" role="img" aria-labelledby="tb-t" xmlns="http://www.w3.org/2000/svg">'
        f'<title id="tb-t">旅行牙刷盒：霧面白膠囊，接縫一道系徽黃。左起：闔起來、打開後露出內環上的「款待，帶得走」、上蓋倒過來當 180 ml 漱口杯</title>'
        f'<defs>{grads(p)}</defs>'
        + capsule(12, 10, p)
        + brush_paste(96, 10 + CAP - 18 - 80) + capsule(96, 10, p, closed=False)
        + cup(180, 10 + H - CAP, p)
        + '</svg>')
open(OUT + 'toothbrush-hero.svg', 'w').write(hero)

# ---------------- 印刷位置圖（1:1 mm，附尺寸） ----------------
q = 'tbp'
def dimh(x0, x1, y, label):
    return (f'<path d="M{x0},{y} H{x1} M{x0},{y - 1.6} v3.2 M{x1},{y - 1.6} v3.2" stroke="#333" stroke-width=".25"/>'
            + t((x0 + x1) / 2, y - 1.6, label, 3, '#333', 600))
def dimv(x, y0, y1, label):
    return (f'<path d="M{x},{y0} V{y1} M{x - 1.6},{y0} h3.2 M{x - 1.6},{y1} h3.2" stroke="#333" stroke-width=".25"/>'
            + t(x + 2, (y0 + y1) / 2, label, 3, '#333', 600, extra=f'transform="rotate(90 {x + 2} {(y0 + y1) / 2})"'))
def callout(n, x, y, tx, ty, label):
    return (f'<path d="M{x},{y} L{tx - 3.5},{ty - 1}" stroke="#0068B7" stroke-width=".3"/>'
            f'<circle cx="{tx}" cy="{ty - 1}" r="3.2" fill="#0068B7"/>' + t(tx, ty + .1, n, 3.4, '#fff', 700)
            + t(tx + 5, ty, label, 3, '#0068B7', 600, 'start'))
ox, oy = 30, 22
spec = capsule(ox, oy, q)
spec += dimv(ox - 9, oy, oy + H, f'{H}（推估）') + dimh(ox, ox + W, oy - 6, f'{W}（推估）') + dimv(ox + W + 6, oy, oy + CAP - 3, f'上蓋 {CAP}')
spec += callout('1', ox + W, oy + CAP - 2, ox + W + 22, oy + CAP + 12, '接縫黃線')
spec += callout('2', ox + W / 2 + 12, oy + H - 18.8, ox + W + 22, oy + H - 22, '品牌字')
ox2 = 150
spec += capsule(ox2, oy, q, closed=False, show_text=False)
spec += callout('3', ox2 + W / 2 + 12, oy + CAP - 10.5, ox2 + W + 14, oy + CAP + 8, '打開才看到的一句話')
# 頂視（上蓋頂面）與底視（杯底內側）
tx, ty = 262, 50
spec += (f'<ellipse cx="{tx}" cy="{ty}" rx="{W / 2}" ry="{D / 2}" fill="url(#{q}-body)" stroke="{LINE}" stroke-width=".35"/>'
         + logo_at(tx, ty, 8) + t(tx, ty + D / 2 + 8, '頂視：上蓋頂面', 3.4, '#333', 700)
         + callout('4', tx + 4, ty - 2, tx + 18, ty - 30, '系徽 8 mm'))
bx, by = 262, 160
spec += (f'<ellipse cx="{bx}" cy="{by}" rx="{W / 2}" ry="{D / 2}" fill="url(#{q}-body)" stroke="{LINE}" stroke-width=".35"/>'
         + t(bx, by - 8, '東海大學餐旅管理學系', 2, K50) + t(bx, by - 4.6, 'THU HOSPITALITY', 1.8, K50, ls=.5)
         + t(bx, by + 1.2, '上蓋可當 180 ml 漱口杯・杯底可拆洗', 1.8, K50)
         + f'<g transform="translate({bx - 4},{by + 5})"><path d="M4,0 L8,6.6 H0 Z" fill="none" stroke="{K50}" stroke-width=".35"/></g>'
         + t(bx, by + 10.4, '5', 1.8, K50, 700) + t(bx, by + 15, 'PP', 1.8, K50)
         + t(bx, by + D / 2 + 8, '底視：杯底外側', 3.4, '#333', 700)
         + callout('5', bx + 14, by + 1, bx + 20, by - 34, '產品資訊'))
spec += t(ox + W / 2, oy + H + 12, '正面（闔起）', 3.4, '#333', 700) + t(ox2 + W / 2, oy + H + 12, '下層（上蓋拿掉）', 3.4, '#333', 700)
# 不印區
spec += (f'<rect x="{ox2 + 74}" y="{oy + 2}" width="0" height="0"/>')
printsvg = (f'<svg class="tb-spec" viewBox="0 0 312 256" role="img" aria-label="旅行牙刷盒印刷位置圖：正面、打開、頂視、底視與尺寸" xmlns="http://www.w3.org/2000/svg">'
            f'<defs>{grads(q)}</defs><rect width="312" height="256" fill="#fff"/>{spec}</svg>')
open(OUT + 'toothbrush-print.svg', 'w').write(printsvg)
print('ok')
