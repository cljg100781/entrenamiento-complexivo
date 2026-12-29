from clases6 import *
from motor import ease
import math
from clases6 import t,caja,AZ,CL,VC,RC,AM,OC,GR,HU,MO,MC,per,juez,lupa,reloj,nodo
D=[]
def tx(x,y,s,z=15,c=INK,a='middle'):return ''.join(t(x,y+i*z*1.25,q,z,c,a) for i,q in enumerate(s.split('|')))
def carta(x,y,w,h,s,at,c='#fff',tc=INK,z=16):return E_(R(x,y,w,h,c,12)+tx(x+w/2,y+h/2+z*.36-(s.count('|'))*z*.625,s,z,tc),at,'pop',0,x+w/2,y+h/2)
def linterna(u,x=40,y=150):
    """u: carga gastada, de 0 a 1"""
    k=1-u;haz=P(f'M{x+92} {y-20}L{x+262} {y-88}V{y+88}L{x+92} {y+20}Z','#ffd84d',e=f'opacity="{.08+.72*k:.2f}"')
    col=OK if k>.5 else '#e0a526' if k>.2 else BAD
    return haz+R(x,y-16,68,32,'#8b93a3',8)+P(f'M{x+66} {y-16}L{x+92} {y-27}V{y+27}L{x+66} {y+16}Z','#a9b1c2')+R(x+8,y-8,46,16,'#222a38',3)+R(x+10,y-6,42*k,12,col,2)
def anios(a,b,y,rotulo,corte=None):
    """barra de tiempo animada de 2014 a 2026; con corte, vuelve a cero en ese año"""
    X=lambda v:30+(v-2014)/12*280
    def f(u):
        v=a+(b-a)*u;ini=corte if corte and v>=corte else a;n=int(v-ini+1e-6);viva=n<10
        s=R(30,y,280,20,'#dfd6c2',10)
        if corte and v>=corte:s+=R(X(a),y,X(corte)-X(a),20,'#c9cdd6',10)+P(f'M{X(a)+8} {y+10}H{X(corte)-6}',s='#8b93a3',w=2.5)
        s+=R(X(ini),y,max(3,X(v)-X(ini)),20,OK if viva else BAD,10)+C(X(v),y+10,13,'#fff',f'stroke="{INK}" stroke-width="3"')
        return s+t(30,y+42,'2014',13,GR,'start')+t(310,y+42,'2026',13,GR,'end')+t(170,y-16,f'{int(v)}: {n} años de silencio',17,OK if viva else BAD)
    return f
def balanza(a):
    f=lambda s,c,q:G(170+s*105*math.cos(a),74+s*105*math.sin(a),1,P('M0 0L-34 62H34Z',s='#8b93a3',w=2)+P('M-40 62H40C34 84 -34 84 -40 62Z',c)+t(0,54,q,12.5))
    return P(f'M{170-105*math.cos(a):.1f} {74-105*math.sin(a):.1f}L{170+105*math.cos(a):.1f} {74+105*math.sin(a):.1f}',s=INK,w=6)+f(-1,'#b9a6d6','cobrar')+f(1,'#8dbfa4','certeza')
def aguja(u):
    a=u*12*2*math.pi;return C(0,0,40,'#fff',f'stroke="{AZ}" stroke-width="6"')+''.join(C(32*math.sin(i*math.pi/6),-32*math.cos(i*math.pi/6),2,AZ) for i in range(12))+P(f'M0 0L{26*math.sin(a):.1f} {-26*math.cos(a):.1f}',s=AZ,w=4)+P(f'M0 0L{16*math.sin(a/12):.1f} {-16*math.cos(a/12):.1f}',s=BAD,w=5)
