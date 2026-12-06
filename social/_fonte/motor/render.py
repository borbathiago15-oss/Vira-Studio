"""Renderiza um post do motor VIRA.
Uso: python3 render.py AAAA-MM-DD-tema [segundo_da_capa]
Saída em social/AAAA-MM-DD-tema/: <slug>.mp4 (Reel 9:16, sem narração),
<slug>-capa.png (capa 9:16), <slug>-estatico.png (feed 4:5) e, se o roteiro tiver `story`,
<slug>-story.png (story do dia).
A legenda (<slug>.txt) é escrita à parte."""
import asyncio, os, shutil, subprocess, sys, tempfile
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); FPS=30
slug=sys.argv[1]; capa_t=float(sys.argv[2]) if len(sys.argv)>2 else None
OUT=os.path.join(HERE,'..','..',slug); os.makedirs(OUT,exist_ok=True)
URL=f"file://{HERE}/v.html?p={slug}"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        await pg.goto(URL+"&f=feed"); await pg.wait_for_function("window.READY"); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
        await (await pg.query_selector('#v')).screenshot(path=f"{OUT}/{slug}-estatico.png")
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto(URL+"&f=story"); await pg.wait_for_function("window.READY"); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
        if await pg.evaluate("!!POST.story"):
            await (await pg.query_selector('#v')).screenshot(path=f"{OUT}/{slug}-story.png")
        await pg.goto(URL); await pg.wait_for_function("window.READY"); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
        D=await pg.evaluate("D"); el=await pg.query_selector('#v')
        ct=capa_t if capa_t is not None else await pg.evaluate("T[0].b-.35")
        await pg.evaluate(f"render({ct})"); await el.screenshot(path=f"{OUT}/{slug}-capa.png")
        fr=tempfile.mkdtemp()
        for i in range(int(D*FPS)):
            await pg.evaluate(f"render({i/FPS})"); await el.screenshot(path=f"{fr}/f{i:04d}.jpg",type="jpeg",quality=90)
        await b.close()
    subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(FPS),'-i',f'{fr}/f%04d.jpg','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-shortest',
        '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',f'{OUT}/{slug}.mp4'],check=True)
    shutil.rmtree(fr); print(OUT, D)
asyncio.run(main())
