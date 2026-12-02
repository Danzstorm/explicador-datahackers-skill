# Formato B — Herramienta o producto con capturas y clips reales

> Esta es una **variación de ángulo** sobre la metodología base (flujo, puertas, arco, metas de duración y herramientas del skill original). Las etapas no se saltan. El arco se recorre entero; este formato decide el énfasis y, si hace falta, agrupa etapas. Tope: 2:55 si el video va a Instagram.


Modelo: los explicadores de Databricks, Snowflake y Git. Se enseña una herramienta que el público va a abrir.

## Cuándo usarlo
- El tema es un producto con interfaz o CLI: Databricks, Snowflake, Git/GitHub, Azure DevOps, dbt, Airflow.
- Lo valioso es que el espectador reconozca la pantalla cuando la abra.
- No uses B si no puedes obtener material visual real y permitido (capturas oficiales, documentación, clips de prensa o con licencia). Sin material real, usa A.

## Longitud
2:00–2:30, ~6 ideas. Máximo 3:00.

## Arco narrativo
1. **Qué es y para qué sirve**, en una frase y con su logo oficial.
2. **El mapa**: las 4–6 partes de la herramienta en una sola pantalla (esto se muestra, no se improvisa).
3. **Un recorrido real**: una tarea típica de punta a punta (por ejemplo, subir datos → transformarlos → consultarlos), con capturas reales de cada paso.
4. **Un concepto por escena** (≈6): qué es, dónde está en la interfaz, para qué sirve.
5. **Qué lo distingue** de lo que el público ya conoce (comparación factual, no marketing).
6. **Recap + cierre.** Si el tema es del servicio que ofrece el autor (p. ej. Databricks) el cierre anuncia su programa; en otros temas, informativo puro.

## Plantilla de guion
```
que|<Herramienta> es <definición oficial en palabras simples>. Se usa para <tarea principal>.
mapa|Tiene <N> partes: <parte 1>, <parte 2>, <parte 3>… Veamos cada una.
recorrido|Una tarea típica: <paso 1>, luego <paso 2> y al final <paso 3>.
c1|<Concepto 1> es <definición>. En la pantalla lo encuentras en <lugar de la interfaz>. Sirve para <problema>.
c2|…
distingue|A diferencia de <alternativa conocida>, <herramienta> <diferencia verificable>.
recap|En resumen: <tres frases cortas>.
cierre|<Cierre según el tema>.
```

## Plan visual
- **Material real:** capturas de la documentación o del producto con permiso/uso permitido, clips de prensa o imágenes de Wikimedia con licencia libre (`scripts/buscar_wikimedia.py`; registra licencia y autor en `fuentes.md`). Si graba el propio usuario, se pide la grabación; no se inventan pantallas.
- **Combinar** captura real + animación propia encima: un recuadro que se dibuja sobre el botón que se nombra, un zoom al panel, una flecha entre pasos.
- Recorta y amplía la captura para que el elemento nombrado ocupe ≥ 780 px de ancho; nunca una captura minúscula en medio del vacío.
- **Logos oficiales** de la herramienta y de las tecnologías que menciona, grandes (108 px en ficha de 140; 160–196 px en rejilla), sin deformar, solo para identificar.
- **Paleta:** un acento tomado de la paleta oficial de la herramienta.
- Si no hay captura de un paso, dibuja un diagrama de concepto; no pongas una captura de otra cosa.

## Herramientas a activar
- HyperFrames/HTML (capturas recortadas + overlays); ffmpeg para recortar clips (`-ss -t`, `crop`, `scale`).
- `scripts/buscar_wikimedia.py` y las páginas de prensa oficiales para material.
- ElevenLabs, Whisper QA, SFX.
- Opcional: ManimGX para el «mapa» animado; imágenes IA solo para lo ilustrativo y marcado como tal.
- Opcional: formato C para una escena con una cifra real (por ejemplo tiempo de una consulta ejecutada de verdad).

## Checklist de QA (además de `qa/checklist.md`)
- [ ] Cada captura/clip tiene fuente y licencia en `assets/data/fuentes.md`.
- [ ] Ninguna imagen © de terceros sin aprobación del usuario.
- [ ] Nombres de menús/botones exactamente como en la interfaz actual (verifica la versión del producto).
- [ ] Los datos de planes, precios y límites salen de la página oficial el día del guion; anota la fecha.
- [ ] El acento viene de la paleta oficial; logos sin deformar (relación de aspecto ±3 %).
- [ ] Nada sugiere que el video es oficial del producto.
- [ ] Cierre correcto según el tema (anuncio solo si el tema es del servicio del autor).
