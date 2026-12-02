#!/usr/bin/env python3
"""Compara los tiempos de palabra de words.json con lo que Whisper oye en el audio final.

  python qa_sincronia.py audio_final.(wav|mp4) words.json [--modelo medium]

Informa % de palabras emparejadas, desfase mediano y p95. Meta de la skill: ≥ 97 % emparejadas,
mediana ±80 ms, p95 < 300 ms. Valida el SINCRONISMO de subtítulos, no la calidad de la voz.
"""
import argparse, json, re, subprocess, unicodedata
import numpy as np
from faster_whisper import WhisperModel

def norm(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9ñ]", "", t)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("audio"); ap.add_argument("words"); ap.add_argument("--modelo", default="medium")
    a = ap.parse_args()
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", a.audio, "-vn", "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    seg, _ = WhisperModel(a.modelo, device="cpu", compute_type="int8").transcribe(x, language="es", word_timestamps=True)
    oidas = [(norm(w.word), w.start) for s in seg for w in s.words if norm(w.word)]
    esperadas = json.load(open(a.words))["words"]
    desf, j = [], 0
    for w in esperadas:
        n = norm(w["w"])
        for k in range(j, min(j + 6, len(oidas))):
            if oidas[k][0] == n: desf.append((oidas[k][1] - w["s"]) * 1000); j = k + 1; break
    pct = 100 * len(desf) / max(1, len(esperadas))
    print(f"emparejadas {len(desf)}/{len(esperadas)} = {pct:.1f} %")
    if desf:
        d = np.array(desf); print(f"desfase mediano {np.median(d):+.0f} ms · p95 {np.percentile(np.abs(d), 95):.0f} ms")
