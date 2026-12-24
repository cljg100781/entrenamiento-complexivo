import clases1 as _b
from clases1 import *
from clases1 import t,caja,esc,hito
D=[]
par=lambda x,y,k,s,c,bun=0,sk=0:person(x,y,k,c,'#2b2320',bun,sk)+t(x,y+17,s,12.5)
# ---------- 1. USUFRUCTO ----------
D.append(dict(id='1-usufructo',area='Civil',sub='Bienes',tema='El usufructo',bloques=[
 dict(titulo='Qué es',fondo='#dcebc9',letra=54,dib=[E_(ground('#8aa86a')),E_(R(162,138,16,30,'#6b4428')+C(170,86,46,'#2f7d4f')+C(136,106,24,'#2f7d4f')+C(204,106,24,'#2f7d4f')),E_(''.join(C(x,y,7,'#c2452d') for x,y in((150,74),(178,66),(196,92),(140,104),(170,102))),.35,'pop',0,170,90),E_(person(62,168,1.1,'#e8b330','#2b2320',1,1,arm='up')+t(62,186,'usa y recoge',12),.5,'pop',.8,62,168),E_(person(280,168,1.1,'#4b6a88','#2b2320')+t(280,186,'es el dueño',12),1.3,'pop',.6,280,168)],
  puntos=[('Derecho real de gozar de una cosa ajena','El usufructo es un derecho real. Permite gozar de una cosa ajena: usarla, y quedarse con sus frutos.'),
          ('Con dos cargas: conservar y restituir','A cambio, hay que conservar su forma y sustancia, y restituirla a su dueño. Piensa en un árbol: tú recoges la fruta, pero no lo talas.','Código Civil, art. 778')]),
 dict(titulo='Dos derechos sobre una cosa',letra=54,dib=[E_(house(122,140,96,56,'#e9e0d2')),caja(14,20,132,38,'Nudo propietario',.35,'#1e3a63','#fff',13.5),caja(194,20,132,38,'Usufructuario',.6,'#17794a','#fff',13.5),E_(arrow(80,62,128,92,'#1e3a63')+t(58,110,'es dueño,',12)+t(58,125,'sin el goce',12),1.1,'pop',0,80,90),E_(arrow(260,62,212,92,OK)+t(284,110,'usa y percibe',12)+t(284,125,'los frutos',12),1.6,'pop',0,260,90),E_(tag(170,172,'Si ambos se juntan: consolidación',BAD,s=12),2.2,'pop',0,170,170)],
  puntos=[('Siempre coexisten dos titulares','Siempre hay dos derechos al mismo tiempo: el del nudo propietario y el del usufructuario.','Art. 779'),
          ('Nuda propiedad: dominio separado del goce','El nudo propietario conserva el dominio, pero sin el goce. El usufructuario tiene el goce, pero no el dominio.'),
          ('Si se reúnen en una persona, se extingue','Y si los dos derechos se reúnen en una sola persona, hay consolidación, y el usufructo termina.','Art. 820')]),
 dict(titulo='Cómo se constituye',letra=52,dib=[caja(16,22,142,34,'1. Por ley',.1,'#e3eaf5',INK,14),caja(182,22,142,34,'2. Testamento',.3,'#e3eaf5',INK,14),caja(16,68,142,34,'3. Acto entre vivos',.5,'#e3eaf5',INK,14),caja(182,68,142,34,'4. Prescripción',.75,'#e3eaf5',INK,14),E_(doc(80,122,1.4,1)+arrow(128,148,164,148)+R(172,124,144,48,'#17794a',8)+T(244,145,'Escritura pública',13,'#fff')+T(244,162,'e inscrita',13,'#fff'),1.2,'pop',0,170,148)],
  puntos=[('Por ley, testamento, acto entre vivos o prescripción','Se constituye de cuatro formas: por la ley, por testamento, por donación, venta u otro acto entre vivos, y también por prescripción.','Art. 780'),
          ('Inmuebles entre vivos: escritura pública inscrita','Dato de examen: sobre inmuebles y por acto entre vivos, no vale si no consta en escritura pública inscrita.','Art. 781'),
          ('Sin plazo fijado, dura toda la vida','Si no se fija un tiempo, se entiende por toda la vida del usufructuario. Y a favor de una corporación o fundación, no puede pasar de treinta años.','Art. 784. Personas jurídicas: máximo 30 años')]),
 dict(titulo='Lo que está prohibido',fondo='#fbeeec',letra=52,dib=[E_(cruz(44,46)+t(66,51,'Condición o plazo que lo suspenda',13,INK,'start'),.2,'pop',0,170,46),E_(cruz(44,92)+t(66,97,'Usufructos sucesivos o alternativos',13,INK,'start'),1.1,'pop',0,170,92),E_(cruz(44,138)+t(66,143,'Dejarlo en herencia',13,INK,'start'),2.1,'pop',0,170,138)],
  puntos=[('Condición o plazo que suspenda su ejercicio','La ley prohíbe constituirlo bajo una condición o un plazo que suspenda su ejercicio.','Art. 782. Excepción limitada en testamento'),
          ('Usufructos sucesivos o alternativos','Prohíbe también los sucesivos o alternativos. Los siguientes solo valen como sustitutos.','Art. 783'),
          ('El usufructo no se hereda','Y atención: el usufructo no se transmite por herencia. La nuda propiedad, en cambio, sí se vende y sí se hereda.','Art. 787. La nuda propiedad sí se transfiere')]),
 dict(titulo='Quién paga qué',letra=52,dib=[E_(P('M170 34V168M130 168H210M70 60H270',s=INK,w=5)+P('M34 116L70 60L106 116Z','#e5f4eb',INK,2.5)+P('M234 116L270 60L306 116Z','#e3eaf5',INK,2.5)),E_(t(70,136,'Usufructuario',13,OK)+t(70,153,'lo ordinario',12.5),1.05,'pop',0,70,140),E_(t(270,136,'Propietario',13,'#1e3a63')+t(270,153,'obras mayores',12.5),2.05,'pop',0,270,140),E_(doc(156,2,.8),.2,'pop',0,170,16)],
  puntos=[('Antes de recibir: inventario y caución','Antes de recibir la cosa, el usufructuario hace un inventario solemne y rinde caución, salvo que lo eximan.','Art. 789'),
          ('Usufructuario: conservación y cultivo','Durante el usufructo, él paga las expensas ordinarias de conservación y cultivo, y los impuestos periódicos.','Arts. 809 y 810'),
          ('Propietario: obras mayores','Las obras mayores, necesarias para conservar la cosa, le tocan al propietario.','Art. 811'),
          ('Puede arrendar o ceder, salvo prohibición','El usufructuario puede arrendar o ceder el usufructo, salvo que se lo hayan prohibido.','Arts. 806 a 808')]),
 dict(titulo='Cómo termina',letra=50,dib=[caja(16,20,146,34,'Plazo o condición',.15,'#e3eaf5',INK,13),caja(178,20,146,34,'Muerte',.75,'#fbeeec',BAD,14),caja(16,68,146,34,'Consolidación',1.1,'#e3eaf5',INK,13),caja(178,68,146,34,'Prescripción',1.4,'#e3eaf5',INK,13),caja(16,116,146,34,'Renuncia',1.65,'#e3eaf5',INK,13),caja(178,116,146,34,'Destrucción total',1.85,'#e3eaf5',INK,13),E_(check(60,178)+t(80,183,'Vender la casa no lo termina',13.5,OK,'start'),2.2,'pop',0,170,178)],
  puntos=[('Plazo, condición o muerte del usufructuario','Termina al cumplirse el plazo o la condición, y siempre con la muerte del usufructuario, aunque el plazo no haya vencido.'),
          ('Consolidación, prescripción, renuncia o destrucción','También por consolidación, prescripción, renuncia, o destrucción completa de la cosa.','Arts. 818, 820 y 821'),
          ('La venta de la casa no lo extingue','La trampa clásica: si el dueño vende la casa, el usufructo sigue. El comprador la recibe con esa carga.','Art. 793')]),
 dict(titulo='Repaso',igual=1,fondo='#dcebc9',letra=58,dib=[caja(24,20,292,40,'Gozar de cosa ajena',.1,OK,'#fff',17),caja(24,76,292,40,'Conservar y restituir',.5,'#1e3a63','#fff',17),caja(24,132,292,40,'No se hereda, pero resiste la venta',1.2,BAD,'#fff',15)],
  puntos=[('Gozar de cosa ajena, conservando su forma y sustancia','Quédate con la definición: derecho real de gozar de una cosa ajena, conservando su forma y sustancia.'),
          ('No se hereda, pero resiste la venta','Y con el contraste: no se hereda, pero resiste la venta.'),
          ('Dilo sin mirar','Pausa, y dilo con tus palabras, sin mirar.')])]))
