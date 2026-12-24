import sys,math,io,subprocess,os,json,re
import numpy as np,cv2,cairosvg,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,30
KD=os.environ.get('KOKORO','/home/claude/tts')
FN='/usr/share/fonts/opentype/inter/Inter-%s.otf'
def font(s,b=700):return ImageFont.truetype(FN%('Medium' if b<550 else 'SemiBold' if b<700 else 'Bold' if b<800 else 'ExtraBold'),s)
_t=None
def tts(txt):
    """Kokoro, voz em_alex; la salida se lleva a 22050 Hz"""
    global _t
    if _t is None:
        from kokoro_onnx import Kokoro
        _t=Kokoro(KD+'/kokoro-v1.0.onnx',KD+'/voices-v1.0.bin')
    from scipy.signal import resample_poly
    s,sr=_t.create(txt,voice='em_alex',speed=1.0,lang='es-419');assert sr==24000
    s=resample_poly(s,147,160).astype(np.float32)
    return s/max(.01,np.abs(s).max())*.85,22050
def wrap(d,t,f,w):
    L=[];c=''
    for p in t.split():
        n=(c+' '+p).strip()
        if d.textlength(n,font=f)>w and c:L.append(c);c=p
        else:c=n
    return L+[c]
def ease(x):x=min(1,max(0,x));return 1-(1-x)**3
def back(x):
    x=min(1,max(0,x));return 1+2.2*(x-1)**3+1.2*(x-1)**2
PW,PH=1000,588
def panel(els,bg,u,t):
    """els: (svg,inicio 0..1,efecto,vaivén,cx,cy)"""
    b=''
    for svg,at,fx,sw,cx,cy in els:
        fin=None
        if isinstance(at,tuple):at,fin=at
        if fin and u[0]>fin*u[1]:continue
        k=(u[0]-at*u[1])/.55 if at else 1
        if k<=0:continue
        tr=''
        if k<1:
            e=ease(k)
            if fx=='izq':tr=f'translate({-(1-e)*200:.1f} 0)'
            elif fx=='der':tr=f'translate({(1-e)*200:.1f} 0)'
            elif fx=='pop':s=max(.01,back(k));tr=f'translate({cx} {cy}) scale({s:.3f}) translate({-cx} {-cy})'
        if sw:tr+=f' rotate({sw*math.sin(t*2.6+cx):.2f} {cx} {cy})'
        b+=f'<g transform="{tr}" opacity="{min(1,k*2):.2f}">{svg}</g>'
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 200" font-family="Inter,DejaVu Sans,sans-serif"><rect width="340" height="200" fill="{bg}"/>{b}</svg>'
    im=cairosvg.svg2png(bytestring=s.encode(),output_width=PW,output_height=PH)
    return cv2.cvtColor(cv2.imdecode(np.frombuffer(im,np.uint8),1),cv2.COLOR_BGR2RGB)
m=Image.new('L',(PW,PH),0);ImageDraw.Draw(m).rounded_rectangle((0,0,PW-1,PH-1),34,fill=255);MASK=np.array(m)<128
FONDO=(244,246,250);TINTA=(28,36,52);AZUL=(30,58,99);VERDE=(23,121,74);ROJO=(176,40,31);GRIS=(98,108,126)
def base(L):
    im=Image.new('RGB',(W,H),FONDO);d=ImageDraw.Draw(im);d.rectangle((0,0,W,200),fill=AZUL)
    d.text((40,52),L['area'].upper(),font=font(30,600),fill=(178,196,224));d.text((40,98),L['tema'],font=font(50,800),fill='white');return im
def opciones(im,L,estado,y0=880,cual=None):
    d=ImageDraw.Draw(im);f=font(46,650);y=y0
    for i in L['orden']:
        o=L['op'][i][0];ls=wrap(d,o,f,790);h=len(ls)*60+56;ok=i==0
        fill,txt,ln='white',TINTA,(214,220,230)
        if estado=='r':fill,txt,ln=((226,244,234),TINTA,VERDE) if ok else ('white',(150,157,170),(226,230,237))
        if estado=='t' and cual==i:fill,txt,ln=(252,231,229),TINTA,ROJO
        elif estado=='t':txt=(150,157,170);ln=(226,230,237)
        d.rounded_rectangle((40,y,1040,y+h),24,fill=fill,outline=ln,width=4)
        k='ABCD'[L['orden'].index(i)];c=VERDE if estado=='r' and ok else ROJO if estado=='t' and cual==i else AZUL if estado=='q' else (170,177,190)
        d.ellipse((66,y+h/2-30,126,y+h/2+30),fill=c);d.text((96,y+h/2),k,font=font(34,800),fill='white',anchor='mm')
        for j,l in enumerate(ls):d.text((156,y+27+j*60),l,font=f,fill=txt)
        y+=h+20
    return y
