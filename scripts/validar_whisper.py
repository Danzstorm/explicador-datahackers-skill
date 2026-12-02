#!/usr/bin/env python3
"""Whisper valida la TRANSCRIPCIÓN de cada toma contra el guion. No juzga si la voz "suena bien".

  python validar_whisper.py guion.txt --voz voz/ [--modelo small] [--pistas "Páiton, git-hub"]

Para cada línea imprime el % de palabras que coinciden y las que difieren. Una diferencia en un término
técnico es señal de posible mala pronunciación: confírmala con un modelo más grande (--modelo medium)
antes de pedir una repetición. La calidad subjetiva (ritmo, tono, naturalidad) la decide una persona
escuchando; nunca afirmes que "suena bien" a partir de este informe.
Nota: se pasa el audio como arreglo numpy (ffmpeg → 16 kHz) porque la ruta de archivo puede fallar si
la versión de PyAV no coincide con faster-whisper.
"""
import argparse, difflib, pathlib, re, subprocess, sys, unicodedata
import numpy as np
from faster_whisper import WhisperModel
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from contar_caracteres import cargar_guion

def norm(t):
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.findall(r"[a-z0-9ñ]+", t)

def cargar_audio(ruta):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ruta), "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("guion"); ap.add_argument("--voz", default="voz"); ap.add_argument("--modelo", default="small")
    ap.add_argument("--pistas", default="", help="términos del tema, para orientar a Whisper")
    ap.add_argument("--sufijo", default="mp3", help="extensión de las tomas (mp3 o wav)")
    a = ap.parse_args()
    m = WhisperModel(a.modelo, device="cpu", compute_type="int8")
    for k, texto in cargar_guion(a.guion):
        seg, _ = m.transcribe(cargar_audio(pathlib.Path(a.voz) / f"n_{k}.{a.sufijo}"), language="es",
                              initial_prompt=a.pistas or None)
        oido = norm(" ".join(s.text for s in seg)); esperado = norm(texto)
        sm = difflib.SequenceMatcher(None, esperado, oido)
        dif = [(" ".join(esperado[i1:i2]), " ".join(oido[j1:j2])) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]
        print(f"{k}: {sm.ratio()*100:.0f}% coincide" + (f" · difiere: {dif}" if dif else ""))
