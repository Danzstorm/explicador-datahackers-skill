# Formato A — Concepto paso a paso

> Esta es una **variación de ángulo** sobre la metodología base (flujo, puertas, arco, metas de duración y herramientas del skill original). Las etapas no se saltan. El arco se recorre entero; este formato decide el énfasis y, si hace falta, agrupa etapas. Tope: 2:55 si el video va a Instagram.


Modelo: el explicador «¿Qué es Python?». Un concepto o lenguaje que el público oye en todos lados y no sabe definir.

## Cuándo usarlo
- El tema es una idea o lenguaje base: Python, SQL, API, pipeline, ETL, contenedor.
- El público no tiene contexto previo. Lo que más pesa es que al terminar pueda decir en una frase qué es y para qué sirve.
- No uses A si lo central es una herramienta con interfaz (→ B) o si hay cifras que medir (→ C).

## Longitud
2:00–2:30, 340–420 palabras, ~6 ideas. Máximo 3:00.

## Arco narrativo (14–16 escenas)
1. **Definición directa** (escena 1–2): «X es …, y sirve para …». Sin saludo. Que aparezca el nombre del tema en la primera frase.
2. **Para qué se usa**: 3 usos concretos y reales (no un escenario inventado).
3. **El primer paso real**: instalar/abrir/escribir lo mínimo. Se ve en pantalla.
4. **4–6 piezas del concepto**, una escena cada una, en orden de dependencia (cada una usa la anterior). Ejemplo en Python: variable → lista → `for` → `if` → función.
5. **Cómo encajan**: una escena que junta las piezas en un mini programa real.
6. **Hacia dónde sigue**: herramientas del siguiente nivel (pandas, NumPy, PySpark…) en una frase cada una.
7. **Recap en una frase** + cierre.
Cada pieza: *qué es → cómo se escribe → qué resuelve*.

## Plantilla de guion (una línea por escena, `clave|texto`)
```
tema|<Tema> es <definición en una frase> y sirve para <usos>.
usos|Se usa para <uso real 1>, <uso real 2> y <uso real 3>.
primer|Para empezar, <primer paso mínimo>. Con <una línea o clic> ya obtienes <resultado visible>.
pieza1|<Pieza 1> es <definición>. Se escribe así: <forma>. Sirve para <problema que resuelve>.
pieza2|<Pieza 2> es <definición>… (usa la pieza 1 en la explicación).
pieza3|…
junta|Juntas, estas piezas forman <mini programa real>: <qué hace en una frase>.
sigue|Después vienen <herramienta 1>, para <qué>, y <herramienta 2>, para <qué>.
recap|En resumen: <tema> es <definición corta>, y lo usas para <uso principal>.
cierre|<Frase final y llamada a seguir, sin marca>.
```
Marca de verificación: lee en voz alta cada línea; si hay una palabra en inglés sin definir, defínela o cámbiala.

## Plan visual
- **Escena de definición:** palabra del tema grande + logo oficial (si existe) en ficha blanca.
- **Piezas:** una caja de código real (mono ≥ 30 px) o un diagrama de 3–4 nodos; el código aparece línea a línea en la palabra que lo nombra, y se resalta lo que se explica.
- **Resultado:** salida real del código (se corre de verdad; no se escribe a mano).
- **Recap:** fila compacta de 5 ítems a todo el ancho (840 px).
- Cámara: mantiene el grupo visible centrado en el cuadro; ≤ 3–4 nodos por cuadro.

## Herramientas a activar
- HyperFrames/HTML para todo (código, cajas, recap).
- ElevenLabs con tiempos por palabra; ffmpeg; Whisper QA; SFX sintéticos.
- Python para generar la salida real de los ejemplos de código.
- Opcional: ManimGX si una pieza es un flujo que se dibuja (`herramientas/manim_pipeline_vertical.py`).
- No hace falta: Blender, imágenes IA.

## Checklist de QA (además de `qa/checklist.md`)
- [ ] La primera frase contiene el nombre del tema y su definición.
- [ ] Máximo ~6 ideas; cada una con contexto (qué / cómo / para qué).
- [ ] Cada fragmento de código mostrado se ejecutó y la salida en pantalla es la real.
- [ ] Ningún término en inglés sin definir; lista de pronunciaciones aplicada desde la primera toma.
- [ ] Sin analogías largas ni escenarios inventados.
- [ ] Duración 2:00–2:30 (tope 3:00).
