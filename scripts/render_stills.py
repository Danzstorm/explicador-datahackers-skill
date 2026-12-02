#!/usr/bin/env python3
"""Renderiza cuadros fijos (PNG 1080x1920) de una composición HTML en los tiempos que pidas.

  python render_stills.py pagina.html salida/ 0.5 3.2 10 [--chrome /usr/bin/google-chrome]

La página debe exponer `window.render(t)` (coloca todo en el segundo t). Si no existe, solo captura.
Para proyectos de HyperFrames existe su propio comando de capturas (`npx hyperframes --help`).
Requiere playwright (pip install playwright); usa el Chrome del sistema, no hace falta `playwright install`.
"""
import argparse, pathlib
from playwright.sync_api import sync_playwright

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("pagina"); ap.add_argument("salida"); ap.add_argument("tiempos", nargs="*", type=float, default=[0.0])
    ap.add_argument("--chrome", default="/usr/bin/google-chrome")
    a = ap.parse_args(); out = pathlib.Path(a.salida); out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=a.chrome, args=["--allow-file-access-from-files", "--no-sandbox"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        errores = []; pg.on("pageerror", lambda e: errores.append(str(e)))
        pg.goto("file://" + str(pathlib.Path(a.pagina).resolve())); pg.wait_for_timeout(600)
        for t in a.tiempos:
            pg.evaluate("t => window.render && window.render(t)", t)
            f = out / f"t{t:07.3f}.png"; pg.screenshot(path=str(f)); print(f)
        b.close()
    print("pageerror:", errores or "ninguno")
