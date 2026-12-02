# Puertas de aprobación y regla de costo

Una puerta es un punto donde te detienes y la persona que encarga el video dice sí. Sin sí, no se pasa. Mostrar el costo es parte de la puerta. El orden y el conjunto son los del skill original; no se saltan ni se reordenan.

## Regla de costo

- **Antes de generar cualquier cosa de pago** (voz, imágenes o video con IA, APIs) muestra: qué vas a generar, cuánto cuesta (créditos o USD, según el plan), cuánto saldo hay y cuánto quedará. Espera el OK.
- **Voz:** un episodio de ~2:30 ronda los 3.000 caracteres. 1 carácter ≈ 1 crédito en muchos planes de ElevenLabs; confirma la tarifa de tu plan y de tu modelo. Cuenta el texto **después** de aplicar las respeladas, que es lo que se envía: `python scripts/contar_caracteres.py SCRIPT-o-n.txt --pronunciaciones pron.json --saldo N`.
- Si no puedes consultar el saldo (no hay clave en esa máquina), dilo: «saldo no verificado», y pide que lo confirmen. No uses un saldo viejo como si fuera actual.
- `scripts/tts_elevenlabs.py` es un ensayo hasta que le pasas `--confirmo`. Sin esa bandera no llama a la API. (En la vía del skill original, el script de voz cuenta caracteres hasta que le pasas su bandera de generar.)
- Los retakes también cuestan: antes de uno, di cuántos caracteres son.
- No generes «por si acaso». El máximo antes de aprobar la toma completa es una prueba de ~10 s con líneas reales del guion (unas 3 Lines; en un episodio corto, 1).

## Las puertas, en este orden

El trabajo entre puertas sigue el flujo `estilo → brief → guion → voz → storyboard → cuadros de estilo → escenas → armado → revisión → render`. Las puertas son cinco:

| # | Puerta | Cuándo | Qué se muestra | Qué se aprueba |
|---|---|---|---|---|
| 1 | **Estilo** | La primera vez, o si cambia la marca | Paleta, claro/oscuro, fuentes, un acento; una captura de referencia si existe | El look de la serie |
| 2 | **Guion** | Tras la investigación y, si aplica, los cálculos reales | Texto completo por Line, recuento de palabras, duración estimada, lista de pronunciaciones, cifras con fuente | El texto, el arco y cómo se dicen los términos |
| 3 | **Prueba de voz (~10 s)** | Antes de pagar la toma completa | Voz, modelo, velocidad, caracteres/créditos o USD, saldo; el audio de 2–3 Lines reales | La voz y el costo de la toma |
| 4 | **Dos cuadros de estilo** | Tras el storyboard, antes de construir el resto de escenas | Dos PNG o la vista en Studio, con el contenido real de las dos escenas más representativas | El diseño con datos reales; son el esqueleto del resto |
| 5 | **Preview** | Tras el armado y la revisión | El video completo (con subtítulos y SFX) y una hoja de capturas | El render final |

Después del render: copys por red en borrador (`plantillas/copys.md`). La publicación la hace quien encarga el video, nunca el agente.

## Cómo presentar una puerta

Corto: qué hay, qué se decide, qué cuesta lo siguiente. Si hay una duda de contenido (dos cifras oficiales que no coinciden, un término sin pronunciación clara), ponla en la puerta del guion, no la escondas.
