"""旅行牙刷盒：外觀印刷設計（向量繪製，非 AI 生成）。

外型照使用者提供的參考款：橢圓斷面的膠囊、霧面白 PP，三件式：
上蓋（倒過來就是 180 ml 漱口杯）、下層收納（內部約 190 × 51 × 38 mm）、可拆杯底。
外尺寸是由內部尺寸推估的（寬 60、厚 46、高 215、上蓋 90 mm），請用實物量測後更新 W/D/H/CAP。

外觀（12/16 使用者定案）：不印任何顏色，只在下層正面距底 18 mm 雷射雕刻一行 THU HOSPITALITY，
字型與網站統一（思源黑體）。PP 回收標示用模具成型，不另外印。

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

def engraved(cx, y, size):
    """雷射雕刻：白色 PP 上的淺灰刻痕，下緣一道細亮邊表現微凹。"""
    return (t(cx, y + .12, 'THU HOSPITALITY', size, '#FFFFFF', 400, ls=round(size * .42, 2))
            + t(cx, y, 'THU HOSPITALITY', size, '#A9A6A0', 400, ls=round(size * .42, 2)))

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
    # 接縫一道黃：印在下層外殼最上緣，闔上時從上蓋下緣露出約 1.2 mm
    if closed:
        r = 24
        g += (f'<path d="M{x - .5},{y + CAP - 2.8} V{y + r} Q{x - .5},{y} {x + r},{y} H{x + W - r} Q{x + W + .5},{y} {x + W + .5},{y + r} V{y + CAP - 3.2} Z" '
              f'fill="url(#{p}-body)" stroke="{LINE}" stroke-width=".35"/>')
        g += f'<path d="M{x - .2},{y + CAP - 3.4} H{x + W + .2}" stroke="#C9C6BF" stroke-width=".4"/>'
    if show_text:
        g += engraved(x + W / 2, y + H - 18, 2.2)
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
        f'<title id="tb-t">旅行牙刷盒：霧面白膠囊，只在底部雷射雕刻一行 THU HOSPITALITY。左起：闔起來、打開上蓋、上蓋倒過來當 180 ml 漱口杯</title>'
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
spec += dimv(ox + W + 6, oy + H - 18, oy + H, '18')
spec += t(ox + W / 2, oy + H + 12, '正面（闔起）', 3.4, '#333', 700)
# 局部放大 4 倍：雕刻字
zx, zy = 150, 150
spec += (f'<rect x="{zx}" y="{zy - 26}" width="150" height="44" rx="3" fill="url(#{q}-body)" stroke="{LINE}" stroke-width=".35"/>'
         + engraved(zx + 75, zy + 2, 8.8)
         + f'<path d="M{zx + 10},{zy + 10} H{zx + 140}" stroke="#333" stroke-width=".25"/>'
         + t(zx + 75, zy + 15.5, '字高 2.2 mm・字距 0.42 em・思源黑體 Regular（全站同一字型）', 3, '#333')
         + t(zx, zy - 31, '局部放大 4 倍：底部的雷射雕刻', 3.4, '#333', 700, 'start')
         + f'<path d="M{ox + W / 2 + 18},{oy + H - 19} L{zx},{zy - 4}" stroke="#0068B7" stroke-width=".3" stroke-dasharray="1.5 1"/>'
         + f'<circle cx="{ox + W / 2 + 18}" cy="{oy + H - 19}" r="1" fill="#0068B7"/>')
printsvg = (f'<svg class="tb-spec" viewBox="0 0 312 256" role="img" aria-label="旅行牙刷盒外觀：正面與底部雷射雕刻的局部放大" xmlns="http://www.w3.org/2000/svg">'
            f'<defs>{grads(q)}</defs><rect width="312" height="256" fill="#fff"/>{spec}</svg>')
open(OUT + 'toothbrush-print.svg', 'w').write(printsvg)
print('ok')

# ---------------- 單支闔起（貨架小圖用）與三種用法 ----------------
p = 'tbc'
open(OUT + 'toothbrush-closed.svg', 'w').write(
    f'<svg class="tb-thumb" viewBox="-4 -2 {W + 8} {H + 8}" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><defs>{grads(p)}</defs>{capsule(0, 0, p)}</svg>')

def brushes(x, y):
    """化妝刷與筆（示意）。"""
    g = ''
    for i, (dx, h, head) in enumerate([(14, 70, '#D9C9B0'), (27, 82, '#C9B79C'), (41, 62, None)]):
        g += f'<rect x="{x + dx}" y="{y + 100 - h}" width="5" height="{h}" rx="2.5" fill="{"#8E8B86" if head else "#5E7FA3"}"/>'
        if head:
            g += f'<path d="M{x + dx - 2},{y + 100 - h} Q{x + dx + 2.5},{y + 100 - h - 26} {x + dx + 7},{y + 100 - h} Z" fill="{head}"/>'
        else:
            g += f'<path d="M{x + dx},{y + 100 - h} L{x + dx + 2.5},{y + 100 - h - 7} L{x + dx + 5},{y + 100 - h} Z" fill="#3E5F84"/>'
    return g

def use_fig(key, title, cap, body, vb):
    return (f'<figure><svg viewBox="{vb}" role="img" aria-labelledby="u-{key}" xmlns="http://www.w3.org/2000/svg"><title id="u-{key}">{title}</title>'
            f'<defs>{grads("u" + key)}</defs>{body}</svg><figcaption>{cap}</figcaption></figure>')
uses = (use_fig('a', '收納：牙刷與牙膏收進下層，蓋上上蓋', '<h3>收納</h3>牙刷、牙膏放進下層，蓋上上蓋就能丟進背包。',
                capsule(10, 6, 'ua'), f'0 0 {W + 20} {H + 14}')
        + use_fig('b', '牙杯：上蓋倒過來就是 180 ml 漱口杯', '<h3>牙杯</h3>上蓋倒過來就是 180 ml 漱口杯，不必再跟旅館要杯子。',
                  cup(10, 6 + H - CAP, 'ub') + brush_paste(10 + W + 6, 6 + CAP - 18 - 80) + capsule(10 + W + 6, 6, 'ub', closed=False),
                  f'0 0 {2 * W + 26} {H + 14}')
        + use_fig('c', '刷具筒：回家後放化妝刷或筆', '<h3>刷具筒</h3>旅行結束，放化妝刷、眉筆或原子筆都合適。',
                  brushes(10, 6 + CAP - 18 - 80) + capsule(10, 6, 'uc', closed=False), f'0 0 {W + 20} {H + 14}'))
open(OUT + 'toothbrush-uses.html', 'w').write(uses)
print('uses ok')
