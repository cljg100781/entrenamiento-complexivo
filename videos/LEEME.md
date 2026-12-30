# Clases en video

> Desde el 30 de diciembre de 2026 ya no se producen videos. El formato vigente son las tarjetas visuales: ver `../tarjetas/LEEME.md`. Lo que sigue queda como archivo y como biblioteca de dibujos.

## Formato vigente desde el 28 de diciembre de 2026: pastillas jurídicas
Modelos: `pastillas2.py` y `pastillas3.py`. Motor: `pastilla.py` (`python3 pastilla.py pastillasN muestra`, luego `video 1`, etc.; publicar igual, con `publicar.py pastillasN AAAA-MM-DD`). Las instrucciones de `clase.py` y `clasesN.py`, más abajo, son del formato anterior y solo sirven como biblioteca de dibujos y para la preparación.

Una pastilla **explica un razonamiento**, no enumera artículos. Duración: 2:20 a 3:20. Siete pasos:
1. La duda: una situación breve en la que la intuición falla.
2. La idea: el concepto con una analogía cotidiana que reaparece después.
3. El porqué: qué problema resuelve la regla y qué intereses pesa.
4. Cómo se razona: preguntas en orden; cada requisito o plazo se conecta con ese porqué.
5. Cambia un hecho: el mismo supuesto con un solo dato distinto y otro resultado, paso a paso.
6. La trampa: la respuesta que suena bien, por qué atrae y cómo se desarma.
7. Tu pastilla: la razón en una frase, el camino para responder y la invitación a explicarlo en voz alta.

Reglas: cada frase responde a «¿por qué?» o «¿y entonces?»; pocos datos, solo los que se usan para razonar; el dibujo se mueve y muestra la relación (una batería que se gasta, un contador que vuelve a cero), no es una lista con adornos; máximo tres tarjetas de texto nuevas por frase. Sin personajes con historia ni opciones múltiples. `mini` es el segundo de la miniatura.

Voz y tono: un catedrático que enseña a un niño a ser un gran abogado. Habla de tú («pequeño jurista»), pregunta, espera un segundo y luego explica con objetos de la vida diaria; palabra técnica solo después de la idea. La voz grave y pausada y el rostro del profesor los pone `pastilla.py`. En `pastillas2.py` están las piezas reutilizables: `carta` (ajusta la letra), `camino` (preguntas en orden), `trampa`, `fin`, `mv` (movimiento), `nene`. El argumento de `video` es el número de la pastilla: `python3 pastilla.py pastillas2 video 1`.


Cinco videos verticales por día que **explican un tema** (concepto, requisitos, proceso, excepciones y errores frecuentes). No son casos ni preguntas. Modelo de formato y calidad: `clases1.py`.

1. Preparar: `pip install --break-system-packages kokoro-onnx cairosvg soundfile scipy opencv-python-headless pillow sherpa-onnx`. Descargar en una carpeta (variable `KOKORO`) `kokoro-v1.0.onnx` y `voices-v1.0.bin` desde https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/ . Fuente: Inter.
2. Elegir temas: primero los que fallan según el diagnóstico de la app (Diagnóstico por tema, «Copiar mi diagnóstico para Claude»). Sin diagnóstico, `python3 elegir.py AAAA-MM-DD` da cinco subáreas y temas del banco.
3. Escribir `clasesN.py`. Cada clase tiene `bloques`; cada bloque, `titulo`, `dib` (dibujo que se arma) y `puntos` (texto en pantalla, voz y nota opcional con la norma). En `dib`, el segundo valor indica cuándo aparece: 1.4 es el 40 % del punto 1, contando desde cero.
4. `python3 clase.py clasesN muestra` crea una hoja por clase en `salida/` con el final de cada bloque.
5. `python3 clase.py clasesN video` produce los .mp4.
6. `python3 publicar.py clasesN AAAA-MM-DD` comprime los videos en `clases/` y actualiza `clases.json`, que alimenta la sección «Clases en video» del simulador. Cada clase necesita `sub`, con un nombre exacto de `subareas.json`.

`dia1.py`, `hacer.py` y `ver.sh` son el formato anterior, de casos con preguntas.
