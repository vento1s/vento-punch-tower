import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=await b.new_page(viewport={'width':384,'height':795})
    await pg.goto('http://localhost:8765/index.html');await pg.wait_for_timeout(1500)
    js=open('fz3.js').read().replace('SEED',sys.argv[1]).replace('RUNS',sys.argv[2])
    try: print(await asyncio.wait_for(pg.evaluate("s=>window.__e(s)",js),timeout=280))
    except asyncio.TimeoutError: print('HANG seed',sys.argv[1])
    await b.close()
asyncio.run(main())
