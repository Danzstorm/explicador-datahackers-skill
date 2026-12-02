# SCRIPT — <tema>

**Voice:** <id de voz, modelo, velocidad y ajustes; se confirman en la puerta 3, no se heredan>
**Voice direction:** Tono didáctico natural, no de locutor. Voz plana en los bloques explicativos. Una toma por línea; los retakes son de esa línea.

Datos en pantalla: `assets/data/cifras.json` (solo cifras calculadas o citadas). Lo ilustrativo se marca en el texto de la escena, no en la voz como si fuera un hallazgo.

El formato de cada escena es una **Line**. Los scripts del skill original leen este esquema. En la vía de esta variación también puedes volcar cada Line a `n.txt` como `clave|texto` (sin la etiqueta de tono; esa etiqueta no se narra).

---

## Line 1 — Portada
    [curious, engaging explainer] <Tema>, explicado rápido.

## Line 2 — Gancho cotidiano
    <Una situación reconocible, en una o dos frases.>

## Line 3 — La pregunta
    <La pregunta que el episodio va a resolver.>

## Line 4 — Cómo se hacía antes
    <Cómo se resolvía esto hasta ahora.>

## Line 5 — Por qué falla
    <Qué rompe ese enfoque, con un contraste concreto (si hay cifra, sale de cifras.json).>

## Line 6 — Idea clave
    <La definición o el mecanismo, en una frase.>

## Line 7 — Mecanismo (sigue una Line por paso, hasta completar 24–28 en un episodio de ~2:30)
    <Qué es, cómo se ve, para qué sirve. Cada término en inglés se define la primera vez.>

## Line N — A escala
    <Cómo se hace rápido o a escala.>

## Line N — Usos
    <Dos o tres usos reales.>

## Line N — Herramientas
    <Herramientas, una frase cada una.>

## Line N — Idea central
    <Recap en una frase.>

## Line N — Cierre
    <Cierre según el tema.>

---

Antes de la puerta del guion: cuenta palabras y estima la duración (`python scripts/contar_caracteres.py`). Objetivo ~510 palabras para 2:30; tope 2:55 si va a Instagram. Si se pasa, recorta Lines.
