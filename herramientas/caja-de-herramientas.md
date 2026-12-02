# Caja de herramientas

Esta lista cubre **todas** las familias de herramientas del skill original (HyperFrames, ElevenLabs con tiempos, Whisper, ManimGX, Blender, datos reales, generación de imágenes, Wikimedia, Pexels, HF Studio) más las de esta variación (SFX, QA, scripts de ML). El mapa de etapas está en `proceso/flujo-completo.md`.

El skill original usa muchas más herramientas de las que solemos activar. Aquí está el mapa completo, con el **estado real** de cada una en la máquina de trabajo (verificado el 2026-12-01, zona America/Bogota; Linux x86_64, Python 3.13.5, 8 CPU, sin GPU).

**Cómo leer el estado**
- ✅ **Verificada**: se ejecutó de verdad en esa fecha y funcionó (se indica qué se probó).
- 🟡 **Instalable**: no estaba instalada o no se usó a fondo; hay comando de instalación y, si se dice, se probó parcialmente.
- ⚪ **No probada**: no se pudo o no se quiso probar (cuesta dinero, necesita clave, o es pesada).

Para ver el estado de TU máquina en este momento: `python scripts/verificar_entorno.py`.

| Herramienta | Para qué | Estado | Qué se probó / límites | Instalación | Actívala cuando… |
|---|---|---|---|---|---|
| **HyperFrames (HTML)** | componer escenas en HTML y renderizarlas a video | ✅ Verificada | `npx hyperframes@latest` v0.10.7: `init --example blank --resolution portrait`, `check` y `render` (10 s, 1080x1920, 300 cuadros en 4,3 s, CPU). `doctor` marca como NO instalados y opcionales: whisper-cpp, Kokoro, MusicGen, Docker | `npx --yes hyperframes@latest init <proyecto> --non-interactive --example blank --resolution portrait` (usa el Chrome del sistema) | siempre: es el motor de todas las escenas |
| **Chrome + Playwright** | cuadros fijos y medir layout de una página HTML | ✅ Verificada | Chrome 156 del sistema + `playwright` (sin `playwright install`); `scripts/render_stills.py` captura PNG 1080x1920 | `uv pip install playwright` (y tener Chrome) | revisar estilo, hoja de cuadros, QA de layout |
| **ElevenLabs con tiempos por palabra** | la voz y los tiempos de cada palabra para subtítulos | ⚪ No probada ahora | `scripts/tts_elevenlabs.py` verificado solo en **ensayo** y sin clave (falla con mensaje claro); `construir_voz.py` verificado con alineaciones simuladas. **No hay `ELEVENLABS_API_KEY` en esta máquina y no se gastó ningún crédito.** El servicio sí se usó antes en reels reales | `export ELEVENLABS_API_KEY=…` (no la pegues en archivos) | siempre, tras la puerta de voz y de costo |
| **ffmpeg / ffprobe** | codificar, mezclar, medir volumen, recortar clips | ✅ Verificada | v7.1.5 con libx264 y aac; filtros `rubberband`, `ebur128`, `loudnorm`, `sidechaincompress`, `silencedetect`. `exportar.sh` y `qa_export.py` probados de punta a punta (12 de 12 comprobaciones OK). **Corrección:** el filtro `rubberband` de ffmpeg SÍ está; lo que no existe es el programa `rubberband` suelto, y no hace falta | `sudo apt install -y ffmpeg` | siempre |
| **Whisper (QA de transcripción)** | validar lo que dice cada toma y el sincronismo de subtítulos | ✅ Verificada (modelo tiny) | `faster-whisper` 1.2.1: modelo `tiny` cargó y transcribió «hola» de un audio libre de Wikimedia; `validar_whisper.py` y `qa_sincronia.py` ejecutados. Los modelos `small`/`medium` NO se descargaron en la prueba. Pasa el audio como arreglo (ruta de archivo falló por un desajuste de versiones de PyAV en esa instalación) | `uv pip install faster-whisper` | siempre; `medium` para confirmar un término dudoso |
| **ManimGX** | fórmulas que se transforman, diagramas y curvas animadas, 3D simple | ✅ Verificada | v0.1.1 con `uv tool install manimgx` (corrió sobre Python 3.13). `inspect` y `render` de `manim_pipeline_vertical.py`: 3,5 s a 1080x1920/30 fps en ~2 s sin GPU. Ojo: el render pierde la cola quieta → pasar por `herramientas/manim_a_cfr.sh`. El paquete `manim` normal NO es esto | `uv tool install manimgx` (sin ffmpeg ni LaTeX; guía para agentes: manimgx.academa.ai/llms.txt) | una fórmula, un flujo que se dibuja, una curva, una transformación |
| **Blender (3D)** | objetos 3D con cámara y luz | ✅ Verificada vía `bpy` (Workbench) · ⚪ binario/EEVEE no probados | El binario `blender` no está instalado. El módulo `bpy` 5.3.0 se instaló con pip (≈1 GB) y `blender_toma_minima.py` renderizó cuadros 1080x1920 con el motor Workbench sin GPU (Vulkan no disponible). EEVEE (mejor luz) no se probó | `uv venv --python 3.13 .venv && uv pip install bpy` (o instalar Blender de blender.org) | cuando un objeto real en 3D explica el concepto; es raro y siempre ilustrativo |
| **Datos reales: scikit-learn** | entrenar modelos pequeños y medir | ✅ Verificada | sklearn 1.9.1: `datos-reales/ml_cifras_reales.py` entrenó regresión logística y random forest (accuracy 0,930 y 0,953 en esa corrida) | `uv pip install -r requirements-ml.txt` | formato C de temas de ML |
| **MLflow** | registrar corridas, parámetros y métricas | ✅ Verificada | v3.18: registró 2 corridas. **Aviso:** MLflow 3 bloquea la carpeta `./mlruns`; usa `sqlite:///…` (el script ya lo hace) | `uv pip install mlflow` | MLOps: registro de experimentos |
| **Evidently** | reportes de drift de datos | ✅ Verificada | v0.7.23 midió 1 de 30 columnas con drift tras desplazar una a propósito. **Aviso:** exige `pandas<3` | `uv pip install evidently "pandas<3"` | MLOps: monitoreo y drift |
| **Benchmarks en Python** | tiempos reales de dos métodos | ✅ Verificada | `datos-reales/benchmark_cifras.py` (for vs NumPy: ~65x en esa corrida) | solo Python + NumPy | formato C de cualquier tema |
| **PyTorch / modelos grandes** | embeddings, visión, redes | 🟡 Instalable, no probada | No instalado; pesado. Solo si el tema lo exige | `uv pip install torch --index-url https://download.pytorch.org/whl/cpu` | temas de deep learning |
| **Generación de imágenes / video con IA** | ilustraciones o tomas que no existen con licencia libre | ⚪ No probada | Depende del generador del agente o de HF Studio (del skill original). Suele costar: mostrar el costo antes. Lo generado va marcado como ilustrativo | según el generador | solo para lo ilustrativo, nunca para capturas de productos |
| **Imágenes libres: Wikimedia Commons** | fotos y gráficos con licencia y autor | ✅ Verificada | `scripts/buscar_wikimedia.py` consultó la API (sin clave), filtró por licencia libre y descargó un archivo | sin instalación | formato B, material de referencia |
| **Imágenes libres: Pexels** | fotos/clips de stock | ⚪ No probada | Necesita clave gratuita (`PEXELS_API_KEY`, no definida aquí). Revisa su licencia antes de usar | crear cuenta y clave en pexels.com/api | b-roll genérico (poco usado: no es contenido decorativo) |
| **SFX sintetizados** | un sonido por animación, sin derechos | ✅ Verificada | `scripts/sfx_sintetico.py`: 7 tipos, fusión de eventos, duck −6 dB bajo la voz; mezcla pasada por `exportar.sh` y medida a −16,2 LUFS | `uv pip install numpy scipy` | siempre |
| **HF Studio / Parakeet (del skill original)** | generar imágenes/voz alternativa; transcribir sin tiempos | ⚪ No probadas | No se instalaron. Instrucciones en el repo original | ver repo original | si quieres generar imágenes con su estudio |

