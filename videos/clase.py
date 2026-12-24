"""Clases explicativas: bloques con título, dibujo que se arma y puntos clave. Uso: python3 clase.py MODULO muestra|video [ids]"""
import sys,importlib,time,pickle,os,subprocess
import numpy as np,cv2,soundfile as sf
from PIL import ImageDraw
from motor import *
import motor
SR=22050;Y0=330;YP=960
def prepara(L):
    """tiempos: por bloque [ini,fin,[(ini,fin) por punto]]"""
    A=[];t=0;B=[]
    def sil(s):
        nonlocal t
        n=round(s*SR);A.append(np.zeros(n,np.float32));t+=n/SR
    for b in L['bloques']:
        i=t;P=[];sil(.25)
        for p in b['puntos']:
            a,_=tts(p[1]);x=t;A.append(a);t+=len(a)/SR;P.append((x,t));sil(.38)
        sil(.35);B.append((i,t,P))
    sil(.6);B[-1]=(B[-1][0],t,B[-1][2]);return B,np.concatenate(A)
def fondo(L,k,n,cache):
    if (k,n) in cache:return cache[k,n]
    b=L['bloques'][k];im=base(L);d=ImageDraw.Draw(im);N=len(L['bloques'])
    for j in range(N):
        w=1000/N;d.rounded_rectangle((40+j*w,214,40+(j+1)*w-10,224),5,fill=AZUL if j<=k else (212,219,230))
    d.text((40,246),b['titulo'],font=font(58,850),fill=TINTA)
    y=YP;f=font(b.get('letra',58),700)
    for j in range(n+1):
        c=TINTA if j==n or b.get('igual') else (112,121,138);tx,no=b['puntos'][j][0],(b['puntos'][j]+(None,))[2]
        if not tx:continue
        d.ellipse((46,y+22,70,y+46),fill=VERDE if j==n else (170,177,190))
        for l in wrap(d,tx,f,930):d.text((96,y),l,font=f,fill=c);y+=int(f.size*1.28)
        if no:
            for l in wrap(d,no,font(42,600),930):d.text((96,y+2),l,font=font(42,600),fill=GRIS);y+=55
        y+=28
    assert y<1880,(L['id'],k,y)
    cache[k,n]=np.array(im);return cache[k,n]
def cuadro(L,B,T,cache):
    k=max(i for i,b in enumerate(B) if T>=b[0]);i,f,P=B[k];n=max([j for j,p in enumerate(P) if T>=p[0]],default=0)
    fr=fondo(L,k,n,cache).copy();b=L['bloques'][k];els=[]
    def tm(a):
        j=min(int(a),len(P)-1);return P[j][0]+(a-int(a))*(P[j][1]-P[j][0])-i
    for s,a,fx,sw,cx,cy in b['dib']:
        fin=None
        if isinstance(a,tuple):a,fin=a
        if fin and T-i>tm(fin):continue
        els.append((s,tm(a) if a else 0,fx,sw,cx,cy))
    p=panel(els,b.get('fondo','#fbf7ee'),(T-i,1),T);r=fr[Y0:Y0+PH,40:40+PW];p[MASK]=r[MASK];fr[Y0:Y0+PH,40:40+PW]=p
    if T-i<.25 and k:
        a=(T-i)/.25;fr=cv2.addWeighted(cuadro_fin(L,B,k-1,cache),1-a,fr,a,0)
    return fr
def cuadro_fin(L,B,k,cache):
    if ('f',k) not in cache:cache['f',k]=cuadro(L,B,B[k][1]-.001,cache)
    return cache['f',k]
def muestra(L,B,out):
    c={};a=[cv2.resize(cuadro(L,B,b[1]-.05,c),(324,576),interpolation=cv2.INTER_AREA) for b in B]
    while len(a)%4:a.append(np.full_like(a[0],255))
    cv2.imwrite(out,cv2.cvtColor(np.vstack([np.hstack(a[i:i+4]) for i in range(0,len(a),4)]),cv2.COLOR_RGB2BGR))
def rinde(L,B,a,out):
    mu=musica(len(a),SR,[('x',(0,b[1]-b[0]),0) for b in B]);wav=out[:-4]+'.wav';sf.write(wav,np.clip(a*.9+mu*.7,-1,1),SR);tmp=out[:-4]+'.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-c:v','libx264','-preset','veryfast','-crf','21','-threads','1','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
    c={}
    for n in range(round(B[-1][1]*FPS)):p.stdin.write(cuadro(L,B,n/FPS,c).tobytes())
    p.stdin.close();assert p.wait()==0;os.replace(tmp,out);os.remove(wav)
if __name__=='__main__':
    m=importlib.import_module(sys.argv[1]);os.makedirs('salida',exist_ok=True)
    for L in m.D:
        if sys.argv[3:] and L['id'][0] not in sys.argv[3:]:continue
        f=f"salida/{sys.argv[1]}-{L['id']}";t=time.time()
        if sys.argv[2]=='muestra':
            P=prepara(L);pickle.dump(P,open(f+'.pkl','wb'));muestra(L,P[0],f+'.png');print(L['id'],round(P[0][-1][1]),'s',f+'.png',flush=True)
        else:
            P=pickle.load(open(f+'.pkl','rb'));rinde(L,*P,f+'.mp4');print(L['id'],round(time.time()-t),'s de producción',flush=True)