def subt(im,t,y=890,s=60,c=TINTA,b=750):
    d=ImageDraw.Draw(im);f=font(s,b)
    for l in wrap(d,t,f,960):d.text((60,y),l,font=f,fill=c);y+=int(s*1.36)
    return y
def frases(t):
    # subtítulos por grupos cortos
    out=[]
    for o in re.split(r'(?<=[.?!:»])\s+',t):
        p=o.split()
        n=max(1,math.ceil(len(p)/13));k=math.ceil(len(p)/n)
        out+=[' '.join(p[i:i+k]) for i in range(0,len(p),k)]
    return out
LET=['a','be','ce','de']
def plan(L):
    """Devuelve escenas [(tipo,dur,datos)] y la pista de voz"""
    S=[];A=[];sr0=22050
    def di(voz,extra=.35):
        a,sr=tts(voz);assert sr==sr0,sr
        A.append(a);A.append(np.zeros(round(extra*sr0),np.float32));return (len(a)/sr0,len(a)/sr0+extra)
    for i,(visto,voz) in enumerate(L['historia']):S.append(('h',di(voz or visto),dict(i=i,t=visto)))
    S.append(('q',di(L['preg'][1] or L['preg'][0],.2),dict(n=0)))
    for i in L['orden']:S.append(('o',di('Opción '+LET[L['orden'].index(i)]+'. '+(L['op'][i][2] or L['op'][i][0]),.15),dict()))
    A.append(np.zeros(5*sr0,np.float32));S.append(('c',(5,5),{}))
    S.append(('r',di('La respuesta es la '+LET[L['orden'].index(0)]+'. '+L['porque'][1],.45),dict(t=L['porque'][0])))
    for i in L['orden']:
        if i:S.append(('t',di(L['op'][i][1][1] or L['op'][i][1][0],.3),dict(i=i,t=L['op'][i][1][0])))
    S.append(('f',di(L['frase'][1] or L['frase'][0],1.6),dict(t=L['frase'][0])))
    # ajustar a cuadros enteros
    return S,np.concatenate(A)
