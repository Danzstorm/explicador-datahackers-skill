# Checklist de QA (con números)

Reporta valores, no «se ve bien». Repite hasta que todo esté en verde.

## Audio
- [ ] Whisper por línea (`scripts/validar_whisper.py`): diferencias solo en términos ya aprobados o resueltas con un retake acotado. Reporta «transcribe correctamente», nunca «suena bien».
- [ ] Sincronismo (`qa/qa_sincronia.py` con `medium`): ≥ 97 % de palabras emparejadas, desfase mediano ±80 ms, p95 < 300 ms.
- [ ] SFX: un sonido por animación; la voz siempre por encima (duck −6 dB); revisar `mezcla_eventos.json` para que no se fusionen los golpes clave.
- [ ] Volumen: −16 LUFS ±1 y pico real ≤ −1 dBTP (`qa/qa_export.py`).

## Imagen
- [ ] La página sin errores de JavaScript (`render_stills.py` imprime `pageerror`).
- [ ] Layout cada 0,2 s: contenido centrado en x = 540 ±16, nada arriba de y = 220, tinta ≤ x 940, base ≤ y 1186, sin solapes, texto ≥ 33 px (mono ≥ 30), logos con relación de aspecto ±3 %, caja principal ≥ 780 px de ancho.
- [ ] Zonas seguras en 3–4 cuadros (`qa/zonas_seguras.py --guia`): 0 % de tinta en las zonas prohibidas (excepto tarjeta final).
- [ ] Movimiento: ningún hueco ≥ 2 s (`qa/auditoria_movimiento.py`).
- [ ] Miradas humanas: hoja de 24 cuadros **y** varios cuadros a resolución completa (las miniaturas engañan con el tamaño).
- [ ] Capturas/clips: fuente y licencia registradas; nada © sin aprobación.

## Exportación
- [ ] `python qa/qa_export.py final.mp4`: H.264, 1080x1920, yuv420p, bt709, 30 fps, AAC estéreo 48 kHz, faststart, duración ≤ 3:00 (objetivo 2:00–2:30).

## Contenido
- [ ] ~6 ideas, cada una con contexto; abre directo; sin analogías largas ni escenarios inventados.
- [ ] Toda cifra tiene fuente o viene de `cifras.json`; lo ilustrativo dice EJEMPLO.
- [ ] Cierre correcto según el tema; marca solo en tarjeta final y descripción.
- [ ] Copys por red en borrador; nada publicado.

## Errores frecuentes (ya costaron horas)
- Una cue por palabra que coincide con una subcadena («hora» dentro de «ahora»): casa tokens completos o usa el n-ésimo o un tiempo.
- La última palabra de una línea se pasa del final de la toma: deja margen y recorta al final del clip.
- Una rejilla se desborda sin avisar: columnas × ancho + huecos debe caber en 840 px.
- Dos `const` iguales en dos `<script>` dejan el render en blanco.
- Whisper puede omitir un segmento: confirma con `ffmpeg -af silencedetect` y vuelve a correrlo.
- Un clip de ManimGX pierde la cola quieta: pasa por `herramientas/manim_a_cfr.sh`.
- Los SFX simultáneos se fusionan: revisa la bitácora de eventos.
