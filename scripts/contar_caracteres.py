#!/usr/bin/env python3
"""Cuenta caracteres/palabras del guion ANTES de gastar créditos de voz.

Formato del guion (un archivo .txt): una línea por escena, `clave|texto`.
Si pasas --pronunciaciones, cuenta el texto ya con las respeladas (es lo que se enviará al TTS).

  python contar_caracteres.py guion.txt [--pronunciaciones pronunciaciones.json] [--saldo 12000] [--velocidad 1.1]

Salida: caracteres, palabras, duración estimada y créditos aproximados (1 carácter ≈ 1 crédito;
confirma la tarifa real de tu plan). No hace ninguna llamada de red.
"""
import argparse, json, re, sys

def cargar_guion(ruta):
    filas = []
    for n, linea in enumerate(open(ruta, encoding="utf-8"), 1):
        linea = linea.strip()
        if not linea or linea.startswith("#"):
            continue
        if "|" not in linea:
            sys.exit(f"línea {n}: falta el separador 'clave|texto'")
        k, t = linea.split("|", 1)
        filas.append((k.strip(), t.strip()))
    return filas

def respelar(texto, tabla):
    for patron, sustituto in tabla.items():
        texto = re.sub(rf"(?<!\w){patron}(?!\w)", sustituto, texto, flags=re.IGNORECASE)
    return texto

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("guion")
    ap.add_argument("--pronunciaciones")
    ap.add_argument("--saldo", type=int, help="créditos disponibles, si los sabes")
    ap.add_argument("--velocidad", type=float, default=1.0, help="velocidad de la voz (1.0 = normal)")
    a = ap.parse_args()
    tabla = json.load(open(a.pronunciaciones, encoding="utf-8")) if a.pronunciaciones else {}
    filas = cargar_guion(a.guion)
    chars = palabras = 0
    for k, t in filas:
        s = respelar(t, tabla)
        chars += len(s); palabras += len(t.split())
    # ~2,6 palabras/s en español a velocidad 1.0, más ~0,4 s de pausa entre escenas
    seg = palabras / (2.6 * a.velocidad) + 0.4 * (len(filas) - 1)
    print(f"escenas: {len(filas)} | palabras: {palabras} | caracteres a enviar: {chars}")
    print(f"duración estimada: {int(seg // 60)}:{int(seg % 60):02d} (objetivo 2:00–2:30; tope 3:00)")
    print(f"créditos aproximados: {chars}")
    if seg > 180: print("⚠ pasa de 3:00: recorta ideas")
    if a.saldo is not None:
        print(f"saldo {a.saldo} → quedarían {a.saldo - chars}" + ("  ⚠ NO ALCANZA" if chars > a.saldo else ""))
