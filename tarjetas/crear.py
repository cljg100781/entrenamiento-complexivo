"""Tarjetas visuales. Uso, desde la carpeta tarjetas: python3 crear.py MODULO AAAA-MM-DD [números]
MODULO está en ../videos (pastillas2 a pastillas5) o en esta carpeta (tarjetas6 en adelante), con la misma estructura:
D=[dict(id,sub,area,tema,bloques=[7 bloques con paso,titulo,dib,voz,fondo,clave])]. No se hace audio ni video.
Por tema crea tres archivos: datos/ID.json (textos y los siete dibujos), img/ID-mini.png e img/ID-lamina.png; y actualiza tarjetas.json."""
import sys,os,re,json,importlib,io,base64
A=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[A,os.path.join(A,'..','videos')]
import cairosvg
from PIL import Image,ImageDraw
from motor import font,ease
from textos import T
# En la tarjeta 5 el simulador muestra primero la pregunta (antes de «||») y, al tocar, el dibujo y la respuesta.
FT='font-family="Inter,DejaVu Sans,sans-serif"'
_d=ImageDraw.Draw(Image.new('RGB',(9,9)));esc=lambda s:s.replace('&','&amp;').replace('<','&lt;')
def dibujo(b,T=99):
    """el dibujo del bloque, quieto, en el momento T (índice de frase + fracción)"""
    g=''
    for s,a,fx,sw,cx,cy in b['dib']:
        fin=None;mov=isinstance(a,tuple) and len(a)==3
        if isinstance(a,tuple):a,fin=a[:2]
        if a and T<=a or fin and not mov and T>fin:continue
        g+=s(min(1,(T-a)/max(.01,fin-a))) if mov else s
    return f'<rect width="340" height="340" fill="{b.get("fondo","#fbf7ee")}"/>'+g
def png(svg,w,o):
    o=o or io.BytesIO();Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_width=w))).convert('RGB').quantize(96,dither=0).save(o,'PNG',optimize=True);return o
def lineas(s,w,z,b=500):
    """parte el texto en líneas y conserva *lo resaltado*"""
    L=[];c=[];n=0;on=False;f=font(z*4,b);fb=font(z*4,800);e=_d.textlength(' ',font=f)/4
    for p in re.sub(r'\*',' * ',s).split():
        if p=='*':on=not on;continue
        if c and re.fullmatch(r'[.,;:?!»)]+',p):c[-1]=(c[-1][0]+p,c[-1][1]);continue
        q=_d.textlength(p,font=fb if on else f)/4
        if c and n+q>w:L.append(c);c=[];n=0
        c.append((p,on));n+=q+e
    return L+[c]
def texto(x,y,s,w,z=14.5,col='#22304a',res='#1f4e8c',lh=1.36,b=500):
    L=lineas(s,w,z,b);return ''.join(f'<text x="{x}" y="{y+i*z*lh:.1f}" font-size="{z}" fill="{col}" font-weight="{b}">'+' '.join(f'<tspan font-weight="800" fill="{res}">{esc(p)}</tspan>' if o else esc(p) for p,o in l)+'</text>' for i,l in enumerate(L)),len(L)*z*lh
def lamina(L,C):
    W=784;y=150;s=''
    t,_=texto(32,96,L['tema'],720,32,'#fff','#fff',b=800)
    s+=f'<rect width="{W}" height="126" fill="#1e3a63"/><text x="32" y="48" font-size="15" font-weight="700" fill="#b2c4e0">{esc((L["area"]+" · "+L["sub"]).upper() if L["area"]!=L["sub"] else L["sub"].upper())}</text>'+t
    for f in range(3):
        alto=0;fila=''
        for k in (0,1):
            i=f*2+k;b=L['bloques'][i];x=32+k*380
            a,ha=texto(x,y+38,b['titulo'],340,17.5,lh=1.22,b=800)
            c,hc=texto(x,y+84+340+24,C[i].replace('||',' '),340,14.5)
            fila+=f'<text x="{x}" y="{y+14}" font-size="13.5" font-weight="800" fill="#b06014">{i+1}. {esc(b["paso"]).upper()}</text>{a}<svg x="{x}" y="{y+84-10}" width="340" height="340" viewBox="0 0 340 340"><clipPath id="r{i}"><rect width="340" height="340" rx="14"/></clipPath><g clip-path="url(#r{i})">{dibujo(b)}</g></svg>{c}'
            alto=max(alto,84+340+24+hc)
        s+=fila;y+=alto+22
    b=L['bloques'][6];c,_=texto(420,y+150,C[6],320,19,'#fff','#ffcd5c',lh=1.4,b=700)
    s+=f'<rect y="{y}" width="{W}" height="380" fill="#1e3a63"/><svg x="32" y="{y+20}" width="340" height="340" viewBox="0 0 340 340">{dibujo(b)}</svg><text x="420" y="{y+110}" font-size="13.5" font-weight="800" fill="#ffcd5c">7. {esc(b["paso"]).upper()}</text>{c}'
    H=round(y+380);return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" {FT}><rect width="{W}" height="{H}" fill="#f7f8fb"/>{s}</svg>'
if __name__=='__main__':
    mod,f=sys.argv[1:3];assert re.fullmatch(r'\d{4}-\d\d-\d\d',f)
    S=json.load(open(os.path.join(A,'..','videos','subareas.json'),encoding='utf-8'));J=os.path.join(A,'tarjetas.json')
    X=json.load(open(J,encoding='utf-8')) if os.path.exists(J) else {'tarjetas':[]}
    for d in('img','datos'):os.makedirs(os.path.join(A,d),exist_ok=True)
    for L in importlib.import_module(mod).D:
        if sys.argv[3:] and L['id'].split('-')[0] not in sys.argv[3:]:continue
        k=re.sub(r'^\d+-(pastilla-)?','',L['id']);n=f"{f}-{L['id'].replace('pastilla-','')}";B=L['bloques']
        C=[b.get('clave') for b in B] if B[0].get('clave') else T[k]
        assert len(B)==len(C)==7 and '||' in C[4],(L['id'],'faltan claves');assert L['sub'] in S,L['sub']
        for c in C:assert c.count('*')%2==0 and all(len(p.split())<=36 for p in c.split('||')),(L['id'],c)
        o=lambda q:os.path.join(A,'img',f'{n}-{q}.png');m=lambda g:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 340" {FT}>{g}</svg>'
        I=['data:image/png;base64,'+base64.b64encode(png(m(dibujo(b)),800,None).getvalue()).decode() for b in B];png(m(dibujo(B[1])),200,o('mini'))
        png(lamina(L,C),1176,o('lamina'))
        json.dump({'id':n,'pasos':[dict(p=b['paso'],t=b['titulo'],c=c,x=b['voz'],g=g) for b,c,g in zip(B,C,I)]},open(os.path.join(A,'datos',n+'.json'),'w',encoding='utf-8'),ensure_ascii=False)
        X['tarjetas']=[c for c in X['tarjetas'] if c['id']!=n]+[dict(id=n,tema=L['tema'],area=S[L['sub']],sub=L['sub'],fecha=f)]
        print(n,(sum(map(len,I))+os.path.getsize(o('lamina')))//1024,'KB',flush=True)
    json.dump(X,open(J,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
