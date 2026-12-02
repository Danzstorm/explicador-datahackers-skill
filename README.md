# Explicador DataHackers

Skill para producir **reels explicativos verticales** (1080×1920, unos 2:30) en español: una voz narra, la pantalla es para los datos y los diagramas, los subtítulos van palabra a palabra y **cada cifra sale de un cálculo o de una fuente oficial**.

Es una **variación** del skill [explicador-rápido](https://github.com/Jjat00/jjat-skills) de Jjat00 ([página](https://skills.jato.run/explicador-rapido/)). Conserva su metodología —flujo, puertas, arco, metas de duración y familia de herramientas— y añade formatos, reglas y scripts propios. Está escrita de nuevo: no copia textos, código ni el episodio de ejemplo del original (ese repositorio no declara una licencia).

Este README es la guía de uso. El archivo que carga el agente es [`SKILL.md`](SKILL.md).

## Índice

1. [Qué es y para qué sirve](#qué-es-y-para-qué-sirve)
2. [Qué lo acerca al original y qué añade](#qué-lo-acerca-al-original-y-qué-añade)
3. [Mapa: etapa del original → esta variación](#mapa-etapa-del-original--esta-variación)
4. [Metodología base: flujo, arco y duración](#metodología-base-flujo-arco-y-duración)
5. [Puertas de aprobación y regla de costo](#puertas-de-aprobación-y-regla-de-costo)
6. [Cuatro formatos (variaciones, no un recambio)](#cuatro-formatos-variaciones-no-un-recambio)
7. [Requisitos e instalación](#requisitos-e-instalación)
8. [Estructura del repositorio](#estructura-del-repositorio)
9. [Caja de herramientas (estado verificado)](#caja-de-herramientas-estado-verificado)
10. [Uso de los scripts](#uso-de-los-scripts)
11. [Reglas de calidad](#reglas-de-calidad)
12. [Trampas conocidas](#trampas-conocidas)
13. [Preguntas frecuentes](#preguntas-frecuentes)
14. [Cómo contribuir](#cómo-contribuir)
15. [Licencia](#licencia)
16. [Atribución](#atribución)

## Qué es y para qué sirve

Sirve para planear, narrar, animar y exportar un explicador listo para TikTok, Instagram Reels o YouTube Shorts, sobre un tema de software, datos o ingeniería. El resultado que entrega el agente es el **MP4** más los **copys en borrador**. No publica en redes.

Úsalo cuando quieras:

- un explicador de un concepto, una herramienta, una medición o un rol;
- el siguiente episodio de una serie;
- copys para redes a partir de un reel ya hecho.

El público por defecto es principiante. Cada término difícil se explica la primera vez que aparece.

## Qué lo acerca al original y qué añade

**Se mantiene, con palabras propias y los mismos nombres de etapa:**

- el flujo `estilo → brief → guion → voz → storyboard → cuadros de estilo → escenas → armado → revisión → render`;
- las cinco puertas (estilo, guion, prueba de voz de ~10 s, dos cuadros de estilo, preview);
- la regla de mostrar el costo antes de gastar;
- el arco narrativo completo (gancho cotidiano, pregunta, por qué falla, idea clave, mecanismo con datos reales, escala, usos, herramientas, idea central, cierre);
- las metas de ~510 palabras, 24–28 escenas y ~2:30, con tope de 2:55 si el video va a Instagram;
- las herramientas: HyperFrames, ElevenLabs con tiempos por palabra, Whisper o transcripción de apoyo, ManimGX, Blender, datos reales, generación de imágenes, Wikimedia y Pexels;
- la referencia al episodio de ejemplo y a los cuadros aprobados del original, **consultados en su fuente**, no redistribuidos.

**Se añade aquí:**

- cuatro variaciones de formato (A–D) y su encaje en un embudo TOFU / MOFU / BOFU;
- reglas de pronunciación, retakes acotados y confirmación de la voz en cada reel;
- scripts propios de conteo, voz con ensayo, SFX, exportación y QA numérico;
- plantillas de brief, guion, storyboard, copys e informe;
- una caja de herramientas con lo que se llegó a ejecutar de verdad (y lo que no).

## Mapa: etapa del original → esta variación

Tabla completa y comentarios: [`proceso/flujo-completo.md`](proceso/flujo-completo.md).

| Etapa del original | Dónde está aquí |
|---|---|
| Instalación y comprobación del entorno | [Instalación](#requisitos-e-instalación), `scripts/verificar_entorno.py` |
| Preferencias (carpeta, voz, estilo) | `SKILL.md` § Preferencias |
| Puertas y costo | [`proceso/puertas-y-costos.md`](proceso/puertas-y-costos.md) |
| 1. Proyecto (init de HyperFrames, `BRIEF.md`) | `proceso/flujo-completo.md`, [`plantillas/BRIEF.md`](plantillas/BRIEF.md) |
| 2. Estilo | [`referencias/estilo.md`](referencias/estilo.md) |
| 3. Guion (arco, palabras, Lines) | [`referencias/arco-y-duracion.md`](referencias/arco-y-duracion.md), [`plantillas/SCRIPT.md`](plantillas/SCRIPT.md) |
| 4. Datos reales, stock e imágenes IA | `SKILL.md` § 4, [`datos-reales/`](datos-reales/), `scripts/buscar_wikimedia.py` |
| 5. Voz (ElevenLabs o HF Studio) | `scripts/tts_elevenlabs.py` y siguientes |
| 6. Storyboard y dos cuadros de estilo; ManimGX y Blender | [`plantillas/STORYBOARD.md`](plantillas/STORYBOARD.md), [`herramientas/`](herramientas/) |
| 7. Resto de escenas y tope de subagentes | `SKILL.md` § 7 |
| 8. Armado, zona segura, `check`, preview, render, entrega | `scripts/exportar.sh`, [`qa/`](qa/) |
| Episodios cortos | `referencias/arco-y-duracion.md` |
| Trampas | [`referencias/trampas.md`](referencias/trampas.md) |
| Episodio de ejemplo y cuadros aprobados | [`referencias/el-ejemplo-original.md`](referencias/el-ejemplo-original.md) (en el repo de origen) |

Los scripts de montaje del original no están en este repo. Si los quieres, instálalos desde su fuente (`npx skills add Jjat00/jjat-skills`) y úsalos junto a este skill.

## Metodología base: flujo, arco y duración

Orden fijo:

```
estilo → brief → guion → voz → storyboard → cuadros de estilo → escenas → armado → revisión → render
```

**Arco** (se recorre entero; los formatos A–D solo cambian el énfasis):

1. Gancho cotidiano
2. La pregunta
3. Cómo se hacía antes / por qué falla
4. Idea clave
5. Mecanismo paso a paso, con datos reales
6. Cómo se hace rápido o a escala
7. Usos
8. Herramientas
9. Idea central
10. Cierre

**Metas:** unos 2:30; ~510 palabras después de acelerar la toma; 24 a 28 escenas (cada una es una *Line* del guion). Si el destino incluye Instagram, la duración final no pasa de **2:55**: por encima de 3:00 el reel no llega a público nuevo. Antes de pagar la voz, estima palabras ÷ ~2,8 × aceleración y, si se pasa, recorta escenas (no aceleres de más).

Los episodios cortos (20–60 s, 3 a 8 escenas) usan el mismo flujo y las mismas puertas.

## Puertas de aprobación y regla de costo

Detalle: [`proceso/puertas-y-costos.md`](proceso/puertas-y-costos.md).

1. **Estilo** — la primera vez o si cambia la marca.
2. **Guion** — texto completo, pronunciaciones, duración estimada, cifras con fuente.
3. **Prueba de voz de ~10 s** — líneas reales del guion, con el costo a la vista, antes de la toma completa.
4. **Dos cuadros de estilo** — las escenas más representativas, ya con datos reales; son el esqueleto del resto.
5. **Preview** — el video completo, antes del render final.

Antes de cualquier generación de pago (voz, imágenes o video con IA) se muestra qué se va a generar, cuánto cuesta, qué saldo hay y qué quedará, y se espera el sí. Un episodio de 2:30 ronda los 3.000 caracteres. `scripts/tts_elevenlabs.py` no llama a la API hasta que le pasas `--confirmo`.

## Cuatro formatos (variaciones, no un recambio)

Se eligen **antes** de escribir el guion. No sustituyen el flujo ni el arco: son el ángulo con el que se recorren. Se pueden combinar (un B con una escena de C es habitual). Cada archivo detalla cuándo usarlo, el arco aplicado, la longitud, una plantilla de guion, el plan visual, qué herramientas activar y su checklist.

También se pueden pensar en términos de embudo (TOFU: descubrir; MOFU: comparar o comprobar; BOFU: decidir). Un mismo formato no es exclusivo de una etapa.

| Formato | Cuándo usarlo | Longitud | Embudo típico | Ejemplo de tema |
|---|---|---|---|---|
| **[A. Concepto paso a paso](formatos/A-concepto-paso-a-paso.md)** | Un concepto o lenguaje que hay que definir y armar pieza a pieza | Base: ~2:30, 24–28 escenas; puede concentrarse en ~6 ideas bien explicadas, siempre bajo 2:55 | TOFU | Qué es Python; qué es un pipeline |
| **[B. Herramienta con capturas y clips reales](formatos/B-herramienta-capturas-clips.md)** | Un producto con interfaz o consola que el público va a abrir; hace falta material visual permitido | Igual | TOFU o MOFU | Databricks, Snowflake, Git |
| **[C. Datos reales calculados](formatos/C-datos-reales-calculados.md)** | Hay una pregunta medible; cada número sale de código corrido de verdad | Igual; suele llevar menos ideas y más profundidad | MOFU (prueba) | Un modelo frente a otro; drift medido; un benchmark |
| **[D. Rol, carrera o comparación](formatos/D-rol-o-comparacion.md)** | Un oficio, un camino de aprendizaje o «A frente a B»; encaja bien como serie | Igual, un reel por entrega | MOFU; BOFU solo si el cierre anuncia un programa del autor y el tema es de ese servicio | Qué hace un ML Engineer; data drift frente a concept drift |

El cierre del video anuncia un programa únicamente cuando el tema es del servicio de quien lo encarga. En los demás casos el episodio es informativo puro.

## Requisitos e instalación

Probado el 2026-12-01 (zona America/Bogota) en Linux x86_64, Python 3.13.5, Node 24, ffmpeg 7.1.5, 8 CPU, sin GPU. Di qué vas a instalar y pide permiso antes de usar `sudo`.

### Lo que hace falta siempre

- **ffmpeg** (con el filtro `rubberband`, `ebur128` y `loudnorm`) y ffprobe. En Ubuntu: `sudo apt install -y ffmpeg`. Comprobación: `ffmpeg -hide_banner -filters | grep rubberband`.
- **Node.js 20+** y npm, para HyperFrames.
- **Python 3.10+** (3.13 verificado) y [uv](https://docs.astral.sh/uv/).
- **Chrome o Chromium**, para el render y las capturas.
- Una clave de ElevenLabs en la variable de entorno `ELEVENLABS_API_KEY` (nunca en un archivo del repo).

```bash
git clone <este-repo> explicador-datahackers-skill
cd explicador-datahackers-skill

uv venv .venv --python 3.13
uv pip install --python .venv/bin/python -r requirements-qa.txt
.venv/bin/python scripts/verificar_entorno.py
```

`requirements-qa.txt` cubre numpy, scipy, Pillow, Playwright (usa el Chrome del sistema; no hace falta `playwright install`) y faster-whisper.

### HyperFrames

No se instala como paquete global: corre con `npx`. Cada proyecto fija su versión al crearse. Verificado con HyperFrames 0.10.7 (`init`, `check` y un render vertical de 10 s).

```bash
npx --yes hyperframes@latest doctor
npx --yes hyperframes@latest init videos/mi-tema-explicado --non-interactive --example blank --resolution portrait
```

### Opcionales

```bash
# Fórmulas, diagramas y curvas animadas (verificado: ManimGX 0.1.1, render 1080×1920)
uv tool install manimgx

# Temas de ML / MLOps (verificado: scikit-learn, MLflow 3.18, Evidently 0.7.23; exige pandas<3)
uv pip install --python .venv/bin/python -r requirements-ml.txt

# Tomas 3D sin el binario de Blender (verificado: módulo bpy 5.3, motor Workbench, sin GPU; ~1 GB)
uv venv .venv-bpy --python 3.13
uv pip install --python .venv-bpy/bin/python bpy

# Skill original, para sus scripts de armado y su episodio de ejemplo (no se redistribuyen aquí)
npx skills add Jjat00/jjat-skills
```

Para usarlo como skill de un agente, apunta a esta carpeta: el `SKILL.md` está en la raíz.

## Estructura del repositorio

```
SKILL.md                         índice que sigue el agente (mismo numerado que el original)
README.md                        esta guía
reglas/reglas-de-produccion.md   reglas añadidas (pronunciación, voz, copys, marca)
proceso/
  flujo-completo.md              mapa de etapas y alta del proyecto
  puertas-y-costos.md            las cinco puertas y la regla de costo
referencias/
  arco-y-duracion.md             arco, palabras, escenas, tope de Instagram
  estilo.md                      cómo se decide el estilo
  trampas.md                     errores que ya costaron horas
  el-ejemplo-original.md         cómo leer el ejemplo en su fuente
formatos/                        A, B, C y D (ángulos sobre la base)
plantillas/
  BRIEF.md  SCRIPT.md  STORYBOARD.md
  brief.md  guion.md  pronunciaciones.md  copys.md  informe-final.md
herramientas/                    caja de herramientas + moldes de ManimGX y Blender
scripts/                         voz, SFX, exportación, Wikimedia, entorno
qa/                              checklist y comprobaciones con números
datos-reales/                    benchmark y cifras de ML
ejemplos/                        salidas reales de esos cálculos (no usarlas en un video nuevo)
requirements-qa.txt
requirements-ml.txt
```

## Caja de herramientas (estado verificado)

La tabla larga, con comandos, límites y cuándo activar cada una, está en [`herramientas/caja-de-herramientas.md`](herramientas/caja-de-herramientas.md). Resumen:

| Herramienta | Estado | Nota breve |
|---|---|---|
| HyperFrames (HTML, init / check / render) | Verificada | v0.10.7, vertical 1080×1920 |
| Chrome + Playwright | Verificada | Chrome del sistema, sin `playwright install` |
| ffmpeg (rubberband, ebur128, loudnorm, x264, AAC) | Verificada | v7.1.5; el filtro rubberband sí está |
| Whisper (faster-whisper) | Verificada (modelo `tiny`) | `small` y `medium` no se descargaron en la prueba |
| ManimGX | Verificada | v0.1.1; hay que recodificar la cola con `herramientas/manim_a_cfr.sh` |
| Blender vía `bpy` (Workbench) | Verificada | el binario `blender` y EEVEE no se probaron |
| scikit-learn, MLflow, Evidently | Verificada | MLflow 3 usa SQLite; Evidently pide `pandas<3` |
| Benchmarks en Python / NumPy | Verificada | `datos-reales/benchmark_cifras.py` |
| Wikimedia Commons | Verificada | `scripts/buscar_wikimedia.py`, sin clave |
| SFX sintetizados + exportación + QA | Verificada | un MP4 de prueba pasó las 12 comprobaciones de `qa_export.py` |
| ElevenLabs (toma real con estos scripts) | No probada aquí | hay ensayo sin gastar; no había clave en la máquina de prueba y no se usaron créditos |
| HF Studio, Parakeet, Pexels, imágenes/video IA de pago | No probada | se documentan; si cuestan, se muestra el precio antes |
| PyTorch y modelos grandes | Instalable, no probada | solo si el tema lo exige |

## Uso de los scripts

Ejecuta desde la raíz del skill (o indica rutas absolutas). Los ejemplos no gastan créditos.

### Contar antes de grabar

```bash
python scripts/contar_caracteres.py n.txt --pronunciaciones plantillas/pronunciaciones.example.json --saldo 12000
```

Imprime escenas, palabras, caracteres a enviar (≈ créditos), duración estimada y si el saldo alcanza. El archivo de pronunciaciones es un ejemplo: adáptalo al tema y apruébalo antes de grabar.

### Voz (ensayo, luego confirmación)

```bash
# No llama a la API: muestra líneas, caracteres y costo
python scripts/tts_elevenlabs.py n.txt --voz-id <ID> --pronunciaciones pron.json --velocidad 1.08

# Prueba de ~10 s, solo después del sí (sustituye linea1 linea2 linea3 por las claves reales)
ELEVENLABS_API_KEY=… python scripts/tts_elevenlabs.py n.txt --voz-id <ID> \
  --pronunciaciones pron.json --solo linea1 linea2 linea3 --confirmo

# Toma completa, solo después del sí a la prueba
ELEVENLABS_API_KEY=… python scripts/tts_elevenlabs.py n.txt --voz-id <ID> \
  --pronunciaciones pron.json --confirmo

python scripts/validar_whisper.py n.txt --voz voz/ --modelo small --pistas "Páiton, git-hub"
python scripts/construir_voz.py n.txt --voz voz/ --salida .
```

Un retake: `--solo esa_clave --forzar --confirmo`. La voz se confirma en cada reel (modelo y velocidad también).

### Cifras reales

```bash
python datos-reales/benchmark_cifras.py assets/data/cifras.json
python datos-reales/ml_cifras_reales.py assets/data
```

Los JSON de `ejemplos/` solo muestran el formato. Cada episodio corre su propio cálculo.

### ManimGX, Blender, SFX y exportación

```bash
manimgx inspect herramientas/manim_pipeline_vertical.py
manimgx render herramientas/manim_pipeline_vertical.py
bash herramientas/manim_a_cfr.sh Flujo.mp4 assets/clips/flujo.mp4 3.5

python herramientas/blender_toma_minima.py /tmp/toma --cuadros 1,45

python scripts/sfx_sintetico.py eventos.json voice.wav mezcla.wav --rel -6
bash scripts/exportar.sh video_mudo.mp4 mezcla.wav final.mp4 F4F1EA
bash scripts/hoja_contacto.sh final.mp4 hoja.png
```

### QA

```bash
python qa/qa_export.py final.mp4
python qa/qa_sincronia.py final.mp4 words.json --modelo medium
python qa/zonas_seguras.py cuadro.png --guia guia.png --bg F4F1EA
python qa/auditoria_movimiento.py mezcla_eventos.json
python scripts/render_stills.py pagina.html stills/ 0.5 3.2 10
python scripts/buscar_wikimedia.py "Python programming language logo" --n 5
```

## Reglas de calidad

Las de producción están en [`reglas/reglas-de-produccion.md`](reglas/reglas-de-produccion.md). El checklist con números, en [`qa/checklist.md`](qa/checklist.md). Lo que no se negocia:

- **Sin números inventados.** Si no hay cifra real, la escena es de concepto. Lo ilustrativo se marca en pantalla.
- **Zonas seguras de Instagram y TikTok.** Subtítulos hacia el 66–70 % de la altura. Nada esencial arriba de y = 220, a la derecha de x = 940 ni en el 25 % inferior (y > 1440). El feed de Instagram, sin abrir el reel, recorta a 4:5 por el centro: el montaje debe tenerlo en cuenta.
- **Audio listo para redes.** −16 LUFS ±1, pico real ≤ −1 dBTP, AAC 192k estéreo 48 kHz. Video: H.264, 1080×1920, yuv420p, bt709, 30 fps, `+faststart`.
- **Un sonido por animación**, con la voz por encima.
- **Whisper comprueba la transcripción**, no si «suena bien». Eso lo decide alguien escuchando.
- **Nada se publica** desde este skill.

## Trampas conocidas

Están desarrolladas en [`referencias/trampas.md`](referencias/trampas.md). Las que más repiten:

- Más de 20 subagentes a la vez fallan sin reintentarse.
- Un segundo `<script>` de línea de tiempo puede dejar la escena en negro sin que el lint lo diga.
- Un clip HDR de stock puede ralentizar todo el render: pásalo a SDR antes.
- ManimGX puede recortar la cola quieta del clip: usa `manim_a_cfr.sh`.
- MLflow 3 no acepta la carpeta `./mlruns`; Evidently no importa con pandas 3.
- Las miniaturas engañan con el tamaño de los textos y los logos.

## Preguntas frecuentes

**¿Puedo usar esto sin el skill original?** Sí. Aquí está la metodología reescrita, las plantillas y los scripts propios. El episodio de ejemplo, el estilo base detallado y los scripts de armado del original se consultan o se instalan desde su fuente.

**¿Hay que copiar el estilo oscuro del original?** No. Se puede partir de él, adaptarlo a una marca o usar papel claro. La decisión es la puerta 1. Lo que no cambia es la estructura: una idea por escena, revelación en la palabra, cifras reales, zona segura.

**¿510 palabras y 24 escenas son obligatorias en un concepto corto para principiantes?** Son la meta de la metodología base para un episodio de 2:30. Un formato A o un teaser puede agrupar etapas y llevar menos ideas, pero no se salta el arco ni las puertas, y no pasa de 2:55 si va a Instagram.

**¿Cuál es la voz por defecto?** No hay una voz heredada. Se confirma en cada reel. El original propone una voz pública latina con el modelo `eleven_v4` a velocidad 1,08; tómalo como opción, no como supuesto.

**¿Qué hago si no me alcanza el saldo de voz?** Recorta Lines, reutiliza tomas ya pagadas y limita los retakes a la línea que falla. No grabes el reel entero otra vez.

**¿Puedo vender o publicar este skill?** Mientras no haya un archivo `LICENSE`, todos los derechos están reservados. Elige una licencia (por ejemplo MIT) antes de hacerlo público. El material del original sigue en su repo y con sus términos.

**¿Dónde van las claves?** Solo en el entorno (`ELEVENLABS_API_KEY`; opcional `PEXELS_API_KEY`). Los scripts no las imprimen. `.gitignore` deja fuera audios, entornos y bases locales.

## Cómo contribuir

Este repositorio nace como skill de trabajo. Si lo mejoras:

1. Mantén la cercanía con la metodología del original (etapas, puertas, arco, metas, herramientas).
2. No copies archivos del repo de origen mientras no declare licencia.
3. No incluyas claves, saldos, audios de clientes ni datos personales.
4. Si verificas una herramienta que aquí figura como no probada, actualiza `herramientas/caja-de-herramientas.md` con la fecha y el comando.
5. Abre un issue o un pull request describiendo el cambio y cómo lo comprobaste.

## Licencia

**Pendiente de elegir.** Este repositorio no incluye un archivo `LICENSE`. Hasta que quien lo mantiene añada uno, todos los derechos están reservados.

Antes de hacerlo público: elige una licencia (por ejemplo MIT), crea el archivo `LICENSE` y relee `reglas/` por si hay algo que prefieras no publicar. En GitHub: *Settings → General → Change repository visibility → Make public*. Con la CLI:

```bash
gh repo edit <usuario>/explicador-datahackers-skill --visibility public --accept-visibility-change-consequences
```

## Atribución

- Metodología y flujo: skill **explicador-rápido** de Jjat00, [Jjat00/jjat-skills](https://github.com/Jjat00/jjat-skills), documentado en <https://skills.jato.run/explicador-rapido/>. Esta variación lo cita como inspiración y como fuente de la metodología; no redistribuye su contenido. Para usar sus scripts o su episodio de ejemplo: `npx skills add Jjat00/jjat-skills`, y consulta con su autor los términos de uso.
- Herramientas de terceros, de sus propios autores: [HyperFrames](https://github.com/heygen-com/hyperframes), [ManimGX](https://manimgx.academa.ai/), [HF Studio](https://github.com/Jjat00/hf-studio), Blender, ffmpeg, faster-whisper, ElevenLabs, MLflow, Evidently, scikit-learn, Wikimedia Commons, Pexels.
