#!/usr/bin/env python3
"""Informe del entorno: qué herramientas del skill están disponibles AHORA en esta máquina.
No instala nada ni toca la red. Imprime solo nombres y versiones, nunca valores de credenciales.

  python verificar_entorno.py
"""
import importlib, os, shutil, subprocess, sys

def ver(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=20).stdout.strip().splitlines()[0][:70]
    except Exception:
        return ""

def fila(nombre, ok, detalle=""):
    print(f"{'✅' if ok else '❌'} {nombre:28s} {detalle}")

print(f"Python {sys.version.split()[0]} en {sys.executable}")
for b, cmd in [("ffmpeg", ["ffmpeg", "-version"]), ("ffprobe", ["ffprobe", "-version"]), ("node", ["node", "-v"]),
               ("npx", ["npx", "--version"]), ("uv", ["uv", "--version"]), ("manimgx", ["manimgx", "--version"]),
               ("blender (binario)", ["blender", "--version"])]:
    p = shutil.which(b.split()[0])
    fila(b, bool(p), ver(cmd) if p else "no está en PATH")
chrome = next((c for c in ("google-chrome", "chromium", "chromium-browser") if shutil.which(c)), None)
fila("Chrome/Chromium", bool(chrome), ver([chrome, "--version"]) if chrome else "")
filtros = subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True).stdout if shutil.which("ffmpeg") else ""
for f in ("rubberband", "ebur128", "loudnorm", "sidechaincompress", "silencedetect"):
    fila(f"ffmpeg filtro {f}", f" {f} " in filtros)
for m in ("numpy", "scipy", "PIL", "playwright", "faster_whisper", "sklearn", "mlflow", "evidently", "matplotlib", "pandas", "bpy"):
    try:
        mod = importlib.import_module(m); fila(f"python: {m}", True, getattr(mod, "__version__", ""))
    except Exception as e:
        fila(f"python: {m}", False, type(e).__name__)
for var in ("ELEVENLABS_API_KEY", "PEXELS_API_KEY"):
    fila(f"entorno: {var}", bool(os.environ.get(var)), "definida" if os.environ.get(var) else "NO definida (no se imprime su valor)")
