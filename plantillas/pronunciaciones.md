# Lista de pronunciaciones

La lista **se aprueba antes de grabar**. Clave: palabra tal como está en el guion (sin distinguir mayúsculas). Valor: lo que se envía al TTS.
Archivo de ejemplo: `pronunciaciones.example.json` (son ejemplos; adáptalos a cada tema y a la voz elegida).

Reglas:
- La respelada tiene **el mismo número de palabras** que el original (el script lo comprueba).
- Solo se respelan términos en inglés o siglas. Palabras ya adoptadas (por ejemplo «app») se dejan como están.
- La pantalla y los subtítulos conservan la escritura real; la respelada es solo para el TTS.
- Si un sonido no sale con ninguna respelada (por ejemplo «org»), no insistas: toma suelta en inglés recortada con ffmpeg y empalmada, con aprobación del usuario.
- Cada término aprobado se graba una vez y se reutiliza; un retake es de esa línea, no del reel entero.
- Whisper puede confirmar que se transcribe bien, no que suene bien: que lo escuche una persona.
