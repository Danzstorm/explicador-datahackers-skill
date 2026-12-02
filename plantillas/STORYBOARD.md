---
format: 1080x1920
duration: <segundos, se rellena con los tiempos de la voz>
message: "<la misma frase que en el BRIEF>"
arc: "Gancho cotidiano → pregunta → cómo se hacía antes / por qué falla → idea clave → mecanismo con datos reales → a escala → usos → herramientas → idea central → cierre"
audience: "<quién lo ve>"
mode: collaborative
music: none
---

# STORYBOARD — <tema>

Una entrada `## Frame N — Título` por escena, en el mismo orden que las Lines del guion.

Campos de cada Frame:

- `src:` `compositions/frames/<id>.html` — el **id empieza con letra** (`e01-gancho`, no `01-gancho`): también es un selector CSS y uno que empieza por número no es válido.
- `transition_in:` `crossfade` o `cut`
- `scene:` qué se ve (una idea, un foco grande)
- `voiceover:` el texto de esa Line
- `duration:` y `words:` `palabra@seg` relativos al inicio de la escena (se pueden rellenar cuando ya está la voz)
- Continuidad: qué elemento reaparece igual en varias escenas
- Colores por rol (un acento con significado; no decorativo)

Modelo de un Frame:

## Frame 1 — Portada

- status: draft
- src: compositions/frames/e01-portada.html
- transition_in: cut
- scene: El nombre del tema, grande; logo oficial si aplica, en ficha, sin alterar.
- voiceover: <texto de la Line 1>
- duration:
- words:

Cuando la voz está lista, rellena `duration` y `words` a partir de `words.json` (vía de esta variación) o de `audio_meta.json` (vía del skill original).
