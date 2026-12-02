---
name: explicador-datahackers
description: Produce un explicador vertical (1080x1920, ~2:30, tope 2:55 en Instagram) en español, narrado por una voz y sin nadie frente a la cámara, con subtítulos palabra a palabra y cifras reales calculadas con código. Sigue la metodología del skill explicador-rápido (flujo estilo→brief→guion→voz→storyboard→cuadros de estilo→escenas→armado→revisión→render, mismas puertas y arco, mismas familias de herramientas) y añade cuatro variaciones de formato, reglas de pronunciación y QA de publicación. Úsala cuando pidan "un explicador de <tema>", "un reel de <tema>", "un video como el de Python/Databricks/Git", una serie, o copys para redes de un reel.
---

# Explicador DataHackers

Variación del skill **explicador-rápido** de Jjat00 ([repo](https://github.com/Jjat00/jjat-skills), [página](https://skills.jato.run/explicador-rapido/)). Está escrita de nuevo: no copia sus textos, scripts ni su episodio de ejemplo (ese repo no declara licencia). Conserva su metodología, el nombre de cada etapa, las puertas, el arco, las metas de duración y el conjunto de herramientas.

Este archivo es el índice que sigue el agente. El detalle está en los enlaces. Las rutas son relativas a la carpeta de esta skill.

**Qué lo hace funcionar (igual que en el original):** una idea por escena, cada revelación cae en la palabra que la motiva, y toda cifra en pantalla sale de un modelo, un benchmark o una fuente oficial. Si no hay número real, se hace una escena de concepto; lo ilustrativo se marca en pantalla.

**Qué añade esta variación:** cuatro formatos de ángulo (A–D), reglas de pronunciación y de voz por reel, copys por red, QA numérico de exportación y zonas seguras, SFX sintéticos, y una caja de herramientas con estado verificado. Ver el mapa etapa por etapa en `proceso/flujo-completo.md`.

## 0. Instalación (la primera vez)

Antes del primer episodio, revisa la máquina e instala lo que falte. Di qué vas a instalar y pide permiso antes de cualquier comando con `sudo` o que cambie el sistema. Al final, verifica con un comando (`scripts/verificar_entorno.py` y, si está HyperFrames, `npx hyperframes doctor`).

**Sistema:** Linux y macOS de forma directa. En Windows, usa WSL2 (Ubuntu).

| Qué | Para qué | Cómo (Ubuntu/WSL) | Verificar |
|---|---|---|---|
| Node.js 20+ | HyperFrames | nvm o el paquete de Node | `node -v` |
| Python 3.10+ (3.13 probado) y un venv | scripts y cálculos | `uv venv .venv --python 3.13` | `python3 --version` |
| ffmpeg con filtro rubberband | cortar, acelerar la voz sin cambiar el tono, exportar | `sudo apt install -y ffmpeg` | `ffmpeg -hide_banner -filters \| grep rubberband` |
| Chrome | render de HyperFrames y capturas | el del sistema; `npx hyperframes browser ensure` si hace falta | `npx hyperframes doctor` |
| Dependencias de esta skill | voz, SFX, QA | `uv pip install --python .venv/bin/python -r requirements-qa.txt` | el informe del entorno |
| Clave de voz | narración | variable de entorno; ver § 5 | — |

HyperFrames corre con `npx`; cada proyecto fija su versión al crearse (§ 1). Los avisos opcionales de Kokoro y MusicGen no son necesarios.

**Opcionales, solo si el episodio los pide:**

- **ManimGX**, para fórmulas que se transforman, diagramas y curvas: `uv tool install manimgx`. Guía para agentes: <https://manimgx.academa.ai/llms.txt>. Moldes en `herramientas/`.
- **Blender** o el módulo `bpy`, para tomas 3D. Molde en `herramientas/blender_toma_minima.py`.
- **Parakeet** (`npx hyperframes models install parakeet`), para transcribir una voz que no trae tiempos por palabra (HF Studio) o un video de referencia.
- **[HF Studio](https://github.com/Jjat00/hf-studio)** (MIT), si además de la voz se van a generar imágenes o video con IA desde el agente.
- Otro generador de imágenes (el que tenga el agente), para lo ilustrativo que no exista con licencia libre (§ 4).
- Modelos del tema (torch, scikit-learn, MLflow, Evidently, etc.) en un venv del proyecto, nunca en el Python del sistema. Para ML: `uv pip install --python .venv/bin/python -r requirements-ml.txt`.
- El skill original, si quieres sus scripts de armado y su episodio de ejemplo: `npx skills add Jjat00/jjat-skills` (revisa sus términos antes de redistribuir nada suyo).

Detalle de estados verificados: `herramientas/caja-de-herramientas.md`.

## Preferencias

Antes de empezar, mira si ya hay preferencias (carpeta de entrega, voz, marca). Si no, pregunta solo lo que haga falta.

| Qué | Por defecto en esta variación |
|---|---|
| Carpeta del proyecto | `videos/<tema>-explicado` en el directorio de trabajo |
| Entrega | una carpeta de entregas con el tema y la fecha |
| Estilo | se decide en la puerta 1 (`referencias/estilo.md`) |
| Voz | **se confirma en cada reel** (voz, modelo, velocidad). El original propone una voz pública latina, modelo `eleven_v4`, velocidad 1,08; no la adoptes en silencio ni la heredes del episodio anterior |
| Música | sin música, salvo que se pida |
| Formato | A, B, C o D, elegido antes de escribir el guion |

## Puertas de aprobación (no te las saltes)

El detalle está en `proceso/puertas-y-costos.md`. En este orden, y nada avanza sin el sí:

1. **Estilo** (§ 2), la primera vez o si cambia la marca.
2. **Guion** completo (§ 3), con pronunciaciones y duración estimada.
3. **Prueba de voz** de ~10 s con líneas reales del guion, con el costo a la vista, antes de pagar la toma completa (§ 5).
4. **Dos cuadros de estilo** de las escenas más representativas, antes de construir el resto (§ 6).
5. **Preview** de todo el video antes del render final (§ 8).

Toda generación de pago muestra su costo (USD o créditos) y espera el OK.

## 1. Proyecto

El flujo es **estilo → brief → guion → voz → storyboard → cuadros de estilo → escenas → armado → revisión → render**. Mapa y comandos: `proceso/flujo-completo.md`.

```bash
P=videos/<tema>-explicado
npx --yes hyperframes@latest init "$P" --non-interactive --example blank --resolution portrait
mkdir -p "$P"/{assets/fonts,assets/data,assets/media,assets/audio,assets/gen,tools,compositions/frames}
```

`init` fija la versión en `package.json`. Usa `npm run dev`, `check` y `render` (o esa versión de `npx`) durante todo el episodio. Carga `/hyperframes` al empezar. El brief se escribe con `plantillas/BRIEF.md`.

## 2. Estilo

Se decide con quien encarga el video. Tres caminos (detalle en `referencias/estilo.md`): usar el estilo base del original (está en su repo), adaptarlo a una marca, o partir de un sistema nuevo (esta variación incluye el camino de papel claro con un acento oficial del tema).

Conserva siempre: una idea por escena, un foco grande, datos en mono, revelación en la palabra, nada esencial bajo la banda de subtítulos. Los subtítulos pueden ir en un `subtitulos.json` del proyecto.

## 3. Guion

- Si hay un video de referencia, transcríbelo (`npx hyperframes transcribe ref.mp4 --language es --json`) y arma una hoja de contacto (`scripts/hoja_contacto.sh`). Cubre punto por punto lo que dice la referencia; al condensar se pierden detalles.
- Lee el episodio de ejemplo del original en su fuente (`referencias/el-ejemplo-original.md`) para el tono, el largo de cada línea y el arco. Escribe el tuyo con `plantillas/SCRIPT.md`.
- **Arco:** gancho cotidiano → la pregunta → cómo se hacía antes / por qué falla → idea clave → el mecanismo paso a paso con datos reales → cómo se hace rápido o a escala → usos → herramientas → idea central → cierre. Detalle en `referencias/arco-y-duracion.md`.
- **Metas:** ~510 palabras para 2:30 después de acelerar; 24 a 28 Lines; **tope 2:55 si va a Instagram**. Estima antes de pagar la voz (palabras ÷ ~2,8 × aceleración) y recorta escenas si se pasa.
- Español sin raya larga. Las siglas que se deletrean van separadas. Las cifras, escritas como se dicen si la voz las lee raro. La etiqueta de tono entre corchetes es para el motor de voz; no se narra.
- En esta variación, además: lista de pronunciaciones aprobada antes de grabar (`plantillas/pronunciaciones.md`); cada término en inglés se define la primera vez; sin analogías largas ni escenarios inventados. El ángulo (formato A–D) se elige aquí, no en lugar del arco.

## 4. Datos reales

Antes de diseñar escenas, calcula con herramientas de verdad cada número que vaya a salir en pantalla. Usa un venv del proyecto y scripts que escriban `assets/data/*.json`. Guarda fuentes en `assets/data/fuentes.md`.

- Elige ejemplos que muestren el **contraste** que explica el video. Si el primer modelo no separa bien, prueba otro.
- En temas de ingeniería o física, busca documentación técnica y calcula con bibliotecas reales. Toda estimación propia se marca en pantalla y se lista en créditos.
- Plantillas de esta variación: `datos-reales/benchmark_cifras.py` y, en temas de ML, `datos-reales/ml_cifras_reales.py` (scikit-learn, MLflow en SQLite, Evidently).
- Fotos y videos: Wikimedia Commons (`scripts/buscar_wikimedia.py`) y Pexels (clave opcional en el entorno), con licencia libre. Créditos en `assets/media/CREDITOS.md` y un texto corto para la descripción del post.
- **Imágenes generadas** (si hay un generador en el agente o HF Studio): solo para lo ilustrativo que no existe con licencia libre. Si el generador es de pago, muestra el costo y espera el OK. Créditos en `assets/gen/CREDITOS.md`, dejando claro que no son fotos reales. La imagen ilustra; no reemplaza un número.

## 5. Voz

Dos caminos. Ofrece HF Studio solo si también se van a generar imágenes o video; si solo hace falta la voz, ElevenLabs directo es más simple.

**Clave.** Quien encarga el video crea una clave en ElevenLabs con permiso de conversión de texto a voz (y de lectura de voces, si va a elegirla desde el agente) y la deja en la variable de entorno `ELEVENLABS_API_KEY`. Nunca se escribe en el repo ni se imprime.

**Confirmar en cada reel** la voz, el modelo y la velocidad. No se heredan.

**Esta vía (scripts propios):**

```bash
python scripts/contar_caracteres.py n.txt --pronunciaciones pron.json --saldo N
python scripts/tts_elevenlabs.py n.txt --voz-id <ID> --pronunciaciones pron.json --solo linea1 linea2 linea3
# muestra el costo; con --confirmo genera la prueba de ~10 s
python scripts/tts_elevenlabs.py n.txt --voz-id <ID> --pronunciaciones pron.json --confirmo   # toma completa, tras el OK
python scripts/validar_whisper.py n.txt --voz voz/ --modelo small
python scripts/construir_voz.py n.txt --voz voz/
```

Sin `--confirmo` no se llama a la API. Las respeladas no pueden cambiar el número de palabras. Un retake usa `--solo` y `--forzar` sobre esas claves.

**Vía del skill original** (si lo instalaste): su script de voz cuenta caracteres hasta que le pasas la bandera de generar; la prueba de ~10 s son unas 3 Lines; la toma trae tiempos por palabra. Si la voz viene de HF Studio (sin tiempos), transcribe con Parakeet o un modelo grande de Whisper en español.

**Después de la toma.** Si pasa de ~2:35, acelera con el filtro rubberband de ffmpeg (tono y formantes intactos) en vez de pagar otra. Luego corta por escena. En esta vía, `construir_voz.py` une las tomas y escribe `words.json`.

## 6. Storyboard y cuadros de estilo

- `STORYBOARD.md` con un `## Frame N` por escena (`plantillas/STORYBOARD.md`). El id de cada escena **empieza con letra**. Las revelaciones van a `palabra@seg` relativo al inicio de la escena.
- Construye primero **dos cuadros de estilo** de las escenas más representativas, con el estilo ya aprobado y cifras reales. Muéstralos en Studio (`npm run dev`) o como PNG (`scripts/render_stills.py`) y espera el sí. Esos dos cuadros son el esqueleto del resto.
- **ManimGX y Blender**, cuando la escena es una fórmula que se transforma, un diagrama que se dibuja o un objeto real en 3D. Un clip, una idea, sin texto de lectura largo. Recodifica ManimGX con `herramientas/manim_a_cfr.sh`. El clip entra a la escena como `<video>` mudo. Los números que dice la voz van en fichas HTML. Lo 3D es ilustrativo y se dice en los créditos.

## 7. El resto de las escenas

Cada escena se construye a partir de los dos cuadros aprobados y, si el tipo existe, de un modelo (tabla, benchmark, grafo, flujo, tarjetas). Si usas subagentes: un paquete por escena, las reglas del proyecto, y **como máximo 20 a la vez** (el exceso falla sin reintentarse). Un solo script de línea de tiempo por escena. Tipos y trampas: `referencias/trampas.md`.

## 8. Armado, revisión y render

1. Monta el video (vía del original: su script de armado escribe el índice, los subtítulos en grupos de 2–3 palabras y aplica la zona segura del feed de Instagram, que recorta a 4:5 por el centro; se puede desactivar si el destino no incluye Instagram). En esta vía: composición en HyperFrames, SFX con `scripts/sfx_sintetico.py` (un sonido por animación, voz por encima) y `scripts/exportar.sh`.
2. `npm run check`. Corrige cada error y sopesa cada aviso. El texto de lectura debe quedar legible tras la reducción de la zona segura (diseña de 33 px para arriba).
3. Revisión visual: `npx hyperframes snapshot --review` o `scripts/hoja_contacto.sh`, más varios cuadros a resolución completa. Busca textos encimados, escenas vacías o en negro y subtítulos fuera de banda.
4. Preview (`npm run dev` o el MP4 de preview) → puerta 5 → `npm run render` y/o `scripts/exportar.sh`.
5. Entrega: el MP4 (H.264, yuv420p, AAC estéreo, faststart, −16 LUFS), créditos para la descripción, copys en borrador (`plantillas/copys.md`; en Instagram, máximo 5 hashtags) e informe (`plantillas/informe-final.md`). **Nada se publica desde el agente.**

QA con números: `qa/checklist.md`.

## Variaciones de formato (A–D)

Se eligen **antes** de escribir el guion y no sustituyen el flujo ni el arco. Cada una recorre las mismas etapas con un ángulo distinto. Detalle en `formatos/`.

| Formato | Ángulo | Embudo típico | Archivo |
|---|---|---|---|
| **A** concepto paso a paso | un concepto o lenguaje, pieza a pieza | TOFU (descubrimiento) | `formatos/A-concepto-paso-a-paso.md` |
| **B** herramienta con capturas y clips reales | un producto que el público va a abrir | TOFU o MOFU | `formatos/B-herramienta-capturas-clips.md` |
| **C** datos reales calculados | una pregunta medible; las cifras salen de código | MOFU (prueba) | `formatos/C-datos-reales-calculados.md` |
| **D** rol, carrera o comparación | un oficio, un camino o A vs B; sirve como serie | MOFU; BOFU solo si el cierre anuncia un programa del autor y el tema es de ese servicio | `formatos/D-rol-o-comparacion.md` |

Se pueden mezclar (un B con una escena de C es normal). El cierre anuncia un programa solo cuando el tema es del servicio de quien encarga el video; en los demás casos el episodio es informativo puro.

## Reglas añadidas de esta variación

Viven en `reglas/reglas-de-produccion.md`. Las que más se rompen:

- Público principiante: cada concepto con contexto; mínima jerga en inglés, definida la primera vez.
- Confirmar la voz en cada reel. Pronunciación fonética desde la primera toma, con lista aprobada.
- Whisper valida la transcripción, no la calidad subjetiva: nunca afirmes que «suena bien».
- Marca o dominio solo en la tarjeta final y en la descripción.
- Copys distintos para TikTok, Instagram, LinkedIn y YouTube (con título fuerte), en borrador.

## Episodios cortos

Mismo flujo y mismas puertas, 3 a 8 escenas, 20 a 60 s. Basta un cuadro de estilo si son pocas escenas; la prueba de voz puede ser una sola línea. Sin cifras inventadas.

Antes de construir, lee `referencias/trampas.md`.
