"""Pastillas jurídicas: una duda, su razón de ser y cómo razonarla. Uso: python3 pastilla.py MODULO muestra|video [ids]
Cada bloque: paso (nombre corto), titulo (pregunta o idea), dib (dibujo de 340x340 que se anima) y voz (frases; *así* resalta).
En dib, el tiempo es el índice de la frase más la fracción (1.5 = mitad de la segunda). Un dibujo puede ser una función
f(u) con u de 0 a 1: se redibuja en cada cuadro; su momento va como (inicio, fin, 'mov') y al terminar se queda en f(1)."""
import sys,importlib,time,pickle,os,subprocess,re,math
import numpy as np,cv2,cairosvg,soundfile as sf
from PIL import Image,ImageDraw
from motor import font,wrap,ease,back,musica,W,H,FPS,FONDO,TINTA,AZUL,GRIS
SR=22050;PX,PY,PN=40,392,1000;NAR=(255,205,92)
m=Image.new('L',(PN,PN),0);ImageDraw.Draw(m).rounded_rectangle((0,0,PN-1,PN-1),36,fill=255);MASK=np.array(m)<128
lim=lambda s:s.replace('*','')
_k=None
def tts(txt):
    """voz del maestro: Kokoro em_alex, más grave y pausada (se estira un 9 %)"""
    global _k
    import motor;from scipy.signal import resample_poly
    if _k is None:
        from kokoro_onnx import Kokoro
        _k=Kokoro(motor.KD+'/kokoro-v1.0.onnx',motor.KD+'/voices-v1.0.bin')
    a,sr=_k.create(txt,voice='em_alex',speed=1.0,lang='es-419');assert sr==24000
    a=resample_poly(a,147*109,160*100).astype(np.float32);return a/max(.01,np.abs(a).max())*.85,SR
