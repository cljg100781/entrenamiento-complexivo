import math
INK='#22304a'
def svg(bg,body,h=200): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 {h}" width="680" height="{h*2}" font-family="system-ui,Roboto,Arial,sans-serif"><rect width="340" height="{h}" fill="{bg}"/>{body}</svg>'
def R(x,y,w,h,f,r=0,e=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {e}/>'
def C(x,y,r,f,e=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
def P(d,f='none',s='none',w=0,e=''): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
def T(x,y,t,s=12,f=INK,a='middle',b=700): return f'<text x="{x}" y="{y}" font-size="{s}" fill="{f}" text-anchor="{a}" font-weight="{b}">{t}</text>'
def G(x,y,k,b): return f'<g transform="translate({x} {y}) scale({k})">{b}</g>'
SK='#c98d66'
def person(x,y,k=1,c='#c2452d',hair='#2b2320',bun=0,skirt=0,arm=None,flip=1,belly=0,leg='#2d3850'):
    b=''
    b+=P('M-5 -26V0M5 -26V0',s=leg,w=6)
    b+=P('M-11 -28C-12 -52 -8 -58 0 -58S12 -52 11 -28Z' if not skirt else 'M-15 -10C-11 -40 -9 -58 0 -58S11 -40 15 -10Z',c)
    if belly: b+=C(8,-36,8,c)
    b+=C(0,-68,9,SK)+P('M-10 -68C-11 -82 11 -82 10 -68C6 -73 -4 -74 -10 -68Z',hair)
    if bun: b+=C(-8,-77,5,hair)
    if arm=='out': b+=P('M7 -51L24 -44',s=c,w=6)+C(26,-43,3.4,SK)
    elif arm=='up': b+=P('M7 -51L20 -66',s=c,w=6)+C(21,-68,3.4,SK)
    else: b+=P('M8 -51L12 -34',s=c,w=6)+C(12,-31,3.4,SK)
    return f'<g transform="translate({x} {y}) scale({k*flip} {k})">{b}</g>'
def house(x,y,w,h,c,roof='#7d2f22',door='#4a2c1d',win='#ffe08a'):
    return R(x,y-h,w,h,c)+P(f'M{x-8} {y-h}L{x+w/2} {y-h-h*.55}L{x+w+8} {y-h}Z',roof)+R(x+w*.58,y-h*.62,w*.24,h*.62,door,1)+R(x+w*.16,y-h*.68,w*.26,h*.32,win,1)
def doc(x,y,k=1,stamp=0,c='#fffdf5'):
    return G(x,y,k,R(0,0,28,36,c,2,f'stroke="{INK}" stroke-width="1.6"')+P('M6 9H22M6 15H22M6 21H16',s='#8b93a3',w=2)+(C(20,28,6,'#c2452d')+P('M17 28L19.5 30.5L23.5 25.5',s='#fff',w=1.8) if stamp else ''))
def tree(x,y,k=1,c='#2f7d4f',fruit=0): return G(x,y,k,R(-3,-26,6,26,'#6b4428')+C(0,-40,20,c)+C(-13,-31,12,c)+C(13,-31,12,c)+(''.join(P(f'M{a} {b}c-4 5 -4 10 0 11c4 -1 4 -6 0 -11Z','#183f2a') for a,b in((-9,-46),(6,-50),(10,-34),(-12,-32))) if fruit else ''))
def lock(x,y,k=1): return G(x,y,k,P('M-7 0V-8C-7 -19 7 -19 7 -8V0',s='#5a6270',w=4)+R(-12,-2,24,20,'#e0a526',3)+C(0,6,3,INK)+R(-1.3,7,2.6,6,INK))
def coin(x,y,r=8): return C(x,y,r,'#e8b330','stroke="#9b6b0b" stroke-width="1.6"')+T(x,y+r*.42,'$',r*1.25,'#7a5206')
def guitar(x,y,k=1,a=0): return f'<g transform="translate({x} {y}) rotate({a}) scale({k})">'+R(-3,-62,6,42,'#4a2c1d')+R(-5,-72,10,12,'#2b1a12',2)+C(0,-14,12,'#d6792b')+C(0,6,17,'#d6792b')+C(0,-4,5,'#3a2013')+P('M-1.2 -60V8M1.2 -60V8',s='#f7e7c8',w=.8)+'</g>'
def arrow(x1,y1,x2,y2,c=INK,w=3,dash=''):
    a=math.atan2(y2-y1,x2-x1);h=''.join(f'L{x2-9*math.cos(a+s):.1f} {y2-9*math.sin(a+s):.1f}M{x2} {y2}' for s in(.5,-.5))
    return P(f'M{x1} {y1}L{x2} {y2}',s=c,w=w,e=dash and f'stroke-dasharray="{dash}"')+P(f'M{x2} {y2}'+h,s=c,w=w)
def ground(c,y=168): return R(0,y,340,200-y,c)
OK='#17794a';BAD='#b0281f'
def tag(x,y,t,c,w=None,s=12):
    w=w or len(t)*s*.6+16; return R(x-w/2,y-s-3,w,s+11,c,(s+11)/2)+T(x,y+1.5,t,s,'#fff')
ESC=[
 svg('#f6c98f',C(282,46,20,'#fff0c9')+ground('#a86a45')+house(92,168,104,68,'#e9e0d2')+''.join(R(200+i*19,157,17,11,'#9b9b9b',1) for i in range(3))+R(210,145,17,11,'#8b8b8b',1)+person(62,170,1.05,'#c2452d','#d9d9d9',1,1)+person(292,170,1.12,'#26324b','#1d1a1a',arm='out',flip=-1)+doc(236,103,.85,1)),
 svg('#cfe6c8',C(48,42,16,'#fff3b8')+ground('#6f9a55')+tree(60,168,1.25,fruit=1)+tree(270,168,1.4,fruit=1)+tree(318,170,.9,fruit=1)+person(160,172,1.1,'#8a6d3b','#e6e6e6')+P('M176 172L186 88',s='#6b4428',w=4)+P('M178 88H196V95H178Z','#5a6270')+''.join(P(f'M{x} 170a9 9 0 0 1 18 0Z','#8a5b3a')+C(x+9,157,3,'#e8b330') for x in(204,224,96))),
 svg('#2d3561',''.join(R(228+c*22,40+r*24,13,14,'#ffd873' if (r+c)%3 else '#46507f') for r in range(5) for c in range(4)).join([R(218,28,98,142,'#171d3d'),''])+ground('#4b3f63')+person(70,170,1.1,'#3f8f83',arm='up')+person(116,170,1.05,'#e08aa0','#5a2d1c',1,1,arm='up',flip=-1,belly=1)+P('M88 92l5 -12h-10ZM97 92l5 -12h-10Z','#ffe9a8')+R(146,124,56,44,'#8a5b3a',2)+R(150,144,48,18,'#a87248',2)+C(174,153,2.5,'#ffd873')+doc(161,112,.7)),
 svg('#f3dcc3',ground('#b98d6a')+R(20,60,80,66,'#a9d3e0',3,'stroke="#fff" stroke-width="5"')+P('M60 60V126',s='#fff',w=4)+R(112,120,112,48,'#d06f4b',3)+R(106,114,124,8,'#7d3b26',2)+P('M150 112V96C150 90 172 90 172 96V112Z','#5a6270')+P('M172 99c10 0 10 10 0 10',s='#5a6270',w=3)+P('M157 86c-4 -6 4 -8 0 -14M166 86c-4 -6 4 -8 0 -14',s='#fff',w=2.4)+person(76,170,1,'#7a5aa0','#efefef',1,1)+person(288,170,1.15,'#4b6a88',arm='out',flip=-1)+P('M256 119H200',s='#e8b330',w=4)+P('M206 116v6M218 116v6M230 116v6M242 116v6',s=INK,w=1.4)),
 svg('#a8cfd8',P('M0 120L70 70L130 112L210 58L340 128V200H0Z','#5f8f6c')+ground('#7aa35b',140)+P('M0 176C60 160 90 196 150 178S250 176 340 190V200H0Z','#3d88a8')+''.join(R(x,96,7,50,'#6b4428') for x in(206,234,262,290,318))+R(200,106,132,6,'#8a5b3a')+R(200,126,132,6,'#8a5b3a')+lock(266,118,1.05)+person(86,184,.78,'#e8b330','#2b2320',1,1)+R(64,138,11,15,'#c2452d',3)+P('M0 156H60L74 184H0Z','#7aa35b')),
 svg('#3b2552',P('M170 0L70 170H270Z','#5c3d78')+ground('#22152f')+person(134,172,1.15,'#2f9c95')+guitar(152,140,.9,38)+person(256,172,1.15,'#8b93a3','#777',arm='out',flip=-1)+R(210,106,20,25,'#fff',1)+R(212,108,16,16,'#c9d6e8')+guitar(220,121,.16)),
 svg('#bfe0ee',C(292,38,18,'#fff3b8')+ground('#b7905f')+R(112,92,112,76,'#c96f4a')+''.join(P(f'M112 {y}H224',s='#e8c1a8',w=1.4) for y in(107,122,137,152))+R(128,112,28,26,'#bfe0ee')+R(180,118,26,50,'#4a2c1d')+P('M104 92L168 54L232 92',s='#7d5a3a',w=6)+P('M168 54V92',s='#7d5a3a',w=4)+person(82,170,1.02,'#3f8f83','#5a2d1c',1)+person(270,170,1.1,'#5a6e3a','#dedede',arm='out',flip=-1)+P('M232 118h12v12h-12Z','#fff')+P('M235 113c-3 -5 3 -6 0 -11M241 113c-3 -5 3 -6 0 -11',s='#fff',w=2)),
 svg('#6d7fa8',R(0,0,340,70,'#8d9cc2')+C(40,72,16,'#ffcf8a')+R(130,16,210,152,'#cdb79c')+R(236,72,46,96,'#5a3a28',2)+lock(274,118,.55)+R(152,46,48,40,'#ffe08a',2)+G(176,122,.8,C(0,-68,9,SK)+P('M-13 -44C-12 -58 12 -58 13 -44Z','#26324b')+P('M-10 -68C-11 -82 11 -82 10 -68C6 -73 -4 -74 -10 -68Z','#2b2320'))+ground('#8b8f99')+person(84,174,1.05,'#c2452d','#2b2320',1)+''.join(P(f'M{x} 178c-10 -8 -8 -30 6 -34l-3 -7h12l-3 7c14 4 16 26 6 34Z','#1d2230') for x in(122,152,184))),
]
bg='#fbf7ee'
REG=[
 svg(bg,T(170,24,'Años viviendo como dueña',13)+R(24,92,292,16,'#dfd6c2',8)+R(24,92,292,16,OK,8)+R(24,92,199,16,'#8dbfa4',8)+P('M223 112V52',s=INK,w=3)+P('M223 52H285L275 63L285 74H223Z','#e8b330')+T(251,68,'15 años',12)+T(24,128,'0',13,a='start')+T(316,128,'22',13,a='end')+doc(92,42,.8,1)+P('M84 40L122 74',s=BAD,w=4)+tag(170,168,'¡Alégala! El juez no lo hará solo',OK,s=13)),
 svg(bg,T(170,24,'30 años cuidando',13)+P('M24 82H316',s='#c9bfa8',w=6)+''.join(coin(36+i*30,82,10) for i in range(10))+T(170,116,'cada sueldo dice «el dueño es otro»',12.5,b=600)+R(24,138,292,34,'none',8,f'stroke="{BAD}" stroke-width="2.5" stroke-dasharray="6 5"')+T(170,160,'Años de posesión: 0',15,BAD)),
 svg(bg,T(12,30,'Andrés y Lucía · marzo',12,a='start')+doc(18,42,1)+arrow(56,60,100,60)+R(108,44,62,34,'#a87248',3)+C(139,61,3,'#ffd873')+T(139,94,'al cajón',12,BAD)+P('M178 61H232',s='#c9bfa8',w=3,e='stroke-dasharray="5 6"')+P('M12 104H328',s='#e4dac5',w=1.5)+T(12,124,'El tercero · abril',12,a='start')+doc(18,134,1)+arrow(56,152,100,152)+doc(122,130,1.15,1)+T(139,190,'Registro',12,OK)+arrow(172,152,226,152,OK)+house(246,176,66,44,'#e9e0d2')+tag(279,112,'dueño',OK)),
 svg(bg,T(12,24,'Se vende la cáscara, no lo de adentro',13,a='start')+house(34,172,112,76,'#e9e0d2')+R(52,112,46,60,'#f7d9e4')+person(74,171,.68,'#7a5aa0','#dcdcdc',1,1)+arrow(162,132,204,132,INK,4)+T(183,120,'venta',12)+P('M214 96L270 54L326 96V172H214Z','none',OK,4,'stroke-dasharray="7 5"')+R(238,108,64,64,'#f7d9e4',4)+person(270,171,.76,'#7a5aa0','#dcdcdc',1,1)+T(270,190,'Elvira sigue dentro',11.5,OK)+T(90,190,'usufructo inscrito',11.5)),
 svg('#dcebc9',R(0,164,340,36,'#6b7280')+P('M10 182H330',s='#fff',w=2.5,e='stroke-dasharray="14 10"')+R(20,14,300,60,'#b7d58f',4)+R(20,80,300,78,'#e9cf9a',4)+T(36,36,'Finca encerrada',13,a='start')+T(36,102,'Predio del vecino',13,a='start')+house(56,68,28,16,'#fff')+P('M220 62V162',s='#fff',w=20)+P('M220 62V162',s=OK,w=4,e='stroke-dasharray="8 7"')+arrow(220,140,220,162,OK,4)+coin(256,106,11)+coin(276,112,11)+coin(262,124,11)+T(278,150,'paga el paso',12)+T(286,194,'camino público',11,'#fff')),
 svg(bg,R(102,16,136,30,'#5c3d78',5)+T(170,36,'comprada en tienda',11.5,'#fff')+person(46,150,1.05,'#2f9c95')+T(46,172,'Mateo',12.5)+person(294,150,1.05,'#8b93a3','#777',flip=-1)+T(294,172,'Dueño',12.5)+arrow(80,82,258,82,INK,4)+guitar(166,88,.52,90)+arrow(258,130,80,130,OK,4)+coin(150,130,11)+coin(170,130,11)+coin(190,130,11)+T(170,160,'precio + reparaciones y mejoras',11.5,OK)+T(170,190,'Sin reembolso, no hay devolución',13)),
 svg(bg,tag(170,26,'¿El dueño te vio construir?',INK,s=13)+arrow(130,38,86,60)+arrow(210,38,254,60)+T(84,78,'Sí, y calló',13,OK)+T(256,78,'No lo sabía',13)+R(12,88,148,98,'#e5f4eb',8)+house(28,146,40,26,'#e9e0d2')+arrow(100,132,78,132,OK)+coin(118,132,11)+T(86,166,'Para recobrar, paga',12.5,OK)+T(86,180,'el valor de la casa',12.5,OK)+R(172,88,156,98,'#efe9da',8)+T(250,108,'El dueño elige:',12)+T(250,128,'indemniza y se queda',11.5,b=600)+T(250,142,'con la casa',11.5,b=600)+T(250,159,'o',12)+T(250,176,'te cobra el terreno',11.5,b=600)),
 svg(bg,T(60,26,'Antes',13)+R(26,38,68,86,'#cdb79c',4)+person(60,122,.85,'#c2452d','#2b2320',1)+arrow(102,80,132,80,BAD,4)+T(170,26,'Despojo',13,BAD)+R(140,38,60,86,'#5a3a28',4)+lock(170,78,1.2)+arrow(208,80,238,80,OK,4)+T(280,26,'Como antes',13,OK)+R(246,38,68,86,'#cdb79c',4)+person(280,122,.85,'#c2452d','#2b2320',1)+tag(170,152,'Solo pruebas el despojo violento',INK,s=12.5)+tag(170,184,'Tienes 6 meses',BAD,s=13)),
]
ALT=[("Carmela junto a la casa que construyó y un hombre que llega con una escritura sellada.","Línea de tiempo: a los quince años ya puede alegar la prescripción; Carmela lleva veintidós."),
("Don Segundo con su azadón entre los aguacates.","Treinta años de sueldos en fila: cada uno reconoce al dueño, así que los años de posesión son cero."),
("La pareja brinda frente al edificio mientras su escritura queda en un cajón.","La escritura de la pareja termina en un cajón; la del tercero pasa por el Registro y llega a la casa."),
("Elvira en su cocina mientras un desconocido la mide.","La casa cambia de dueño, pero Elvira y su usufructo siguen dentro."),
("Una niña cruza la quebrada junto a una puerta con candado.","Plano: la finca encerrada cruza el predio del vecino hasta el camino público, y paga ese paso."),
("Mateo con la guitarra y un hombre que le muestra una fotografía.","La guitarra vuelve al dueño y el dinero vuelve a Mateo."),
("La casa en obra y el suegro que ofrece café.","Si el dueño vio construir y calló, paga la casa para recobrar; si no lo sabía, puede elegir."),
("Inés en la vereda al amanecer, con sus cosas en fundas.","Antes, despojo y regreso al estado anterior; basta probar el despojo violento, en seis meses.")]
if __name__=='__main__':
    open('/home/claude/tools/art.html','w').write('<body style="margin:8px;display:grid;grid-template-columns:repeat(4,340px);gap:8px">'+''.join(x.replace('width="680" height="400"','width="340" height="200"') for a,b in((ESC,REG),) for i in range(0,8,4) for x in a[i:i+4]+b[i:i+4]))
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1400,'height':850});g.goto('file:///home/claude/tools/art.html');g.screenshot(path='/home/claude/tools/art.png')