## Cómo se instaló lo verificado (sin tocar el sistema)
Todo salvo ffmpeg, Node y Chrome se instaló en entornos aparte, sin `sudo`:
```bash
uv venv .venv --python 3.13
uv pip install --python .venv/bin/python -r requirements-qa.txt -r requirements-ml.txt
uv tool install manimgx
npx --yes hyperframes@latest doctor
```
`bpy` (≈1 GB) va en su propio entorno: `uv venv .venv-bpy --python 3.13 && uv pip install --python .venv-bpy/bin/python bpy`.

## Cuánto potencial extra hay (resumen honesto)
- **Ya usado:** HyperFrames/HTML, ElevenLabs, ffmpeg, Whisper, SFX.
- **Disponible y verificado, aún poco usado:** ManimGX (fórmulas, flujos que se dibujan), datos reales con sklearn/MLflow/Evidently, benchmarks, Wikimedia, `bpy` (3D simple).
- **Por probar:** voz real con el pipeline nuevo (necesita clave y créditos), Whisper `medium`, EEVEE, Pexels, generadores de imágenes con costo.
- **Límites reales:** sin GPU el 3D se limita a Workbench; Evidently pide `pandas<3`; MLflow 3 no admite la carpeta de archivos por defecto; el render de ManimGX pierde la cola quieta.
