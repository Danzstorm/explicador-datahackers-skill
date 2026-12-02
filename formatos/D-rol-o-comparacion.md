# Formato D — Rol/carrera o comparación (serie)

> Esta es una **variación de ángulo** sobre la metodología base (flujo, puertas, arco, metas de duración y herramientas del skill original). Las etapas no se saltan. El arco se recorre entero; este formato decide el énfasis y, si hace falta, agrupa etapas. Tope: 2:55 si el video va a Instagram.


Modelo: la serie de «qué hace un ML Engineer», «qué es MLOps», «A vs B». Explica un rol, un camino o la diferencia entre dos cosas.

## Cuándo usarlo
- El tema es un rol (Data Engineer, ML Engineer, Analytics Engineer), un camino de aprendizaje o una comparación (data drift vs concept drift, batch vs tiempo real, ETL vs ELT).
- Funciona muy bien como **serie**: cada reel se entiende solo, pero se enlazan («en el siguiente: …»).
- No uses D para vender: la comparación es factual. Si se menciona el programa del autor, solo en el cierre y solo cuando el tema es del servicio del autor.

## Longitud
2:00–2:30 por reel, ~6 ideas. Una serie de 3–5 reels, de principiante a avanzado. Máximo 3:00 cada uno.

## Arco narrativo
**Rol:** qué problema resuelve el rol → qué hace en el día a día (recorrido de punta a punta, en pasos) → qué herramientas usa (una frase cada una) → en qué se diferencia de roles vecinos → qué aprender primero.
**Comparación:** las dos cosas definidas en una frase cada una → la diferencia clave (una sola) → cuándo conviene cada una → un caso real → recap.
En ambos: cada concepto con contexto, y el término en inglés se define la primera vez.

## Plantilla de guion — rol
```
rol|<Rol> es la persona que <qué hace en una frase>. Existe porque <problema que resuelve>.
recorrido1|Primero <paso 1 del trabajo>, que consiste en <qué es>.
recorrido2|Después <paso 2>…
herram|Para eso usa <herramienta 1>, para <qué>; <herramienta 2>, para <qué>.
vecinos|No es lo mismo que <rol vecino>: ese <diferencia>.
empezar|Para empezar, aprende <1>, luego <2>.
cierre|En el siguiente reel: <tema siguiente de la serie>.
```
## Plantilla de guion — comparación
```
a|<A> es <definición>.
b|<B> es <definición>.
diferencia|La diferencia clave: <A> <rasgo>, mientras <B> <rasgo>.
cuando|Usa <A> cuando <condición>; usa <B> cuando <condición>.
caso|Por ejemplo, <caso real y breve>.
recap|…
```

## Plan visual
- Línea de pasos vertical (el recorrido), de 3–4 nodos por cuadro, con la cámara bajando por el flujo.
- Comparación: dos tarjetas lado a lado (o apiladas), un solo eje de diferencia resaltado con el acento.
- Logos oficiales de herramientas; capturas reales si la herramienta se enseña (→ B).
- Para ML/MLOps, un diagrama propio del ciclo de vida (datos → entrenamiento → registro → despliegue → monitoreo → reentrenamiento). Si se adapta un diagrama de una fuente, se cita y se dibuja de nuevo.
- Una cifra real solo si sale de código (→ C), por ejemplo un drift medido.

## Herramientas a activar
- HyperFrames/HTML; ManimGX para el ciclo de vida animado; ElevenLabs; Whisper QA; SFX.
- Investigación oficial documentada (qué hace el rol según ofertas, documentación de proveedores, etc.) en `assets/data/fuentes.md`.
- Para series: una hoja de serie (lista de reels, estado, tema siguiente) y reutilización de tomas de términos repetidos entre reels, siempre con la voz confirmada en cada uno.

## Checklist de QA (además de `qa/checklist.md`)
- [ ] El rol/comparación se define en la primera frase.
- [ ] La diferencia clave es UNA y se puede decir en una frase.
- [ ] Las afirmaciones sobre el mercado (salarios, demanda) tienen fuente y fecha, o se omiten.
- [ ] Nada de comparar con competidores nombrando precios o promesas sin verificar la página oficial el día del guion.
- [ ] La serie tiene un hilo claro: este reel termina señalando el siguiente.
- [ ] Cierre correcto según el tema.
