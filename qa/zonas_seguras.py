#!/usr/bin/env python3
"""Zonas seguras de Instagram/TikTok sobre un cuadro 1080x1920: guía visual + conteo de "tinta".

  python zonas_seguras.py cuadro.png [--guia salida_guia.png] [--bg F4F1EA]

Zonas prohibidas para contenido clave (la banda de subtítulos vive entre ~66 % y ~72 % de alto):
  - superior  y < 220        (interfaz de la app)
  - derecha   x > 940        (botones laterales)
  - inferior  y > 1440       (25 % de abajo: descripción, usuario, música)
Cuenta qué % de píxeles de cada zona difiere del fondo. Con fondo liso debe dar ~0 %; excepciones
justificadas: la tarjeta final y la barra de progreso. Es una ayuda: mira también la guía.
"""
import argparse
import numpy as np
from PIL import Image, ImageDraw

ZONAS = {"superior": (0, 0, 1080, 220), "derecha": (940, 220, 1080, 1440), "inferior": (0, 1440, 1080, 1920)}

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cuadro"); ap.add_argument("--guia"); ap.add_argument("--bg")
    a = ap.parse_args()
    im = Image.open(a.cuadro).convert("RGB").resize((1080, 1920)); px = np.asarray(im).astype(int)
    if a.bg: fondo = np.array([int(a.bg[i:i + 2], 16) for i in (0, 2, 4)])
    else:  # color más frecuente de las cuatro esquinas
        esq = [tuple(px[y, x]) for y in (5, 1914) for x in (5, 1074)]; fondo = np.array(max(set(esq), key=esq.count))
    tinta = np.abs(px - fondo).sum(axis=2) > 60
    for n, (x0, y0, x1, y1) in ZONAS.items():
        print(f"{n:9s} tinta {100 * tinta[y0:y1, x0:x1].mean():5.2f} %")
    if a.guia:
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for x0, y0, x1, y1 in ZONAS.values(): d.rectangle((x0, y0, x1, y1), fill=(255, 0, 0, 60), outline=(255, 0, 0, 180), width=3)
        d.rectangle((0, 1267, 1080, 1382), outline=(0, 120, 255, 200), width=3)  # banda de subtítulos
        Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB").save(a.guia); print("guía:", a.guia)
