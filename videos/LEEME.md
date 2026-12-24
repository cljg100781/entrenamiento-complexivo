# Clases en video

Cinco videos verticales por día, uno por área del examen. Uso personal de estudio.

1. Preparar: `pip install --break-system-packages kokoro-onnx cairosvg soundfile scipy opencv-python-headless pillow sherpa-onnx`. Descargar en una carpeta (variable `KOKORO`) `kokoro-v1.0.onnx` y `voices-v1.0.bin` desde https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/ . Fuente: Inter.
2. `python3 elegir.py AAAA-MM-DD` da las cinco preguntas del día.
3. Escribir `diaN.py` con el formato de `dia1.py` (historia, escena, pregunta, cuatro opciones, porqué, trampas, dibujo de la regla, frase y norma). En `op`, la primera opción es la correcta; `orden` la mezcla en pantalla.
4. `bash ver.sh diaN` crea `salida/ma.png` y `salida/mb.png` para revisar. `python3 oir.py diaN` transcribe la narración (opcional, usa Whisper).
5. `python3 hacer.py diaN video` produce los .mp4 en `salida/`.