def maestro(boca,ojo):
    """rostro del profesor, en 200x200"""
    o=''.join(f'<circle cx="{x}" cy="88" r="{4.5 if ojo else 0}" fill="#22304a"/>'+('' if ojo else f'<path d="M{x-6} 89H{x+6}" stroke="#22304a" stroke-width="3" stroke-linecap="round"/>')+f'<circle cx="{x}" cy="88" r="17" fill="none" stroke="#22304a" stroke-width="4"/>' for x in(78,122))
    b=(f'<ellipse cx="100" cy="129" rx="{11+boca}" ry="{2+boca*3}" fill="#7d2f22"/>' if boca else '<path d="M88 127Q100 136 112 127" fill="none" stroke="#7d2f22" stroke-width="4" stroke-linecap="round"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><circle cx="100" cy="100" r="98" fill="#cfe3f2"/><clipPath id="c"><circle cx="100" cy="100" r="98"/></clipPath><g clip-path="url(#c)"><path d="M24 212C26 160 62 152 100 152S174 160 176 212Z" fill="#7a4a2c"/><path d="M78 153L100 178L122 153Z" fill="#fff"/><path d="M100 168l-20 -10v20ZM100 168l20 -10v20Z" fill="#b0281f"/><rect x="86" y="132" width="28" height="26" fill="#b97f59"/><ellipse cx="100" cy="94" rx="47" ry="53" fill="#c98d66"/><path d="M52 92C40 42 74 26 100 28S160 42 148 92C146 66 128 56 100 56S54 66 52 92Z" fill="#e6e8ee"/><path d="M70 112C78 104 92 108 100 113C108 108 122 104 130 112C120 122 108 119 100 117C92 119 80 122 70 112Z" fill="#e6e8ee"/><path d="M95 88H105" stroke="#22304a" stroke-width="4"/><path d="M66 66Q78 60 90 66M110 66Q122 60 134 66" stroke="#cfd3dc" stroke-width="6" fill="none" stroke-linecap="round"/>{o}{b}</g></svg>'''
def cara(boca,ojo,cache):
    if ('m',boca,ojo) not in cache:cache['m',boca,ojo]=cv2.cvtColor(cv2.imdecode(np.frombuffer(cairosvg.svg2png(bytestring=maestro(boca,ojo).encode(),output_width=210,output_height=210),np.uint8),-1),cv2.COLOR_BGRA2RGBA).astype(np.float32)
    return cache['m',boca,ojo]
def trozos(s):
    """subtítulos de hasta 15 palabras, cortados en comas o puntos cuando se puede"""
    out=[]
    for o in re.split(r'(?<=[.?!;])\s+',s):
        p=o.split()
        while len(p)>15:
            c=[i for i in range(6,15) if p[i-1][-1] in ',;:']
            k=c[-1] if c else min(13,math.ceil(len(p)/2));out.append(' '.join(p[:k]));p=p[k:]
        if p:out.append(' '.join(p))
    r=[];ab=False
    for o in out: # un resaltado que cruza dos trozos se cierra y se vuelve a abrir
        x=('*' if ab else '')+o;ab=x.count('*')%2==1;r.append(x+('*' if ab else ''))
    return r
def prepara(L):
    A=[];t=0;B=[]
    def sil(s):
        nonlocal t
        n=round(s*SR);A.append(np.zeros(n,np.float32));t+=n/SR
    for b in L['bloques']:
        i=t;P=[];sil(.3)
        for v in b['voz']:
            a,_=tts(lim(v));x=t;A.append(a);t+=len(a)/SR;P.append((x,t));sil(1.0 if v.rstrip('*').endswith('?') else .55)  # tras una pregunta, tiempo para pensar
        sil(.45);B.append((i,t,P))
    sil(1);B[-1]=(B[-1][0],t,B[-1][2]);return B,np.concatenate(A)
def marco(L,k,cache):
    if k in cache:return cache[k]
    b=L['bloques'][k];im=Image.new('RGB',(W,H),FONDO);d=ImageDraw.Draw(im);N=len(L['bloques'])
    d.rectangle((0,0,W,138),fill=AZUL);d.text((40,22),'PASTILLA JURÍDICA · '+L['area'].upper(),font=font(28,650),fill=(178,196,224));d.text((40,64),L['tema'],font=font(46,800),fill='white')
    for j in range(N):
        w=1000/N;d.rounded_rectangle((40+j*w,160,40+(j+1)*w-10,170),5,fill=AZUL if j<=k else (212,219,230))
    d.text((40,188),f"{k+1}. {b['paso']}".upper(),font=font(32,800),fill=(176,96,20))
    z=56;ls=wrap(d,b['titulo'],font(z,850),1000)
    if len(ls)>2:z=48;ls=wrap(d,b['titulo'],font(z,850),1000)
    assert len(ls)<3,(L['id'],k,'título largo')
    for j,l in enumerate(ls):d.text((40,234+j*z*1.22),l,font=font(z,850),fill=TINTA)
    assert d.textlength(L['tema'],font=font(46,800))<1005,(L['id'],'tema largo')
    cache[k]=np.array(im);return cache[k]
def sub(fr,s,cache):
    if ('s',s) not in cache:
        im=Image.new('RGB',(W,440),(24,38,66));d=ImageDraw.Draw(im);f=font(54,750);ls=[];c=[];w=0;on=False;e=d.textlength(' ',font=f)
        for p in re.sub(r'\*',' * ',s).split():
            if p=='*':on=not on;continue
            if p in '.,;:?!' and c:c[-1]=(c[-1][0]+p,c[-1][1]);continue
            if c and c[-1][0][-1] in '¿¡«':p=c[-1][0]+p;w-=d.textlength(c[-1][0],font=f)+e;c.pop()
            q=d.textlength(p,font=f)
            if w+q>790 and c:ls.append(c);c=[];w=0
            c.append((p,on));w+=q+e
        ls.append(c);assert len(ls)<7,s
        y=215-len(ls)*36
        for l in ls:
            x=250+(800-sum(d.textlength(p,font=f) for p,_ in l)-e*(len(l)-1))/2
            for p,o in l:d.text((x,y),p,font=f,fill=NAR if o else 'white');x+=d.textlength(p,font=f)+e
            y+=72
        cache['s',s]=np.array(im)
    fr[1480:]=cache['s',s]
    return fr
def cuadro(L,B,T,cache,au=None):
    k=max(i for i,b in enumerate(B) if T>=b[0]);i,f,P=B[k];b=L['bloques'][k];n=max([j for j,p in enumerate(P) if T>=p[0]],default=0)
    fr=marco(L,k,cache).copy();g=''
    def tm(a):
        j=min(int(a),len(P)-1);return P[j][0]+(a-int(a))*(P[j][1]-P[j][0])
    for s,a,fx,sw,cx,cy in b['dib']:
        fin=None;mov=isinstance(a,tuple) and len(a)==3
        if isinstance(a,tuple):a,fin=a[:2]
        t0=tm(a) if a else i
        if fin and not mov and T>tm(fin):continue
        if mov:
            if T<t0:continue
            s=s(min(1,(T-t0)/max(.1,tm(fin)-t0)));q=1
        else:q=(T-t0)/.5 if a else 1
        if q<=0:continue
        tr=''
        if q<1:
            e=ease(q)
            if fx=='izq':tr=f'translate({-(1-e)*160:.1f} 0)'
            elif fx=='der':tr=f'translate({(1-e)*160:.1f} 0)'
            elif fx=='pop':z=max(.01,back(q));tr=f'translate({cx} {cy}) scale({z:.3f}) translate({-cx} {-cy})'
        if sw:tr+=f' rotate({sw*math.sin(T*2.4+cx):.2f} {cx} {cy})'
        g+=f'<g transform="{tr}" opacity="{min(1,q*2):.2f}">{s}</g>'
    x=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 340" font-family="Inter,DejaVu Sans,sans-serif"><rect width="340" height="340" fill="{b.get("fondo","#fbf7ee")}"/>{g}</svg>'
    if x!=cache.get('x'):cache['x']=x;cache['p']=cv2.cvtColor(cv2.imdecode(np.frombuffer(cairosvg.svg2png(bytestring=x.encode(),output_width=PN,output_height=PN),np.uint8),1),cv2.COLOR_BGR2RGB)
    p=cache['p'].copy();r=fr[PY:PY+PN,PX:PX+PN];p[MASK]=r[MASK];fr[PY:PY+PN,PX:PX+PN]=p
    c=trozos(b['voz'][n]);z=[len(lim(q))+4 for q in c];u=min(.999,max(0,(T-P[n][0])/(P[n][1]-P[n][0])))*sum(z);j=0
    while u>=z[j] and j<len(c)-1:u-=z[j];j+=1
    sub(fr,c[j],cache);boca=0
    if au is not None:
        i0=int(T*SR);e=float(np.sqrt(np.mean(au[i0:i0+900]**2))) if i0+900<len(au) else 0;boca=0 if e<.02 else 1 if e<.07 else 2 if e<.13 else 3
    f=cara(boca,T%4.1>.14,cache);al=f[...,3:]/255;z=fr[1595:1805,22:232];fr[1595:1805,22:232]=(f[...,:3]*al+z*(1-al)).astype(np.uint8);return fr
def muestra(L,B,out):
    """tres momentos por bloque: así se revisa también lo que aparece a mitad de la explicación"""
    c={};a=[cv2.resize(cuadro(L,B,b[0]+(b[1]-b[0])*x,c),(270,480),interpolation=cv2.INTER_AREA) for b in B for x in(.35,.7,.99)]
    while len(a)%6:a.append(np.full_like(a[0],255))
    cv2.imwrite(out,cv2.cvtColor(np.vstack([np.hstack(a[i:i+6]) for i in range(0,len(a),6)]),cv2.COLOR_RGB2BGR))
def rinde(L,B,a,out):
    mu=musica(len(a),SR,[('x',(0,b[1]-b[0]),0) for b in B]);wav=out[:-4]+'.wav';sf.write(wav,np.clip(a*.9+mu*.5,-1,1),SR);tmp=out[:-4]+'.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-c:v','libx264','-preset','veryfast','-crf','21','-threads','1','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
    c={}
    for n in range(round(B[-1][1]*FPS)):p.stdin.write(cuadro(L,B,n/FPS,c,a).tobytes())
    p.stdin.close();assert p.wait()==0;os.replace(tmp,out);os.remove(wav)
if __name__=='__main__':
    M=importlib.import_module(sys.argv[1]);os.makedirs('salida',exist_ok=True)
    for L in M.D:
        if sys.argv[3:] and L['id'][0] not in sys.argv[3:]:continue
        f=f"salida/{sys.argv[1]}-{L['id']}";t=time.time();v=[b['voz'] for b in L['bloques']];G=f+'.pkl'
        X=pickle.load(open(G,'rb')) if os.path.exists(G) else None
        if not X or X[0]!=v:X=(v,prepara(L));pickle.dump(X,open(G,'wb'))  # la voz solo se rehace si cambió el texto
        if sys.argv[2]=='muestra':muestra(L,X[1][0],f+'.png');print(L['id'],round(X[1][0][-1][1]),'s',f+'.png',flush=True)
        else:rinde(L,*X[1],f+'.mp4');print(L['id'],round(time.time()-t),'s de producción',flush=True)