def musica(n,sr,S):
    t=np.arange(n)/sr;y=np.zeros(n,np.float32);ac=[(110,164.8,196,261.6),(87.3,130.8,164.8,220),(130.8,164.8,196,246.9),(98,146.8,174.6,246.9)];d=int(4*sr)
    for k in range(0,n,d):
        e=min(n,k+d+sr//2);tt=np.arange(e-k)/sr;env=np.minimum(1,tt/1.1)*np.minimum(1,np.maximum(0,(4.5-tt)/1.1))
        for f in ac[(k//d)%4]:y[k:e]+=(np.sin(2*np.pi*f*tt)+.35*np.sin(2*np.pi*f*1.004*tt)*1)*env*.018
    p=0
    for tp,(v,du),_ in S:
        if tp=='c':
            for j in range(5):
                a=int((p+j)*sr);m=int(.07*sr);tt=np.arange(m)/sr;y[a:a+m]+=.25*np.sin(2*np.pi*(880 if j<4 else 1175)*tt)*np.exp(-tt*55)
        if tp=='r':
            a=int(p*sr);m=int(.5*sr);tt=np.arange(m)/sr;y[a:a+m]+=.12*(np.sin(2*np.pi*659*tt)+np.sin(2*np.pi*988*tt))*np.exp(-tt*8)
        p+=du
    fo=min(n,sr);y[-fo:]*=np.linspace(1,0,fo);return y
def dibuja(L,S,ini,k,tt,cache):
    """Cuadro en la escena k, a tt segundos de su inicio"""
    tp,(v,du),D=S[k];T=ini[k]+tt
    hist=[i for i,s in enumerate(S) if s[0]=='h'];ph=None
    if tp=='h':
        h0=ini[0];tot=ini[len(hist)]-h0;ph=(L['escena'],L['fondo'],(T-h0,tot))
        fr=frases(D['t']);n=sum(map(len,fr));x=min(.999,tt/v)*n;j=0
        while x>=len(fr[j]) and j<len(fr)-1:x-=len(fr[j]);j+=1
        key=(k,j)
        if key not in cache:im=base(L);subt(im,fr[j],930,84,b=800);cache[key]=np.array(im)
    elif tp in'qoc':
        qi=[i for i,s in enumerate(S) if s[0]=='q'][0];no=k-qi if tp=='o' else (4 if tp=='c' else 0);seg=math.ceil(du-tt) if tp=='c' else 0
        key=('q',no,seg)
        if key not in cache:
            im=base(L);y=subt(im,L['preg'][0],260,72,b=800)+40
            L2=dict(L);im2=im.copy();opciones(im2,L,'q',y0=max(y,620))
            # opciones que aún no se leen quedan fuera
            d=ImageDraw.Draw(im2);f=font(46,650);yy=max(y,620)
            for a,i in enumerate(L['orden']):
                h=len(wrap(d,L['op'][i][0],f,790))*60+56
                if a>=no:d.rectangle((0,yy-4,W,H),fill=FONDO);break
                yy+=h+20
            if tp=='c':
                d.ellipse((440,1560,640,1760),fill=AZUL);d.text((540,1660),str(seg),font=font(104,800),fill='white',anchor='mm');d.text((540,1812),'Contesta antes de que termine',font=font(36,600),fill=GRIS,anchor='mm')
            cache[key]=np.array(im2)
    elif tp in 'rf':
        r0=[i for i,s in enumerate(S) if s[0]=='r'][0]
        ph=(L['regla'],L.get('fondor','#fbf7ee'),(tt,du) if tp=='r' else (99,1));key=(tp,)
        if key not in cache:
            im=base(L)
            if tp=='r':
                y=opciones_correcta(im,L);subt(im,D['t'],y+40,60,b=650)
            else:
                d=ImageDraw.Draw(im);d.text((60,900),'NO LO OLVIDES',font=font(34,800),fill=VERDE);y=subt(im,D['t'],970,84,b=850);subt(im,L['norma'],y+36,44,GRIS,650)
                d.text((60,1810),'Personaje ficticio · Material de estudio',font=font(28,500),fill=GRIS)
            cache[key]=np.array(im)
    else:
        key=(k,)
        if key not in cache:
            im=base(L);d=ImageDraw.Draw(im);d.text((60,250),'Las trampas',font=font(60,850),fill=TINTA);y=opciones(im,L,'t',360,D['i']);subt(im,D['t'],y+50,66,b=750);cache[key]=np.array(im)
    fr=cache[key].copy()
    if ph:
        p=panel(ph[0],ph[1],ph[2],T);r=fr[250:250+PH,40:40+PW];p[MASK]=r[MASK];fr[250:250+PH,40:40+PW]=p
    if tt<.2 and tp in 'qrtf' and cache.get('ult') is not None:fr=cv2.addWeighted(cache['ult'],1-tt/.2,fr,tt/.2,0)
    return fr
def opciones_correcta(im,L):
    d=ImageDraw.Draw(im);f=font(44,750);ls=wrap(d,L['op'][0][0],f,790);h=len(ls)*56+44;y=880
    d.rounded_rectangle((40,y,1040,y+h),24,fill=(226,244,234),outline=VERDE,width=5);d.ellipse((66,y+h/2-32,130,y+h/2+32),fill=VERDE);d.text((98,y+h/2),'ABCD'[L['orden'].index(0)],font=font(36,800),fill='white',anchor='mm')
    for j,l in enumerate(ls):d.text((160,y+22+j*56),l,font=f,fill=TINTA)
    return y+h
def prepara(L):
    S,a=plan(L);ini=[0]
    for s in S:ini.append(ini[-1]+s[1][1])
    return S,a,ini
def muestra(L,P,out):
    S,a,ini=P;ims=[];v=set()
    for k,s in enumerate(S):
        if s[0]=='o' and S[k+1][0]=='o' or s[0] in v and s[0]=='t':continue
        v.add(s[0]);ims.append(cv2.resize(dibuja(L,S,ini,k,s[1][1]*.93,{}),(270,480),interpolation=cv2.INTER_AREA))
    cv2.imwrite(out,cv2.cvtColor(np.hstack(ims),cv2.COLOR_RGB2BGR))
def rinde(L,P,out):
    S,a,ini=P;sr=22050;mx=a*.9;mu=musica(len(a),sr,S);mix=np.clip(mx+mu,-1,1);wav=out[:-4]+'.wav';sf.write(wav,mix,sr)
    tmp=out[:-4]+'.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-c:v','libx264','-preset','veryfast','-crf','21','-threads','1','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
    N=round(ini[-1]*FPS);k=0;c={};last=None
    for n in range(N):
        T=n/FPS
        while k<len(S)-1 and T>=ini[k+1]:k+=1;c['ult']=last
        last=dibuja(L,S,ini,k,T-ini[k],c);p.stdin.write(last.tobytes())
    p.stdin.close();assert p.wait()==0;os.replace(tmp,out);os.remove(wav)
