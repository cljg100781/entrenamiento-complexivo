"""python3 publicar.py MODULO AAAA-MM-DD → comprime los videos de salida/ y los agrega a la sección Clases del simulador."""
import sys,importlib,json,os,subprocess,re
A=os.path.dirname(os.path.abspath(__file__));D=os.path.join(A,'clases');os.makedirs(D,exist_ok=True)
mod,f=sys.argv[1:3];assert re.fullmatch(r'\d{4}-\d\d-\d\d',f)
J=os.path.join(A,'clases.json');X=json.load(open(J,encoding='utf-8')) if os.path.exists(J) else {'clases':[]}
S=json.load(open(os.path.join(A,'subareas.json'),encoding='utf-8'))
tot=sum(os.path.getsize(os.path.join(D,x)) for x in os.listdir(D))
if tot>800e6:sys.exit('ALTO: la carpeta de clases supera 800 MB y el sitio admite 1 GB. Avisa a Germán.')
for L in importlib.import_module(mod).D:
    assert L.get('sub') in S,(L['id'],'falta «sub» o no existe en subareas.json')
    o=f"salida/{mod}-{L['id']}.mp4"
    if not os.path.exists(o):print('sin video:',o);continue
    n=f"{f}-{L['id']}";v=os.path.join(D,n+'.mp4')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',o,'-vf','fps=24,scale=720:1280:flags=lanczos','-c:v','libx264','-preset','slow','-tune','animation','-crf','31','-pix_fmt','yuv420p','-g','96','-c:a','aac','-ac','1','-b:a','48k','-movflags','+faststart',v],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(L.get('mini',6)),'-i',o,'-frames:v','1','-vf',f"crop=1000:588:40:{392 if L.get('pastilla') else 330},scale=320:-2",'-q:v','5',v[:-4]+'.jpg'],check=True)
    d=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout))
    X['clases']=[c for c in X['clases'] if c['id']!=n]+[dict(id=n,tema=L['tema'],area=S[L['sub']],sub=L['sub'],bloques=[b['titulo'] for b in L['bloques']],dur=d,fecha=f)]
    print(n,round(os.path.getsize(v)/1e6,2),'MB',d,'s')
json.dump(X,open(J,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
