"""Playwright checks for Petal Post. Run: python3 tests/check.py [path-to-index.html]"""
import asyncio, sys, datetime, pathlib
from playwright.async_api import async_playwright
SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).parent.parent / 'index.html').resolve().as_uri()
IDS = "tpls r s m o cnt fonts inks cc aligns z flws seals waxes si st sealPrev send2 reset prev cap dname fold send modal mx petals mhead env slot addr seal hint share toast".split()
OLD_LINK = "#card-" + '["night","Lina","Hi","Sami","With love,","cav","","center",100,"sun"]'.encode().hex()
async def main():
    fails = []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1300, 'height': 860})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(SRC); await pg.wait_for_timeout(500)
        missing = [i for i in IDS if not await pg.locator('#' + i).count()]
        if missing: fails.append(f'missing ids {missing}')
        await pg.click('#tpls [data-v=night]')
        if await pg.get_attribute('#tpls [data-v=night]', 'aria-pressed') != 'true': fails.append('paper tile not pressed')
        if str(datetime.date.today().year) not in await pg.text_content('#pmdate'): fails.append('postmark date')
        await pg.click('#send'); await pg.wait_for_timeout(300)
        if not await pg.locator('.pstamp svg').count(): fails.append('envelope stamp missing')
        m = await b.new_page(viewport={'width': 390, 'height': 800}); m.on('pageerror', lambda e: errs.append(str(e)))
        await m.goto(SRC); await m.wait_for_timeout(400)
        if await m.evaluate('document.documentElement.scrollWidth') > 390: fails.append('horizontal scroll at 390px')
        o = await b.new_page(); o.on('pageerror', lambda e: errs.append(str(e)))
        await o.goto(SRC + OLD_LINK); await o.wait_for_timeout(400)
        if 'Lina' not in (await o.text_content('#mhead') or '') or await o.locator('#modal').is_hidden(): fails.append('old link did not open')
        await b.close()
    if errs: fails.append(f'page errors {errs}')
    print('FAIL: ' + '; '.join(fails) if fails else 'PASS'); sys.exit(1 if fails else 0)
asyncio.run(main())
