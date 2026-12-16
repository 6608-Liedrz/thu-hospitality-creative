"""組裝網站：把 src/ 的頁面模板與 src/partials/ 的共用片段合併，輸出到專案根目錄。

用法：
    python3 tools/build_site.py

模板語法：
    {{HEAD:頁面標題|頁面說明}}  共用 <head>
    {{NAV:index|envelope|toothbrush|sachet|privacy}}  導覽列（標出目前頁面）
    {{FOOT}}  頁尾
    {{PART:檔名}}  直接插入 src/partials/ 裡的檔案
    {{ENV_THUMB}}  酬勞袋封面縮圖（從摺疊模型的 1 號面擷取）
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, PARTS = ROOT / 'src', ROOT / 'src' / 'partials'
REPO = 'https://github.com/6608-Liedrz/thu-hospitality-creative'

NAV_ITEMS = [('index', 'index.html', '概覽'), ('products', 'products.html', '產品'), ('customize', 'customize.html', '訂製')]
NAV_PARENT = {'envelope': 'products', 'toothbrush': 'products', 'sachet': 'products'}   # 產品頁在導覽列標成「產品」
PAGES = [('index', 'index.html', '概覽'), ('products', 'products.html', '產品'), ('envelope', 'envelope.html', '酬勞袋'),
         ('toothbrush', 'toothbrush.html', '旅行牙刷盒'), ('sachet', 'sachet.html', '系香系列'),
         ('customize', 'customize.html', '訂製'), ('privacy', 'privacy.html', '隱私與 Cookie')]
EXTRA = []


def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="assets/img/thu-hospitality-logo.svg" type="image/svg+xml">
<meta name="theme-color" content="#FDDB5D">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="stylesheet" href="assets/fonts/noto-sans-tc.css">
<link rel="stylesheet" href="assets/css/site.css">'''


def nav(key):
    cur = NAV_PARENT.get(key, key)
    def attr(k):
        if k != cur:
            return ''
        return ' aria-current="page"' if k == key else ' aria-current="true"'
    items = ''.join(f'<li><a href="{href}"{attr(k)}>{label}</a></li>' for k, href, label in NAV_ITEMS)
    return f'''<a class="skip" href="#main">跳到主要內容</a>
<header class="site-nav"><div class="wrap">
<a class="brand" href="index.html" aria-label="東海大學餐旅管理學系｜文化創意產業研究　回到首頁">
<img src="assets/img/thu-hospitality-logo.svg" alt="" width="35" height="48">
<span class="bar" aria-hidden="true"></span>
<span class="names"><span class="dept">東海大學餐旅管理學系</span><span class="course">文化創意產業研究</span></span></a>
<div class="right"><nav aria-label="主要頁面"><ul>{items}</ul></nav><span class="date-tag">期末發表<b>12.17</b></span></div>
</div></header>'''


def foot():
    return f'''<footer class="site-foot"><div class="wrap">
<div>
<p><strong>東海大學餐旅管理學系・餐旅文創研究</strong>　期末產品發表　2026.12.17</p>
<p>指導老師：朱惠玲老師　設計與報告：立言</p>
<p>本網站為課程設計提案，圖面皆為模擬示意，實際成品以打樣為準。</p>
</div>
<nav aria-label="頁尾連結"><a href="index.html">概覽</a><a href="envelope.html">酬勞袋</a><a href="toothbrush.html">旅行牙刷盒</a><a href="sachet.html">系香系列</a><a href="customize.html">配色訂製</a><a href="privacy.html">隱私與 Cookie</a><a href="{REPO}">GitHub</a></nav>
</div></footer>'''


def env_thumb():
    """從摺疊模型取出 1 號面（封面），去掉編號徽章，當作首頁縮圖。"""
    fold = (PARTS / 'envelope-fold.html').read_text()
    m = re.search(r'<div class="piece" id="p1">.*?<div class="face front">(<svg.*?</svg>)</div>', fold, re.S)
    svg = m.group(1)
    svg = re.sub(r'<g class="num">.*?</g>', '', svg, flags=re.S)
    svg = re.sub(r'id="(k1b?)"', r'id="t\1"', svg).replace('url(#k1)', 'url(#tk1)').replace('url(#k1b)', 'url(#tk1b)')
    svg = re.sub(r' width="[^"]+" height="[^"]+"', ' aria-hidden="true"', svg, count=1)
    return svg


def build():
    cache = {}
    for key, href, _ in PAGES + EXTRA:
        t = (SRC / href).read_text()
        t = re.sub(r'\{\{HEAD:(.*?)\|(.*?)\}\}', lambda m: head(m.group(1), m.group(2)), t)
        t = re.sub(r'\{\{NAV:(\w+)\}\}', lambda m: nav(m.group(1)), t)
        t = t.replace('{{FOOT}}', foot())
        seen = {}

        def unique(frag, key):
            # 同一頁插入同一片段兩次以上時，把片段內的 id 加上序號，避免重複
            n = seen[key] = seen.get(key, 0) + 1
            if n == 1:
                return frag
            for i in set(re.findall(r'id="([^"]+)"', frag)):
                frag = (frag.replace(f'id="{i}"', f'id="{i}-{n}"').replace(f'url(#{i})', f'url(#{i}-{n})')
                        .replace(f'aria-labelledby="{i}"', f'aria-labelledby="{i}-{n}"'))
            return frag

        if '{{ENV_THUMB}}' in t:
            cache.setdefault('thumb', env_thumb())
            t = re.sub(r'\{\{ENV_THUMB\}\}', lambda m: unique(cache['thumb'], 'thumb'), t)
        t = re.sub(r'\{\{PART:([\w.-]+)\}\}', lambda m: unique((PARTS / m.group(1)).read_text(), m.group(1)), t)
        t = re.sub(r'(<table class="ledger[^"]*"[^>]*>.*?</table>)', r'<div class="scroll-x">\1</div>', t, flags=re.S)
        assert '{{' not in t, f'{href}: 尚有未替換的模板標記'
        (ROOT / href).write_text(t)
        print(f'{href:18s} {len(t):>8,d} bytes')


if __name__ == '__main__':
    build()
