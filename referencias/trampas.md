# Trampas conocidas

Aprendidas al producir episodios y al verificar las herramientas de esta variación. Léelas antes de construir. No sustituyen el archivo de trampas del skill original (está en su repo; instálalo para leerlo entero).

## Subagentes
- No lances más de 20 a la vez: el exceso falla y no se reintenta. Trabaja en tandas y anota qué escenas quedaron fuera.
- Cada escena lleva un solo script de línea de tiempo (el que carga GSAP no cuenta). Un bloque de más, copiado de otra escena, puede dejar el cuadro en negro sin que el lint lo detecte.

## Subtítulos y zonas
- La banda de subtítulos se arma con el script de montaje. Si editas el HTML de subtítulos a mano, se pierde al volver a armar.
- El feed de Instagram, sin abrir el reel, recorta a 4:5 por el centro y se come la parte alta. El montaje del skill original baja y reduce el cuadro para que el contenido caiga en la zona visible. Para TikTok o Shorts se puede desactivar esa compensación; no la desactives si el destino incluye Instagram.
- Una cue por subcadena («hora» dentro de «ahora») dispara la revelación en el momento equivocado: casa tokens completos, el n-ésimo o un tiempo absoluto.

## Voz
- Si entre dos líneas casi no hay pausa, un corte a mitad de camino puede morder la primera o la última palabra. Deja margen y recorta al final real de la toma.
- Whisper (sobre todo modelos chicos) puede transcribir mal o traducir. En español usa un modelo grande para alinear, o los tiempos que trae ElevenLabs. Esta variación usa Whisper para validar la transcripción, no para afirmar que la voz «suena bien».
- Un retake es de una línea (o de un término), nunca de todo el reel. Reutiliza las tomas de términos ya aprobados.
- Si un sonido no sale en español (por ejemplo un dominio «punto org»), no insistas con más respeladas: toma suelta en inglés, recorte con ffmpeg y aprobación de esa pieza.

## Datos reales
- Un modelo pesado en CPU puede ser inviable; prueba uno más ligero o una resolución menor antes de inventar el número.
- Elige el ejemplo que muestre el contraste que explica el video. Si el primer modelo no separa bien, prueba otro y documenta por qué.
- MLflow 3 ya no acepta la carpeta `./mlruns` por defecto: usa SQLite (`sqlite:///…`), como hace `datos-reales/ml_cifras_reales.py`.
- Evidently 0.7.x falla al importar con pandas 3: instala `pandas<3`.
- Lo ilustrativo (un drift inyectado a propósito, una foto generada) se marca «EJEMPLO» o «ilustrativo» en pantalla. La imagen no sustituye un número.

## Render y clips
- Un solo clip HDR (típico de stock grabado en teléfono) puede disparar un modo de composición lento y filtrar mal otras escenas. Revisa el espacio de color con ffprobe y convierte a SDR (bt709, yuv420p) antes de montar.
- El render de ManimGX puede dejar cuadros variables y perder la cola quieta (un clip de 3,5 s llegó a salir en 2,93 s). Pásalo por `herramientas/manim_a_cfr.sh` con la duración exacta de la escena.
- Las miniaturas engañan con el tamaño: mira también cuadros a resolución completa.
- Una rejilla se desborda en silencio: columnas × ancho + huecos debe caber en el ancho de columna (840 px en el sistema de esta variación).
- Los SFX que caen en el mismo par de cuadros se fusionan: revisa la bitácora de eventos para que no desaparezca el golpe clave.

## Exportación
- `fps=30` solo, sin rellenar la cola, acorta el video. Si mezclas un clip y un audio de distinta duración, alinea antes o usa `tpad`.
- Mide el volumen del archivo final (ebur128), no el de la mezcla suelta.