# ---------- 2. PROCEDIMIENTO ABREVIADO ----------
D.append(dict(id='2-procedimiento-abreviado',area='Procesal Penal',sub='Derecho Procesal Penal',tema='Procedimiento abreviado',bloques=[
 dict(titulo='Qué es',fondo='#eef1f6',letra=54,dib=[E_(R(110,112,120,10,'#6b4428',3)+R(122,122,8,46,'#6b4428')+R(210,122,8,46,'#6b4428')),E_(person(70,170,1.15,'#26324b','#2b2320',arm='out')+t(70,188,'Fiscalía',12.5),0,'pop',.6,70,170),E_(person(270,170,1.15,'#d6792b','#2b2320',arm='out',flip=-1)+t(270,188,'Procesado y defensa',12.5),.1,'pop',.6,270,170),E_(doc(156,74,1),.6,'pop',0,170,92),E_(globo(20,18,118,32,'pena sugerida',s=12.5),1.1,'pop',0,60,34),E_(globo(196,18,130,32,'admito el hecho',s=12.5),1.4,'pop',0,240,34)],
  puntos=[('Un procedimiento especial, basado en un acuerdo','El procedimiento abreviado es un procedimiento especial. La Fiscalía y la persona procesada llegan a un acuerdo.'),
          ('Admite el hecho y recibe una pena acordada','La persona admite el hecho que se le atribuye y, a cambio, se acuerda una pena.','Código Orgánico Integral Penal, arts. 635 a 639')]),
 dict(titulo='Cuándo cabe',letra=52,dib=[E_(P('M24 76H316',s='#dfd6c2',w=14)),E_(P('M24 76H200',s=OK,w=14),.1,'izq'),E_(P('M200 100V44',s=INK,w=3)+P('M200 44H274L264 56L274 68H200Z','#e8b330')+t(234,61,'10 años',12.5),.35,'pop',0,200,80),E_(t(112,112,'sí cabe',14,OK)+t(262,112,'no cabe',14,BAD),.6,'pop',0,170,110),E_(R(20,132,300,52,'#fbeeec',9)+T(170,154,'Secuestro · extorsión · integridad sexual',12,BAD)+T(170,173,'terrorismo · delincuencia organizada…',12,BAD),1.1,'pop',0,170,158)],
  puntos=[('Pena máxima de hasta diez años','Primera regla: cabe en infracciones cuya pena máxima sea de hasta diez años.'),
          ('Pero hay delitos excluidos','Segunda, y aquí muchos fallan: hay excluidos, aunque su pena sea menor. Secuestro, extorsión, contra la integridad sexual, financiación del terrorismo, y delincuencia organizada, entre otros.','También: violencia sexual en el núcleo familiar, abigeato con violencia y minería ilícita. Art. 635, número 1')]),
 dict(titulo='Requisitos del acuerdo',letra=50,dib=[E_(R(24,y-20,292,36,'#e5f4eb',9)+check(46,y-2)+t(66,y+3,q,12.5,INK,'start'),a,'pop',0,170,y) for y,q,a in((36,'Propone la Fiscalía',.2),(80,'Consentimiento expreso',1.1),(124,'La defensa lo acredita',2.1),(168,'Varios procesados: no lo impide',3.1))],
  puntos=[('Lo propone la Fiscalía','La propuesta la hace la o el fiscal, desde la formulación de cargos hasta la audiencia de evaluación y preparatoria de juicio.','Desde formulación de cargos hasta la preparatoria de juicio'),
          ('La persona consiente el trámite y admite el hecho','La persona procesada debe consentir expresamente dos cosas: el procedimiento, y la admisión del hecho.'),
          ('La defensa acredita que fue libre','Su defensa debe acreditar que ese consentimiento fue libre, y sin violar derechos.'),
          ('Puede acogerse uno solo de varios','Y si hay varios procesados, eso no impide aplicarlo.','Art. 635')]),
 dict(titulo='La pena',letra=54,dib=[E_(R(40,36,56,130,'#1e3a63',5)+t(68,184,'mínimo legal',12)),E_(R(142,36,56,43,'none',5,f'stroke="{BAD}" stroke-width="2.5" stroke-dasharray="6 5"')+R(142,79,56,87,OK,5)+t(170,184,'con rebaja',12)+t(170,62,'− 1/3',14,BAD),.4,'pop',0,170,100),E_(R(226,50,98,56,'#fff6df',9)+T(275,74,'El juez no puede',11)+T(275,92,'imponer más',12.5,BAD),1.3,'pop',0,275,78)],
  puntos=[('Rebaja de hasta un tercio de la pena mínima','¿Cuánto baja la pena? La rebaja es de hasta un tercio de la pena mínima prevista para ese delito.','Art. 636, texto de la reforma de 2023'),
          ('Nunca más grave que la sugerida por la Fiscalía','Y hay un techo: la pena no puede ser superior, ni más grave, que la sugerida por la Fiscalía.','Art. 635, número 6')]),
 dict(titulo='El trámite',letra=48,dib=[E_(P('M36 96H306',s='#c9bfa8',w=6)),hito(40,.1,'Acuerdo','acta|firmada'),hito(126,1.05,'24 horas','el juez|convoca'),hito(212,2.05,'Audiencia','verifica y|resuelve'),hito(298,3.05,'Si niega','sigue el|ordinario',BAD)],
  puntos=[('Acta con hechos, calificación, pena y reparación','Fiscalía, procesado y defensa firman un acta con los hechos, la calificación, la participación, la pena, y la reparación a la víctima.','Art. 636'),
          ('El juez convoca dentro de 24 horas','El juez convoca a la audiencia dentro de las veinticuatro horas siguientes a la solicitud.','Art. 637'),
          ('Resuelve en la misma audiencia','Ahí consulta a la persona si está conforme, verifica el acuerdo, y resuelve en la misma audiencia.','Art. 638'),
          ('Si lo rechaza, el acuerdo no sirve como prueba','Si lo rechaza, el proceso sigue por la vía ordinaria. Y el acuerdo no puede usarse como prueba.','Art. 639')]),
 dict(titulo='Ojo en el examen',fondo='#fff6df',letra=52,dib=[caja(14,20,150,60,'Abreviado|acuerdo y admisión',.1,'#1e3a63','#fff',13.5),caja(176,20,150,60,'Directo|una sola audiencia',.5,'#e3eaf5',INK,13.5),E_(cruz(44,112)+t(66,117,'No lo propone el juez',13.5,INK,'start'),1.1,'pop',0,170,112),E_(cruz(44,146)+t(66,151,'10 años no basta: mira el delito',13.5,INK,'start'),2.1,'pop',0,170,146)],
  puntos=[('No lo confundas con el procedimiento directo','No lo confundas con el directo. El directo concentra las etapas en una sola audiencia. El abreviado nace de un acuerdo.'),
          ('El juez controla, no propone','El juez controla el acuerdo, pero no lo propone.'),
          ('Dos filtros: la pena y el tipo de delito','Y aplica siempre dos filtros: primero la pena máxima, después si el delito está excluido.')]),
 dict(titulo='Repaso',igual=1,letra=58,dib=[caja(24,20,292,40,'Hasta 10 años, y no excluido',.1,'#1e3a63','#fff',16),caja(24,76,292,40,'Admite y consiente',.5,OK,'#fff',17),caja(24,132,292,40,'Rebaja: hasta 1/3 del mínimo',1.1,BAD,'#fff',16)],
  puntos=[('Diez años, delito no excluido, admisión y consentimiento','Repasa: hasta diez años, delito no excluido, admisión del hecho y consentimiento libre.'),
          ('Rebaja de hasta un tercio del mínimo','La rebaja es de hasta un tercio de la pena mínima, y el juez no puede imponer más de lo sugerido.'),
          ('Dilo sin mirar','Pausa el video, y repítelo sin mirar.')])]))
