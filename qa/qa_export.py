#!/usr/bin/env python3
"""Revisa un MP4 contra el estándar de exportación y reporta NÚMEROS (no "se ve bien").

  python qa_export.py final.mp4 [--max-seg 180] [--objetivo-seg 150]

Comprueba: H.264, 1080x1920, yuv420p, bt709, 30 fps, AAC estéreo 48 kHz, faststart (moov antes de mdat),
duración, volumen integrado −16 ±1 LUFS y pico real ≤ −1 dBTP. Sale con código 1 si algo falla.
"""
import argparse, json, re, struct, subprocess, sys

def sh(cmd): return subprocess.run(cmd, capture_output=True, text=True)

def faststart(ruta):
    """True si el átomo moov aparece antes que mdat."""
    with open(ruta, "rb") as f:
        pos = 0; vistos = []
        while True:
            h = f.read(8)
            if len(h) < 8: break
            tam, tipo = struct.unpack(">I4s", h); tipo = tipo.decode("latin1")
            if tam == 1: tam = struct.unpack(">Q", f.read(8))[0]; f.seek(pos + tam)
            elif tam == 0: break
            else: f.seek(pos + tam)
            vistos.append(tipo); pos += tam
    return vistos.index("moov") < vistos.index("mdat") if "moov" in vistos and "mdat" in vistos else False

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--max-seg", type=float, default=180)
    a = ap.parse_args()
    info = json.loads(sh(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", a.video]).stdout)
    v = next(s for s in info["streams"] if s["codec_type"] == "video"); au = next(s for s in info["streams"] if s["codec_type"] == "audio")
    dur = float(info["format"]["duration"]); fps = eval(v["r_frame_rate"])
    out = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", a.video, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    resumen = out[out.rfind("Summary"):]
    I = float(re.search(r"I:\s+(-?[\d.]+) LUFS", resumen).group(1)); TP = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", resumen).group(1))
    checks = [
        ("códec video h264", v["codec_name"] == "h264", v["codec_name"]),
        ("1080x1920", (v["width"], v["height"]) == (1080, 1920), f'{v["width"]}x{v["height"]}'),
        ("yuv420p", v["pix_fmt"] == "yuv420p", v["pix_fmt"]),
        ("bt709", v.get("color_space") == "bt709", v.get("color_space")),
        ("30 fps", abs(fps - 30) < 0.01, f"{fps:.2f}"),
        ("AAC", au["codec_name"] == "aac", au["codec_name"]),
        ("estéreo", au["channels"] == 2, au["channels"]),
        ("48 kHz", au["sample_rate"] == "48000", au["sample_rate"]),
        ("faststart", faststart(a.video), ""),
        (f"duración ≤ {a.max_seg:.0f} s", dur <= a.max_seg, f"{dur:.2f} s"),
        ("−16 LUFS ±1", abs(I + 16) <= 1, f"{I} LUFS"),
        ("pico real ≤ −1 dBTP", TP <= -1, f"{TP} dBTP"),
    ]
    mal = 0
    for n, ok, val in checks:
        print(("OK  " if ok else "FALLA"), n, val); mal += (not ok)
    sys.exit(1 if mal else 0)
