"""python3 elegir.py AAAA-MM-DD → las 5 preguntas del banco para ese día, una por área, sin repetir mientras queden."""
import json,sys,glob,re,random,datetime,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
h=open(R+'/index.html',encoding='utf-8').read()
def g(n):return json.JSONDecoder().raw_decode(h,re.search(r'const '+n+r'=',h).end())[0]
B=[dict(id=x['id'],area=x['a'],sub=x['s'],tema=x.get('t'),q=x['q'],o=[list(o) for o in x['o']],r=x.get('r')) for x in g('Q')]
for f in sorted(glob.glob(R+'/banco/pack-*.json')):
    for x in json.load(open(f,encoding='utf-8'))['preguntas']:B.append(dict(id=x['id'],area=x['area'],sub=x['subarea'],tema=x.get('tema'),q=x['enunciado'],o=[[o['texto'],o['justificacion']] for o in x['opciones']],r=x.get('referencias')))
d=(datetime.date.fromisoformat(sys.argv[1])-datetime.date(2026,12,24)).days
G={1:['Constitucional','Administrativo','Derechos Humanos'],2:[''],3:[''],4:['Bienes','Obligaciones','Sucesiones','Familia'],5:['Laboral','Mercantil','Tributario','Internacional']}
for a,l in G.items():
    k=l[d%len(l)];p=[x for x in B if int(x['area'])==a and k in x['sub'] and not x['id'].startswith('CV-')]or[x for x in B if int(x['area'])==a]
    random.Random(f'{a}{k}').shuffle(p);print(json.dumps(p[(d//len(l))%len(p)],ensure_ascii=False,indent=1))
