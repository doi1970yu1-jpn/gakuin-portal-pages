import sys,asyncio
from playwright.async_api import async_playwright
# python3 pick.py out.png z2:32 z2:35 ...
out=sys.argv[1]; items=sys.argv[2:]
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(); pg=await br.new_page(viewport={'width':1220,'height':400})
    html='<body style="margin:0;background:#888;display:grid;grid-template-columns:600px 600px;gap:6px;padding:4px">'
    for it in items:
      g,n=it.split(':'); f=f'/tmp/fz/out/img/{g}/{int(n):02d}.svg'
      html+=f'<div style="position:relative">{open(f).read()}<span style="position:absolute;left:6px;top:4px;font:bold 14px sans-serif;color:#c00">{g}-{n}</span></div>'
    await pg.set_content(html); await pg.wait_for_timeout(150); await pg.screenshot(path=out,full_page=True); await br.close()
asyncio.run(main())