D.append(dict(id='1-pastilla-prescripcion-extintiva',pastilla=1,mini=22,area='Civil',sub='Obligaciones y Contratos',tema='¿Por qué prescribe una deuda?',bloques=[
 dict(paso='La duda',titulo='La deuda es cierta. ¿Y aun así pierdes?',fondo=HU,dib=[
   E_(doc(36,62,3.1,1)+t(80,196,'contrato firmado',14)),E_(coin(154,118,20)+coin(178,106,20)+coin(202,118,20)+tx(178,172,'mil dólares',15),.35,'pop',0,206,120),
   E_(lambda u:G(280,112,.95,aguja(u))+t(280,172,f'{int(1+11*u)} años' if u<.99 else '12 años',15,BAD),(.55,1,'mov')),
   carta(24,226,292,40,'nadie discute que la deuda existe',1.1,VC,OK,15),carta(24,280,292,44,'¿puedes perder el juicio? SÍ',1.6,BAD,'#fff',17)],
  voz=['Te deben mil dólares. Hay un contrato firmado, y el pago venció hace doce años.','Nadie discute que la deuda existe. Y aun así, puedes *perder el juicio*.','Lo intuitivo sería decir: si debe, que pague. Veamos por qué el Derecho *no razona así*.']),
 dict(paso='La idea',titulo='No muere la deuda: se agota la acción',fondo='#26324b',dib=[
   E_(linterna(0),(0,1),''),E_(lambda u:linterna(u),(1,2,'mov'),''),
   E_(tx(248,144,'ir ante|un juez',17,INK),(.55,1.6),'pop',0,272,150),
   E_(G(236,118,1.5,R(0,0,28,36,'#46506a',2)+P('M6 9H22M6 15H22M6 21H16',s='#8b93a3',w=2))+t(258,196,'la deuda sigue ahí',14,'#cfd6e6'),2.2,'pop',0,258,150),
   carta(20,246,144,70,'DEUDA|sigue',2.3,VC,OK,17),carta(176,246,144,70,'ACCIÓN|se apagó',2.6,RC,BAD,17)],
  voz=['Imagina que tu derecho a demandar es una linterna. Mientras tiene batería, su luz te permite *ir ante un juez*.','Pero cada año que pasas sin usarla, la batería *se gasta*. Hasta que un día se apaga.','La deuda no desaparece: *sigue ahí, a oscuras*. Lo que perdiste es el poder de exigirla. Eso es la prescripción extintiva.']),
 dict(paso='El porqué',titulo='¿No es injusto? Mira el otro lado',fondo='#fbf7ee',dib=[
   E_(P('M170 70V210M120 212H220',s=INK,w=6)+C(170,66,8,INK)),
   E_(lambda u:balanza(.02+.24*ease(u)),(1.3,1.9,'mov')),E_(balanza(.02),(0,1.3),''),
   carta(12,232,100,46,'recibos|perdidos',.35,'#fff',GR,13.5),carta(120,232,100,46,'testigos|ausentes',.55,'#fff',GR,13.5),carta(228,232,100,46,'recuerdos|borrosos',.75,'#fff',GR,13.5),
   carta(20,290,300,40,'la clave: el SILENCIO del acreedor',2.2,OC,'#fff',16)],
  voz=['Piensa en quien sí pagó hace veinte años. Ya no tiene el recibo, y los testigos no están. ¿Cómo se defiende?','Por eso la ley elige. Entre un acreedor que durmió, y la necesidad de cerrar los conflictos algún día, protege *la certeza*.','Guarda esta idea, porque de ella *se deducen* todas las demás reglas: la ley reacciona ante *el silencio del acreedor*.']),
 dict(paso='Cómo se razona',titulo='Tres preguntas, siempre en este orden',fondo=HU,dib=[
   E_(P('M46 60V282',s='#c9bfa8',w=6))]+[E_(C(46,y,22,c)+t(46,y+8,n,22,'#fff')+t(82,y-6,q,18,INK,'start')+tx(82,y+16,r,14,c,'start'),a,'izq') for y,n,q,r,c,a in((60,'1','¿Desde cuándo corre?','desde que pudiste cobrar,|no desde la firma',AZ,.1),(166,'2','¿Cuánto dura?','ejecutiva: 5 años, más 5 como|ordinaria. Ordinaria: 10',OC,1.05),(272,'3','¿Alguien rompió el silencio?','si lo hubo, el conteo|vuelve a cero',OK,2.05))],
  voz=['Primera pregunta: ¿desde cuándo? Desde que *pudiste cobrar*, no desde que firmaste. Es lógico: si aún no podías exigir nada, tu silencio no significa nada.','Segunda: ¿cuánto? Con un título ejecutivo, *cinco años*, y otros cinco como acción ordinaria. Si solo tienes la acción ordinaria, *diez*.','Tercera: ¿alguien rompió el silencio? Tú, cuando haces citar al deudor con la demanda. O *el deudor mismo*, cuando reconoce que debe.']),
 dict(paso='Cambia un hecho',titulo='Un solo dato le da la vuelta al resultado',fondo='#fbf7ee',dib=[
   E_(t(20,28,'A. Doce años sin hacer nada',15.5,INK,'start')),E_(anios(2014,2026,66,''),(.1,1,'mov'),''),carta(208,118,112,32,'prescribió',.97,BAD,'#fff',15),
   E_(P('M12 164H328',s='#d8ceb6',w=2)+t(20,190,'B. En 2020 abona 50 dólares',15.5,INK,'start'),1.05,'izq'),E_(anios(2014,2026,228,'',2020),(1.4,2.95,'mov'),''),
   E_(coin(170,270,12)+t(170,298,'abono',13,OC),2.0,'pop',0,170,272),carta(208,284,112,36,'sigue viva',2.95,OK,'#fff',15)],
  voz=['Primer caso. Acción ordinaria; el pago se podía cobrar desde dos mil catorce, y demandas en dos mil veintiséis. Pasaron doce años de silencio: más de diez. *Prescribió*.','Ahora cambia un solo hecho. En dos mil veinte, el deudor te abonó cincuenta dólares.','¿Qué hizo al abonar? *Admitió que debe*. El silencio se rompió y el conteo volvió a cero. En dos mil veintiséis llevas solo seis años.','Fíjate: no memorizaste que el abono interrumpe. *Lo dedujiste* de la razón de la regla.']),
 dict(paso='La trampa',titulo='Dos respuestas que suenan bien, y fallan',fondo=RC,dib=[
   E_(juez(60,44)+t(60,100,'el juez',13)),carta(112,26,212,58,'«pasaron 20 años:|la rechazo yo mismo»',.2,'#fff',INK,15),E_(cruz(312,30),.62,'pop',0,312,30),carta(112,96,212,46,'debe alegarla el deudor|artículo 2393',.75,OK,'#fff',14.5),
   E_(P('M12 166H328',s='#e2c3bf',w=2),1),E_(person(60,268,1.05,'#4b6a88','#2b2320',arm='out')+coin(96,226,10)+t(60,288,'el deudor',13),1.05,'pop',.6,60,260),carta(112,186,212,58,'«pagué algo prescrito:|devuélvemelo»',1.3,'#fff',INK,15),E_(cruz(312,190),1.75,'pop',0,312,190),carta(112,256,212,62,'la deuda seguía ahí:|obligación natural|artículo 1486',2.0,OK,'#fff',14)],
  voz=['Trampa uno. Pasaron veinte años, y el deudor no dice nada. ¿Puede el juez rechazar la demanda por su cuenta? No. Es una defensa del deudor, y *él debe alegarla*.','Trampa dos. El deudor paga por su voluntad algo ya prescrito, y luego pide que le devuelvan el dinero. ¿Procede?','No. Recuerda la linterna: se apagó la acción, *no la deuda*. Pagó lo que todavía debía.']),
 dict(paso='Tu pastilla',titulo='Llévate la razón, no solo el número',fondo='#1e3a63',dib=[
   E_(G(170,74,1,f'<g transform="rotate(-18)">'+R(-86,-30,172,60,'#fff',30)+P('M0 -30H56A30 30 0 0 1 56 30H0Z','#e0a526')+'</g>'),.05,'pop',1.2,170,74),
   E_(tx(170,150,'La prescripción no premia al deudor:|responde al silencio del acreedor',16.5,'#fff'),.3,'pop',0,170,160)]+[carta(x,y,146,52,s,a,c,'#fff',15) for x,y,s,a,c in((18,200,'¿desde|cuándo?',1.1,'#3f6f9f'),(176,200,'¿cuánto|dura?',1.35,OC),(18,264,'¿se rompió|el silencio?',1.6,OK),(176,264,'¿la alegó|el deudor?',1.8,BAD))],
  voz=['Esta es tu pastilla: la prescripción no premia al deudor. *Responde al silencio del acreedor*.','Ante cualquier pregunta del examen, recorre el camino: desde cuándo, cuánto dura, si se rompió el silencio, y si el deudor *la alegó*.','Ahora pausa, y explícaselo a un cliente en voz alta. Si puedes decir *por qué*, ya lo entendiste.'])]))