# ---------- 3. LEGÍTIMAS Y MEJORAS ----------
def pastel(partes):
    o='';import math as m
    for i,(c) in enumerate(partes):
        a,b=m.pi*(i/2-.5),m.pi*(i/2)
        o+=P(f'M96 100L{96+72*m.cos(a):.1f} {100+72*m.sin(a):.1f}A72 72 0 0 1 {96+72*m.cos(b):.1f} {100+72*m.sin(b):.1f}Z',c,'#fff',3) if c else ''
    return o
A_,V_,N_='#1e3a63','#17794a','#e8b330'
D.append(dict(id='3-legitimas-y-mejoras',area='Civil',sub='Sucesiones',tema='Legítimas y mejoras',bloques=[
 dict(titulo='La idea central',fondo='#eef1f6',letra=54,dib=[E_(doc(40,44,2.6)+t(76,160,'Testamento',13)),E_(lock(76,104,1.5),.55,'pop',0,76,100),caja(150,26,174,38,'1. Porción conyugal',1.2,'#fff',INK,14),caja(150,78,174,38,'2. Legítimas',1.5,'#fff',INK,14),caja(150,130,174,38,'3. Cuarta de mejoras',1.75,'#fff',INK,14)],
  puntos=[('El testador no es totalmente libre','En Ecuador, quien hace testamento no siempre puede dejar todo a quien quiera. La ley reserva una parte: son las asignaciones forzosas.'),
          ('Porción conyugal, legítimas y cuarta de mejoras','Son tres: la porción conyugal, las legítimas, y la cuarta de mejoras, cuando hay descendientes.','Código Civil, art. 1194')]),
 dict(titulo='Quiénes son legitimarios',letra=54,dib=[E_(par(96,130,1.15,'Hijos','#17794a')+person(60,130,.85,'#e8b330','#2b2320',1,1)),E_(par(250,130,1.15,'Padres','#4b6a88')+person(288,130,1.1,'#7a5aa0','#dcdcdc',1,1),.6,'pop',0,250,130),E_(tag(170,182,'Si hay hijos, los padres no concurren',INK,s=12.5),1.2,'pop',0,170,180),E_(cruz(170,40)+t(170,68,'cónyuge',12.5),2.1,'pop',0,170,46)],
  puntos=[('Los hijos y los padres','Legitimarios son solo dos grupos: los hijos, y los padres.','Art. 1205'),
          ('Los hijos excluyen a los padres','Concurren según las reglas de la sucesión intestada. Por eso, si hay hijos, los padres quedan excluidos.','Art. 1206'),
          ('El cónyuge no es legitimario','Y ojo: el cónyuge no es legitimario. Puede tener porción conyugal, si carece de lo necesario para su congrua sustentación, y equivale a la cuarta parte de los bienes.','Porción conyugal: arts. 1196 y 1201')]),
 dict(titulo='Con hijos: cuatro cuartas',letra=52,dib=[E_(pastel([A_,A_,None,None]),.2,'pop',0,96,100),E_(pastel([None,None,V_,None]),1.1,'pop',0,96,100),E_(pastel([None,None,None,N_]),2.1,'pop',0,96,100),E_(R(190,36,16,16,A_,3)+t(214,49,'2/4 legítimas',13.5,INK,'start'),.4,'pop',0,250,44),E_(R(190,84,16,16,V_,3)+t(214,97,'1/4 mejoras',13.5,INK,'start'),1.2,'pop',0,250,92),E_(R(190,132,16,16,N_,3)+t(214,145,'1/4 libre',13.5,INK,'start'),2.2,'pop',0,250,140)],
  puntos=[('Dos cuartas: legítimas','Este dibujo es la clave. Si hay descendientes con derecho a suceder, la herencia se divide en cuatro. Dos cuartas, es decir, la mitad, son para las legítimas.'),
          ('Una cuarta: mejoras','Una cuarta es para mejorar a uno o más descendientes.'),
          ('Una cuarta: libre disposición','Y solo la última cuarta es de libre disposición: esa sí puede ir a un amigo.','Art. 1207')]),
 dict(titulo='Sin hijos, pero con padres',letra=54,dib=[E_(pastel([A_,A_,None,None]),.2,'pop',0,96,100),E_(pastel([None,None,N_,N_]),1.1,'pop',0,96,100),E_(R(190,60,16,16,A_,3)+t(214,73,'1/2 legítimas',13.5,INK,'start'),.4,'pop',0,250,68),E_(R(190,112,16,16,N_,3)+t(214,125,'1/2 libre',13.5,INK,'start'),1.2,'pop',0,250,120)],
  puntos=[('La mitad: legítima de los padres','Sin descendientes, pero con padres vivos, la mitad es para la legítima.'),
          ('La otra mitad: libre disposición','La otra mitad es de libre disposición. No hay cuarta de mejoras, porque esa solo existe para descendientes.','Arts. 1194 y 1207')]),
 dict(titulo='La cuarta de mejoras',letra=50,dib=[E_(person(56,140,1.1,'#17794a','#2b2320')+person(112,140,.95,'#e8b330','#2b2320',1,1)+person(160,140,.7,'#7a5aa0','#2b2320')+t(108,162,'descendientes',13)),E_(coin(84,34,13)+coin(114,34,13)+coin(144,34,13),.3,'pop',0,56,50),E_(person(272,140,1.1,'#8b93a3','#2b2320')+t(272,162,'un amigo',13)+cruz(272,42),1.2,'pop',0,272,100)],
  puntos=[('Libre reparto entre descendientes','El causante la reparte como quiera entre sus descendientes. Puede darla toda a uno, y nada a los demás. Incluso a un nieto, aunque no sea legitimario.','Arts. 1207 y 1218'),
          ('Gravamen: solo a favor de otro descendiente','Trampa que ya te apareció: si le pone una carga a esa cuarta, debe ser a favor de otro descendiente. Nunca de un amigo.','Art. 1218'),
          ('La mejora no se presume','Y si en vida donó algo a un hijo sin decir más, no es mejora. Se imputa a su legítima, salvo que conste que fue mejora.','Art. 1221')]),
 dict(titulo='Ojo en el examen',fondo='#fff6df',letra=52,dib=[E_(R(20,24,300,60,'#1e3a63',9)+T(170,49,'Legítima rigorosa',15,'#fff')+T(170,70,'sin condición, plazo, modo ni gravamen',12,'#fff'),.1,'pop',0,170,54),E_(R(20,104,300,72,'#fbeeec',9)+T(170,130,'Desheredar',15,BAD)+T(170,150,'causa legal · en testamento · probada',12.5),1.1,'pop',0,170,140)],
  puntos=[('La legítima rigorosa no admite cargas','La legítima rigorosa no admite condición, plazo, modo, ni gravamen alguno.','Art. 1215'),
          ('Para quitarla hay que desheredar','La única forma de privar de ella es el desheredamiento: en testamento, con una causa legal expresada, y probada judicialmente si el afectado reclama.','Arts. 1230 a 1232')]),
 dict(titulo='Repaso',igual=1,letra=56,dib=[E_(pastel([A_,A_,V_,N_])),caja(186,30,140,34,'2 legítimas',.2,A_,'#fff',14),caja(186,82,140,34,'1 mejoras',.45,V_,'#fff',14),caja(186,134,140,34,'1 libre',.7,N_,INK,14)],
  puntos=[('Con hijos: dos, uno y uno','Con hijos: dos cuartas de legítima, una de mejoras, una libre.'),
          ('Sin hijos y con padres: mitad y mitad','Sin hijos y con padres: mitad y mitad.'),
          ('Dibuja el pastel de memoria','Ahora toma un papel, y dibuja el pastel de memoria.')])]))
