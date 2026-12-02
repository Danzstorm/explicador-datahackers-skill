---
flow: automation
storyboard: yes
message: "<la idea del episodio en una sola frase>"
destination: reels-tiktok
aspect: 1080x1920
language: es
audience: "<quién lo va a ver>"
length: 150s
angle: concept
voice: "<voz, modelo y velocidad, a confirmar en la puerta 3>"
format: "<A concepto | B herramienta | C datos reales | D rol o comparación; se puede indicar uno secundario>"
funnel: "<TOFU | MOFU | BOFU>"
---

## Intent

Qué episodio es (número de una serie, si aplica), qué problema resuelve y qué se van a llevar. Narrado por una voz, sin nadie frente a la cámara.

## Assets

- `assets/data/` — cifras reales (JSON de los scripts en `datos-reales/` u otros cálculos), con `fuentes.md`.
- `assets/media/` — capturas, clips e imágenes de licencia libre, con créditos.
- `assets/gen/` — solo ilustraciones generadas, marcadas como tales.

## Customizations

- Formato (A–D) y cómo recorre el arco base.
- Estilo (base oscuro del original, marca, o papel claro).
- Cierre: informativo puro, o anuncio del programa si el tema es del servicio de quien encarga el video.

## Notes

- Puertas: estilo, guion, prueba de voz de ~10 s, dos cuadros de estilo, preview.
- Español sin raya larga. Las siglas que se deletrean van separadas. Las cifras, escritas como se dicen si la voz las lee raro.
- Lista de pronunciaciones aprobada antes de grabar (`plantillas/pronunciaciones.md`).
