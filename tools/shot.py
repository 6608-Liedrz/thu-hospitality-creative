"""開發用：逐頁截圖（桌機 1440、手機 390），並列出頁面錯誤。需要 playwright。
用法：先在專案根目錄執行 python3 -m http.server 8765，再執行 python3 tools/shot.py [頁面...]"""
import asyncio, sys
from playwright.async_api import async_playwright
PAGES = sys.argv[1:] or ['index', 'envelope', 'toothbrush', 'sachet']
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for w, h, tag in [(1440, 900, 'd'), (390, 844, 'm')]:
            pg = await b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=1)
            errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
            for name in PAGES:
                await pg.goto(f'http://localhost:8765/{name}.html'); await pg.wait_for_timeout(1500)
                await pg.screenshot(path=f'/tmp/s_{name}_{tag}.png', full_page=(name != 'envelope'))
                if name == 'envelope':
                    for sel in ['#h-bill', '#h-card', '#series']:
                        await pg.evaluate(f"document.documentElement.style.scrollBehavior='auto';document.querySelector('{sel}').scrollIntoView({{block:'start'}})"); await pg.wait_for_timeout(500)
                        await pg.screenshot(path=f'/tmp/s_{name}_{tag}_{sel[1:]}.png')
                    await pg.evaluate("const f=document.getElementById('fold');scrollTo(0,f.offsetTop+(f.offsetHeight-innerHeight)*.5)"); await pg.wait_for_timeout(500)
                    await pg.screenshot(path=f'/tmp/s_{name}_{tag}_fold.png')
            print(tag, errs); await pg.close()
        await b.close()
asyncio.run(main())
