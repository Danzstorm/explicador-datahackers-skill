#!/usr/bin/env python3
"""Une las tomas por línea en voice.wav y genera words.json (palabra, inicio, fin, escena).

  python construir_voz.py guion.txt --voz voz/ [--salida .] [--pausa 0.42]

Requiere ffmpeg y numpy. Recorta el silencio final de cada toma y deja `pausa` s entre escenas.
Los tiempos de words.json son los de ElevenLabs desplazados al lugar de cada toma en el audio unido.
"""
import argparse, json, pathlib, subprocess, sys, wave
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from contar_caracteres import cargar_guion

SR = 48000

def decodificar(ruta):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ruta), "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

def palabras(alineacion):
    ws, cur = [], None
    for c, s, e in zip(alineacion["characters"], alineacion["character_start_times_seconds"],
                       alineacion["character_end_times_seconds"]):
        if c.isspace():
            if cur: ws.append(cur); cur = None
            continue
        if cur is None: cur = {"s": s, "e": e}
        cur["e"] = e
    if cur: ws.append(cur)
    return ws

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("guion"); ap.add_argument("--voz", default="voz"); ap.add_argument("--salida", default=".")
    ap.add_argument("--pausa", type=float, default=0.42); ap.add_argument("--inicio", type=float, default=0.35)
    a = ap.parse_args()
    voz, out = pathlib.Path(a.voz), pathlib.Path(a.salida)
    trozos = [np.zeros(int(a.inicio * SR), np.float32)]; t = a.inicio; W = []; escenas = []
    filas = cargar_guion(a.guion)
    for n, (k, mostrado) in enumerate(filas):
        meta = json.load(open(voz / f"n_{k}_ts.json", encoding="utf-8"))
        x = decodificar(voz / f"n_{k}.mp3")
        activo = np.nonzero(np.abs(x) > 0.01)[0]
        x = x[: int(activo[-1] + 0.12 * SR)] if len(activo) else x
        ws, toks = palabras(meta["alignment"]), mostrado.split()
        if len(ws) != len(toks):
            sys.exit(f"{k}: {len(ws)} palabras alineadas vs {len(toks)} en pantalla")
        fin = len(x) / SR
        for tok, w in zip(toks, ws):
            e = min(w["e"], fin - 0.06); s = min(w["s"], e - 0.05)
            W.append({"w": tok, "s": round(s + t, 3), "e": round(e + t, 3), "scene": n})
        escenas.append({"k": k, "s": round(t, 3), "e": round(t + fin, 3)})
        trozos.append(x); t += fin
        if n < len(filas) - 1:
            trozos.append(np.zeros(int(a.pausa * SR), np.float32)); t += a.pausa
    trozos.append(np.zeros(int(1.0 * SR), np.float32)); v = np.concatenate(trozos)
    with wave.open(str(out / "voice.wav"), "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes((np.clip(v, -1, 1) * 32767).astype(np.int16).tobytes())
    json.dump({"T": round(len(v) / SR, 3), "scenes": escenas, "words": W}, open(out / "words.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"voice.wav {len(v)/SR:.2f}s · {len(W)} palabras · {len(escenas)} escenas")
