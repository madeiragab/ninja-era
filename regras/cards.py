# gera imagens/cards/<livro>.webp = captura da capa real de cada livro (usada nos cards da página inicial)
from playwright.sync_api import sync_playwright
from PIL import Image
import io
L={'1':'manual-do-ninja.html','2':'livro-de-jutsus.html','3':'livro-arsenal.html','4':'livro-inimigos.html','5':'livro-mestre.html'}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe')
    pg=b.new_page(viewport={'width':900,'height':1250},device_scale_factor=1.2)
    for k,f in L.items():
        pg.goto('http://localhost:8768/'+f); pg.wait_for_timeout(700)
        im=Image.open(io.BytesIO(pg.locator('header.capa').screenshot()))
        im.convert('RGB').save(f'imagens/cards/{k}.webp',quality=85); print(k,im.size)
    b.close()
