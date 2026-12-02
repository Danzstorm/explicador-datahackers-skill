# herramientas/

- `caja-de-herramientas.md`: mapa de herramientas y su estado verificado.
- `manim_pipeline_vertical.py`: escena de ManimGX en vertical (molde). `manimgx inspect` y `manimgx render`.
- `manim_a_cfr.sh`: recodifica el clip de ManimGX a 30 fps constantes y duración exacta.
- `blender_toma_minima.py`: toma 3D mínima con `bpy` (Workbench, sin GPU).

Cómo entra un clip a la composición HTML:
```html
<video class="clip" src="assets/clips/flujo.mp4" muted playsinline data-start="12.4" data-duration="3.5" data-track-index="1"
       style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover"></video>
```
Cada clip cuenta una sola idea y no lleva párrafos dentro (chocarían con la banda de subtítulos). Los números que dice la voz van en tarjetas HTML, no en el clip.
