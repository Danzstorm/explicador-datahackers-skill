# Formato C — Explicador con datos reales calculados

> Esta es una **variación de ángulo** sobre la metodología base (flujo, puertas, arco, metas de duración y herramientas del skill original). Las etapas no se saltan. El arco se recorre entero; este formato decide el énfasis y, si hace falta, agrupa etapas. Tope: 2:55 si el video va a Instagram.


Modelo: reels en los que cada cifra sale de código corrido de verdad. Es el formato que más diferencia el contenido.

## Cuándo usarlo
- Hay algo medible: precisión de modelos, tiempos de ejecución, tamaño de archivos, costo de una consulta, drift, latencia.
- Quieres que el espectador vea el efecto con números y no solo lo crea.
- Si no se puede calcular con una máquina normal en minutos, usa una escena de concepto sin número (jamás un número inventado).

## Longitud
2:00–2:30, 4–6 ideas (menos ideas, más profundidad). Máximo 3:00.

## Arco narrativo
1. **La pregunta**: «¿es más rápido…?», «¿cuánto cambia…?», «¿qué pasa cuando…?».
2. **Cómo se midió** (una escena): qué se corrió, con qué datos, en qué máquina. Esto da credibilidad.
3. **Resultado 1, 2, 3**: una escena por resultado, con cifra grande y gráfico simple.
4. **Por qué pasa**: la explicación del concepto, después de ver el número.
5. **Qué significa en la práctica** y cierre.

## Plantilla de guion
```
pregunta|¿<Pregunta medible>? Lo medimos.
metodo|Probamos <A> contra <B> con <datos concretos>, <N> repeticiones, en una laptop normal.
r1|Con <A> tardó <cifra1 de cifras.json>; con <B>, <cifra2>. Es <razón> veces más rápido.
r2|…
por_que|Esto pasa porque <mecanismo>, y por eso <consecuencia>.
practica|En la práctica, <qué hacer>.
cierre|…
```
Las cifras de `r1…` se **rellenan desde `cifras.json`**, no de memoria. Si el valor cambia en una nueva corrida, el guion y las pantallas cambian.

## Cómo se obtienen las cifras
- **Cualquier tema:** `datos-reales/benchmark_cifras.py` (mediana de N repeticiones, rango, versiones, máquina; verifica que ambos métodos dan el mismo resultado).
- **Temas de ML/MLOps:** `datos-reales/ml_cifras_reales.py` entrena dos modelos con scikit-learn, registra las corridas en MLflow (SQLite local), simula un cambio de datos y mide el drift con Evidently. Guarda `cifras.json`.
- **Datos:** usa conjuntos públicos incluidos en las librerías (scikit-learn trae varios) o datos sintéticos declarados como tales.
- Guarda siempre: comando, fecha, versiones y la salida cruda junto al video (`assets/data/`).
- Lo ilustrativo (por ejemplo el drift inyectado a propósito) se marca «EJEMPLO» en pantalla y se dice en la voz.

## Plan visual
- Cifras grandes (Anton 112–124) en tarjeta; barras o línea que se dibujan al ritmo de la voz.
- Una escena puede mostrar el código real que se corrió (mono ≥ 30 px) y el comando.
- Capturas de la herramienta real que produjo el número (MLflow UI, reporte de Evidently) si se tomaron; si no, tarjeta de datos.
- Fórmulas o curvas que se transforman: clip de ManimGX (`herramientas/`), un clip = una idea.

## Herramientas a activar
- Python (`datos-reales/`), `requirements-ml.txt` si es ML.
- HyperFrames/HTML; ManimGX para curvas y fórmulas; ElevenLabs; Whisper QA; SFX.
- Playwright + Chrome para capturar el reporte HTML de Evidently como imagen.
- Opcional: Blender si el objeto 3D explica la cifra (raro).

## Checklist de QA (además de `qa/checklist.md`)
- [ ] Cada cifra en pantalla y en la voz coincide con `cifras.json` (compara con un script o a mano, línea por línea).
- [ ] Se guardó el comando, la fecha y las versiones usadas.
- [ ] Ambos métodos comparados dan el mismo resultado (assert) y las condiciones son justas.
- [ ] Las cifras se redondean igual en voz y pantalla.
- [ ] Lo inyectado a propósito está marcado como EJEMPLO.
- [ ] Ninguna afirmación general («siempre es más rápido») que la medición no soporte; di «en esta prueba».
