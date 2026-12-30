"""Tarjetas de estudio. Uso, desde la carpeta tarjetas: python3 crear.py MODULO [identificadores]
MODULO es un archivo de esta carpeta con D (lista de temas; modelo: temas_base.py). Por tema crea datos/ID.json, img/ID-mini.png e
img/ID-lamina.png, y actualiza tarjetas.json. El dibujo del caso sale de «dib» (elementos E_, lienzo 340x340) o, en los temas antiguos,
del primer bloque del módulo indicado en «modulo»."""
import sys,os,re,json,importlib,io,base64
A=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[A,os.path.join(A,'..','videos')]
import cairosvg
from PIL import Image
from html import escape as e
S=json.load(open(os.path.join(A,'..','videos','subareas.json'),encoding='utf-8'))
CAMPOS=['caso','pregunta','respuesta','regla','norma','palabras','porque','pasos','compara','error','practica','frase']
def dibujo(b):
    g=''
    for s,a,fx,sw,cx,cy in b['dib']:
        mov=isinstance(a,tuple) and len(a)==3
        if isinstance(a,tuple) and not mov:continue
        g+=s(1) if mov else s
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 340" font-family="Inter,DejaVu Sans,sans-serif"><rect width="340" height="340" fill="{b.get("fondo","#eef2f8")}"/>{g}</svg>'
def png(svg,w):
    o=io.BytesIO();Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_width=w))).convert('RGB').quantize(96,dither=0).save(o,'PNG',optimize=True);return o.getvalue()
CSS='''*{box-sizing:border-box;margin:0}body{width:1080px;font:500 21px/1.42 Inter;color:#141c28;background:#f3f5f9}header{background:#1e3a63;color:#fff;padding:38px 44px 34px}header small{font-size:19px;color:#b9cae4;font-weight:600}h1{font-size:43px;line-height:1.15;margin-top:8px;text-wrap:balance}main{padding:28px 44px;display:grid;gap:22px}section{background:#fff;border-radius:18px;padding:24px 28px}h2{font-size:25px;margin-bottom:12px;color:#1f4e8c}.caso{display:grid;grid-template-columns:300px 1fr;gap:28px;align-items:center}.caso img{width:300px;border-radius:14px}.preg{font-weight:800;font-size:25px;margin-top:14px}.resp{background:#e5f4eb}.resp h2{color:#17794a}.resp p:first-of-type{font-weight:700;font-size:24px}p+p{margin-top:10px}.nor{color:#4d5969;font-size:18px}.dos{display:grid;grid-template-columns:1fr 1fr;gap:18px}ol{list-style:none;padding:0;display:grid;gap:12px}li{display:grid;grid-template-columns:40px 1fr;gap:14px}li i{font:800 20px/40px Inter;background:#1f4e8c;color:#fff;border-radius:50%;height:40px;text-align:center}.cmp>div{border:2px solid #dde3ec;border-radius:14px;padding:18px}.cmp em{display:block;font-style:normal;font-weight:800;color:#1f4e8c;margin:8px 0}.mal{background:#fbe8e6}.mal h2{color:#b0281f}footer{background:#1e3a63;color:#fff;padding:32px 44px;font-size:28px;font-weight:800;line-height:1.3}footer small{display:block;font-size:19px;color:#ffcd5c;margin-bottom:6px}'''
def lamina(d,img):
    p=''.join(f'<li><i>{i+1}</i><div><b>{e(a)}</b><br>{e(b)}</div></li>' for i,(a,b) in enumerate(d['pasos']))
    return f'''<style>{CSS}</style><header><small>{e(d['sub'])} · {e(d['figura'])}</small><h1>{e(d['tema'])}</h1></header><main>
<section class="caso"><img src="{img}"><div><h2>El caso</h2><p>{e(d['caso'])}</p><p class="preg">{e(d['pregunta'])}</p></div></section>
<section class="resp"><h2>La respuesta</h2><p>{e(d['respuesta'])}</p><p>{e(d['regla'])}</p><p class="nor">{e(d['norma'])}</p></section>
<section><h2>Palabras clave</h2>{''.join(f"<p><b>{e(a)}.</b> {e(b)}</p>" for a,b in d['palabras'])}</section>
<section><h2>Por qué existe esta regla</h2>{''.join(f"<p>{e(x)}</p>" for x in d['porque'])}</section>
<section><h2>Cómo se resuelve, paso a paso</h2><ol>{p}</ol></section>
<section><h2>Compara estos dos casos</h2><div class="dos cmp">{''.join(f"<div><p>{e(a)}</p><em>{e(b)}</em><p>{e(c)}</p></div>" for a,b,c in d['compara'])}</div></section>
<section class="mal"><h2>Error frecuente</h2><p><b>{e(d['error'][0])}</b></p><p>{e(d['error'][1])}</p></section></main><footer><small>Para recordar</small>{e(d['frase'])}</footer>'''
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    J=os.path.join(A,'tarjetas.json');X=json.load(open(J,encoding='utf-8')) if os.path.exists(J) else {'tarjetas':[]}
    for q in('img','datos'):os.makedirs(os.path.join(A,q),exist_ok=True)
    with sync_playwright() as pw:
        nav=pw.chromium.launch();pg=nav.new_page(viewport={'width':1080,'height':900})
        for d in importlib.import_module(sys.argv[1]).D:
            n=d['id'];assert re.fullmatch(r'\d{4}-\d\d-\d\d-\d-[a-z0-9-]+',n),n
            if sys.argv[2:] and n not in sys.argv[2:]:continue
            b=d if d.get('dib') else None
            if not b:
                L=next(x for x in importlib.import_module(d['modulo']).D if x['id'].replace('pastilla-','')==n[11:]);b=L['bloques'][0];d['sub']=d.get('sub') or L['sub']
            assert d['sub'] in S,d['sub'];assert len(d['compara'])==2 and len(d['porque'])==2 and 3<=len(d['pasos'])<=4 and len(d['error'])==len(d['practica'])==2,n
            for k in('caso','respuesta','regla'):assert len(d[k].split())<=50,(n,k,'muy largo')
            D=dibujo(b);img='data:image/png;base64,'+base64.b64encode(png(D,720)).decode()
            open(os.path.join(A,'img',n+'-mini.png'),'wb').write(png(D,200))
            pg.set_content('<!doctype html><meta charset="utf-8">'+lamina(d,img));pg.wait_for_timeout(150)
            Image.open(io.BytesIO(pg.screenshot(full_page=True))).convert('RGB').quantize(96,dither=0).save(os.path.join(A,'img',n+'-lamina.png'),optimize=True)
            json.dump({'id':n,'figura':d['figura'],'dibujo':img,**{k:d[k] for k in CAMPOS}},open(os.path.join(A,'datos',n+'.json'),'w',encoding='utf-8'),ensure_ascii=False)
            X['tarjetas']=[c for c in X['tarjetas'] if c['id']!=n]+[dict(id=n,tema=d['tema'],figura=d['figura'],area=S[d['sub']],sub=d['sub'],fecha=n[:10])]
            print(n,os.path.getsize(os.path.join(A,'img',n+'-lamina.png'))//1024,'KB',flush=True)
        nav.close()
    json.dump(X,open(J,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
