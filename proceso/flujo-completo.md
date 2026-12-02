# Flujo completo (metodología base)

El skill original define este orden y esta variación lo sigue. Nada de lo que viene después arranca si falta lo de antes.

```
estilo → brief → guion → voz → storyboard → cuadros de estilo → escenas → armado → revisión → render
```

## Mapa: etapa del original → dónde está aquí

| Etapa del original | Dónde vive en esta variación | Qué se añadió |
|---|---|---|
| 0. Instalación y `doctor` | README § Instalación; `scripts/verificar_entorno.py` | Informe del entorno sin instalar nada; estados verificados el 2026-12-01 |
| Preferencias (carpeta, voz, entrega, estilo) | `SKILL.md` § Preferencias | Confirmar la voz en **cada** reel; no heredarla |
| Puertas: estilo, guion, prueba de voz ~10 s, dos cuadros, preview | `proceso/puertas-y-costos.md` | Ensayo de TTS sin gastar (`--confirmo`); conteo de caracteres y saldo |
| 1. Proyecto (init HyperFrames, carpetas, `BRIEF.md`) | este archivo § 1; `plantillas/BRIEF.md` | — |
| 2. Estilo (`frame.md`, subtítulos, marca) | `referencias/estilo.md` | Camino de papel claro y un acento oficial del tema |
| 3. Guion (arco, ~510 palabras, 24–28 Lines, tope 2:55) | `referencias/arco-y-duracion.md`; `plantillas/SCRIPT.md` | Cuatro variaciones de ángulo (formatos A–D); lista de pronunciaciones aprobada antes de grabar |
| 4. Datos reales (modelos de verdad, Wikimedia, Pexels, imágenes IA) | `formatos/C-datos-reales-calculados.md`; `datos-reales/`; `scripts/buscar_wikimedia.py` | Plantillas de ML (sklearn, MLflow, Evidently) y de benchmark; aviso de MLflow 3 y pandas |
| 5. Voz (ElevenLabs con tiempos, o HF Studio + transcripción) | `scripts/tts_elevenlabs.py`, `construir_voz.py`, `validar_whisper.py` | Retakes acotados; respeladas que no cambian el recuento de palabras; Whisper no juzga calidad |
| 6. Storyboard y dos cuadros de estilo; ManimGX y Blender | `plantillas/STORYBOARD.md`; `herramientas/` | Moldes propios verticales y recodificación CFR de ManimGX |
| 7. Resto de escenas (paquetes, tope de 20 subagentes) | `SKILL.md` § 7 | — |
| 8. Armado, zona segura del feed, `check`, snapshot, preview, render, entrega | `scripts/exportar.sh`, `qa/` | QA numérico (exportación, sincronía, zonas, movimiento); copys por red en borrador; SFX sintéticos |
| Episodios cortos | `referencias/arco-y-duracion.md` | — |
| Trampas | `referencias/trampas.md` | Hallazgos de esta variación (MLflow, Evidently, cola de ManimGX) |

Los scripts de montaje del original (`armar.py`, `alinear.py`, `paquetes.py`, `voz_elevenlabs.py`, `palabras.py`) **no se copian aquí**. Si quieres esa vía, instálalos desde `Jjat00/jjat-skills` y úsalos junto a este skill. La metodología (etapas, puertas, arco, metas, herramientas) es la misma en las dos vías.

## 1. Proyecto

```bash
P=videos/<tema>-explicado
npx --yes hyperframes@latest init "$P" --non-interactive --example blank --resolution portrait
mkdir -p $P/{assets/fonts,assets/data,assets/media,assets/audio,assets/gen,tools,compositions/frames}
```

`init` deja fijada la versión de HyperFrames en `package.json`. Usa `npm run dev`, `npm run check` y `npm run render` (o `npx hyperframes@<esa versión>`) durante todo el episodio. Al retomar un proyecto, comprueba si hay una versión nueva (`npx hyperframes@latest upgrade --project . --check`) y di de cuál a cuál pasaste. Carga la skill `/hyperframes` al empezar.

Copia al proyecto el `BRIEF.md` a partir de `plantillas/BRIEF.md`. Campos habituales: `storyboard: yes`, `aspect: 1080x1920`, `language: es`, `length: 150s`, `angle` (concept u otro), `destination` (reels-tiktok u otro), el `message` en una frase y la voz acordada.

## 2–8. El resto de etapas

Siguen en `SKILL.md`, con el mismo numerado que el original. Las puertas y el costo, en `proceso/puertas-y-costos.md`.
