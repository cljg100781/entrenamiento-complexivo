# Tarjetas de estudio

Formato vigente desde la tarde del 30 de diciembre de 2026. Germán rechazó la versión anterior porque «no se entiende, es como si hablaras en clave»: las metáforas ocupaban el lugar de la explicación.

## Método
1. **El caso:** hechos completos en tres o cuatro oraciones y una pregunta concreta.
2. **La respuesta:** primero el resultado (sí, no, qué acción) y su razón; luego la regla, su norma y las palabras técnicas definidas.
3. **Por qué existe esta regla:** qué problema evita y qué interés protege, en dos párrafos.
4. **Paso a paso:** de tres a cuatro preguntas en orden, cada una respondida con los hechos del caso; la última suele ser la conclusión.
5. **Compara:** el mismo caso con un solo dato distinto: situación, resultado y porqué.
6. **Error frecuente:** la respuesta equivocada que más atrae en el banco y la explicación correcta.
7. **Practica:** un caso nuevo, no visto antes, con respuesta razonada, y una frase para recordar.

## Redacción
- Oraciones completas, con sujeto y verbo. Una idea por oración. Orden: resultado, razón, norma.
- Sin metáforas ni analogías como explicación. Sin frases sugerentes, incompletas o ingeniosas. Sin «pequeño jurista».
- Toda palabra técnica se define la primera vez que aparece.
- Prueba final: una persona que no estudió Derecho debe poder leer una tarjeta suelta y decir qué pasó, qué se resolvió y por qué.

## Uso
Escribe `temasN.py` (modelo: `temas_base.py`) con `D`. Cada tema lleva `id` (`AAAA-MM-DD-n-nombre`), `sub` (nombre exacto de `../videos/subareas.json`), `dib` (dibujo literal de la escena del caso, con las piezas de `../videos/pastillas2.py`, sin texto en clave), y los demás campos del modelo. Luego `python3 crear.py temasN`: crea `datos/ID.json`, `img/ID-mini.png`, `img/ID-lamina.png` y actualiza `tarjetas.json`.
