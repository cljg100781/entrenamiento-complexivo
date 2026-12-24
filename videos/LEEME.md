# Clases en video

Cinco videos verticales por día que **explican un tema** (concepto, requisitos, proceso, excepciones y errores frecuentes). No son casos ni preguntas. Modelo de formato y calidad: `clases1.py`.

1. Preparar: `pip install --break-system-packages kokoro-onnx cairosvg soundfile scipy opencv-python-headless pillow sherpa-onnx`. Descargar en una carpeta (variable `KOKORO`) `kokoro-v1.0.onnx` y `voices-v1.0.bin` desde https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/ . Fuente: Inter.
2. Elegir temas: primero los que fallan según el diagnóstico de la app (Diagnóstico por tema, «Copiar mi diagnóstico para Claude»). Sin diagnóstico, `python3 elegir.py AAAA-MM-DD` da cinco subáreas y temas del banco.
3. Escribir `clasesN.py`. Cada clase tiene `bloques`; cada bloque, `titulo`, `dib` (dibujo que se arma) y `puntos` (texto en pantalla, voz y nota opcional con la norma). En `dib`, el segundo valor indica cuándo aparece: 1.4 es el 40 % del punto 1, contando desde cero.
4. `python3 clase.py clasesN muestra` crea una hoja por clase en `salida/` con el final de cada bloque.
5. `python3 clase.py clasesN video` produce los .mp4.
6. `python3 publicar.py clasesN AAAA-MM-DD` comprime los videos en `clases/` y actualiza `clases.json`, que alimenta la sección «Clases en video» del simulador. Cada clase necesita `sub`, con un nombre exacto de `subareas.json`.

`dia1.py`, `hacer.py` y `ver.sh` son el formato anterior, de casos con preguntas.
