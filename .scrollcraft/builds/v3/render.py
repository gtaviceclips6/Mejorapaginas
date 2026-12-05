import sys, os, io
from playwright.sync_api import sync_playwright
from PIL import Image
mode=sys.argv[1]; count=int(sys.argv[2]); out=sys.argv[3]; only=sys.argv[4:] 
W,H,OW,OH,Q=(1600,900,1440,810,74) if mode=='d' else (720,1280,720,1280,70)
os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':W,'height':H})
    pg.goto('file:///home/claude/work/scene/scene.html'); pg.wait_for_timeout(400)
    idxs=[int(x) for x in only] if only else range(count)
    for i in idxs:
        t=i/(count-1); pg.evaluate(f'setT({t})')
        png=pg.screenshot()
        im=Image.open(io.BytesIO(png)).convert('RGB')
        if (OW,OH)!=(W,H): im=im.resize((OW,OH),Image.LANCZOS)
        im.save(f'{out}/{i+1}.webp','WEBP',quality=Q,method=5)
    b.close()
