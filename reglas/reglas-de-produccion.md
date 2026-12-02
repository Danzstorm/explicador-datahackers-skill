# Reglas de producción

Estas reglas **complementan** la metodología base (flujo, puertas, arco, metas y herramientas). No la reemplazan.

Aprendidas produciendo reels reales. Son reglas del skill: si el usuario pide otra cosa, gana el usuario, pero avisa del costo.

## Contenido
1. **Público principiante.** Explica como a alguien que empieza. Cada concepto con su contexto: qué es, para qué sirve, dónde aparece.
2. **Duración 2:00–2:30, nunca más de 3:00.** Unas 340–420 palabras según la velocidad de la voz. Si pasa, se recorta.
3. **~6 ideas bien explicadas**, no 15 rápidas. Cada una se entiende sola.
4. **Abre directo con el tema.** Sin «hola», sin rodeo, sin pregunta retórica larga.
5. **Enseña el concepto directamente.** Nada de analogías largas ni escenarios ficticios («imagina que tienes una tienda…»). Un ejemplo corto y real vale; una historia, no.
6. **Mínima jerga en inglés.** Si un término en inglés es inevitable, se define la primera vez que aparece, en español sencillo.
7. **Cifras reales o ninguna.** Todo número en pantalla sale de una fuente oficial citada en `fuentes.md` o de código corrido de verdad (`datos-reales/`). Lo ilustrativo se marca «EJEMPLO» en pantalla, con nombres inventados evidentes.
8. **Cierre.** En temas del servicio que el autor ofrece (por ejemplo Databricks), el cierre anuncia su programa. En los demás temas el video es informativo puro.
9. **Marca.** El dominio/marca del autor va solo en la tarjeta final y en la descripción; no en el cuerpo del video, ni kickers, ni etiquetas arriba.
10. Sin listas de fuentes ni disclaimers en pantalla ni en los copys, salvo que el usuario los pida.

## Voz
11. **Tono didáctico natural, no de locutor.** Voz plana (estabilidad alta) en los bloques didácticos; nada de énfasis teatral.
12. **Confirma la voz antes de grabar CADA reel** (voz, modelo, velocidad). No se hereda del reel anterior.
13. **Pronunciación fonética desde la primera toma.** Antes de grabar, se aprueba una lista de términos en inglés con su respelada para el TTS (la pantalla conserva la escritura real). Ejemplos de la lista de un autor hispanohablante: Python → «Páiton», GitHub → «git-hub»; «app» se queda «app». La respelada **no cambia el número de palabras** (el script lo comprueba).
14. **Sonidos que el TTS en español no produce** (por ejemplo «org» en «punto org»): graba ese término suelto en una toma en inglés, recórtalo con ffmpeg y empálmalo en la línea; pídele al usuario que lo apruebe. No insistas con más respeladas: el usuario ya rechazó tildes y deletreos para esto.
15. **Reutiliza y acota los retakes.** Cada línea es una llamada aparte; un término repetido se graba una vez y se reutiliza. Si una palabra falla, se regraba solo esa línea (o el término), nunca todo el reel.
16. **Whisper valida la transcripción, no la calidad subjetiva.** Si Whisper oye bien, di «Whisper transcribe correctamente»; jamás «suena bien». Ritmo, tono y naturalidad los decide una persona escuchando. Ante una diferencia en un término técnico, confirma con un modelo más grande antes de pedir un retake.

## Visual
17. **Recursos reales.** Capturas oficiales, clips de prensa o imágenes con licencia libre (`scripts/buscar_wikimedia.py`), combinados con animaciones propias. Sin imágenes de terceros con © sin aprobación del usuario. Logos oficiales, sin alterar, solo para identificar; nunca des a entender que el video es oficial.
18. **Estilo.** Papel claro (referencia: explicadores de ingeniería de fondo claro y trazo limpio) u oscuro si la marca lo pide. **Un solo acento de color con significado** tomado de la paleta oficial del tema; verde/amarillo/rojo solo para estados. Nada decorativo: cada elemento explica lo que se está diciendo.
19. **Todo el contenido, centrado en el cuadro completo** (no en el centro de la zona segura): el grupo visible centrado en x = 540.
20. **Zonas seguras de Instagram/TikTok.** Subtítulos a ~66–70 % de alto, palabra por palabra. Nada clave en el 25 % inferior (y > 1440) ni en la franja derecha (x > 940) ni arriba de y = 220.
21. **Movimiento con sentido.** Un evento cada 1–1,5 s; ninguna pantalla quieta ≥ 2 s. Cada elemento aparece en la palabra que lo nombra.
22. **Cada animación tiene su SFX sincronizado**, y la voz siempre por encima (duck de −6 dB bajo la voz).

## Entrega
23. **Exportación:** H.264 high@4.1, `yuv420p`, bt709, 30 fps, 1080x1920, AAC 192k estéreo 48 kHz, `+faststart`, −16 LUFS, pico real ≤ −1 dBTP.
24. **Copys por red** (TikTok, Instagram, LinkedIn, YouTube con título fuerte), escritos distinto en cada una y completos, sin fuentes ni disclaimers. En Instagram, máximo 5 hashtags.
25. **Nunca publiques ni posteées.** Entrega MP4 + copys en borrador.
26. **Costos visibles y puertas de aprobación** (`proceso/puertas-y-costos.md`).
