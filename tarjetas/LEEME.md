# Tarjetas visuales

Formato vigente desde el 30 de diciembre de 2026, por pedido de Germán: ya no se hacen videos.

Cada tema es una duda explicada en siete tarjetas (la duda, la idea, el porqué, cómo se razona, cambia un hecho, la trampa, tu pastilla) y una lámina resumen que reúne las siete en una sola imagen.

1. Escribe `tarjetasN.py` en esta carpeta, con la estructura de `../videos/pastillas5.py` y sus piezas: `from pastillas5 import *` y las importaciones con nombre que allí aparecen; luego `D=[]` y tu propia función `pas`. No necesita `mini` ni audio.
2. Cada bloque lleva además `clave`: el texto breve de la tarjeta (hasta 36 palabras, con `*lo esencial*` resaltado). En el quinto bloque, `clave` es `pregunta del caso A||respuesta y hecho que cambia`: el simulador muestra primero la pregunta y tapa el dibujo.
3. `voz` es la explicación del maestro que se abre con «El maestro te lo explica»: tres o cuatro párrafos breves para leer.
4. El dibujo se ve quieto y completo: revisa que se entienda sin movimiento. Los dibujos animados (`mv`) muestran su estado final.
5. `python3 crear.py tarjetasN AAAA-MM-DD` crea tres archivos por tema (`datos/ID.json`, `img/ID-mini.png`, `img/ID-lamina.png`) y actualiza `tarjetas.json`. No necesita voz ni `KOKORO`.

`textos.py` guarda los textos breves de los temas que antes eran videos.
