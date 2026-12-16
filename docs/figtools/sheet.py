import sys,asyncio,glob,os
from playwright.async_api import async_playwright
# 使い方: python3 sheet.py z1 31 50  → /tmp/fz/sh_z1_31.png など（4枚ずつ）
g,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(); pg=await br.new_page(viewport={'width':1220,'height':830})
    ns=list(range(a,b+1))
    for i in range(0,len(ns),4):
      ch=ns[i:i+4]; html='<body style="margin:0;background:#888;display:grid;grid-template-columns:600px 600px;gap:6px;padding:4px">'
      for n in ch:
        f=f'/tmp/fz/out/img/{g}/{n:02d}.svg'
        html+=f'<div style="position:relative">{open(f).read()}<span style="position:absolute;left:6px;top:4px;font:bold 14px sans-serif;color:#c00">{g}-{n}</span></div>'
      await pg.set_content(html); await pg.wait_for_timeout(150)
      await pg.screenshot(path=f'/tmp/fz/sh_{g}_{ch[0]}.png',full_page=True)
    await br.close()
asyncio.run(main())
