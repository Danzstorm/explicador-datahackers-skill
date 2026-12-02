#!/usr/bin/env python3
"""SFX sintetizados (sin muestras de terceros) y mezcla con la voz.

  python sfx_sintetico.py eventos.json voice.wav mezcla.wav [--duracion 140] [--fps 30] [--rel -6]

eventos.json: [[t_segundos, "tipo", tono_opcional], ...] (la composición HTML puede exportarlos).
Tipos: swish, pop, click, chime, stamp, wipe, draw.
- Cada evento se alinea al siguiente cuadro; ±4 % de tono y ±1,5 dB de variación.
- Pasa-altos a 170 Hz y un hueco de −3 dB entre 1,5 y 4 kHz para no tapar consonantes.
- Duck de −6 dB bajo la voz (ataque 10 ms, relajación 180 ms); el bus queda `rel` LU bajo la voz.
- Escribe mezcla.wav (voz + SFX), mezcla_bus.wav, mezcla_eventos.json (bitácora para QA).
Requiere numpy y scipy. El volumen final y el limitador se aplican en exportar.sh.
"""
import argparse, json, subprocess, wave
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
rng = np.random.default_rng(7)

def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], "bandpass", fs=SR, output="sos"), x)
def hp(x, f): return sosfilt(butter(2, f, "highpass", fs=SR, output="sos"), x)
def tt(d): return np.arange(int(d * SR)) / SR
def env(d, ataque, caida):
    e = np.exp(-tt(d) * caida); n = max(1, int(ataque * SR)); e[:n] *= np.linspace(0, 1, n); return e
def fin(x, r=0.01):
    n = min(len(x), int(r * SR)); x = x.copy(); x[-n:] *= np.linspace(1, 0, n); return x
def nrm(x, pico): return x / max(np.abs(x).max(), 1e-9) * pico

def swish(p=1):
    d = .28; t = tt(d); e = np.minimum(t / .05, 1) * np.exp(-np.maximum(t - .05, 0) * 16)
    return fin(nrm(bp(rng.standard_normal(len(t)), 1500 * p, 9000) * e, .35))
def pop(p=1):
    d = .09; t = tt(d); f = 520 * p * (1 + .9 * (1 - np.exp(-t * 60)))
    return fin(nrm(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(d, .001, 48), .6))
def click(p=1):
    d = .05; return fin(nrm((np.sin(2*np.pi*2800*p*tt(d)) + .6*np.sin(2*np.pi*1300*p*tt(d))) * env(d, .0002, 200), .5))
def chime(p=1):
    d = .6; out = np.zeros(int(d * SR))
    for dl, f in [(0, 1318.5), (.085, 1975.5)]:
        i = int(dl * SR); tn = tt(d)[: len(out) - i]
        out[i:] += sum(a * np.sin(2*np.pi*f*p*m*tn) * np.exp(-tn * (7 + 5*m)) for m, a in [(1, 1), (2.01, .35)])
    return fin(nrm(out, .6), .08)
def stamp(p=1):
    d = .38; t = tt(d)
    return fin(nrm(np.sin(2*np.pi*np.cumsum(95*np.exp(-t*5))/SR) * env(d, .001, 11) + bp(rng.standard_normal(len(t)), 900, 5000) * env(d, .0003, 55) * .5, .95), .05)
def wipe(p=1):
    d = .24; t = tt(d); x = rng.standard_normal(len(t)); out = np.zeros_like(x)
    for k in range(6):
        a, b = int(k * len(x) / 6), int((k + 1) * len(x) / 6); out[a:b] = bp(x, 600*p*1.5**k, min(20000, 1800*p*1.5**k))[a:b]
    return fin(nrm(out * np.sin(np.pi * t / d) ** 1.5, .3))
def draw(p=1):
    d = .45; t = tt(d); g = .6 + .4 * np.sin(2*np.pi*23*t)
    return fin(nrm(bp(rng.standard_normal(len(t)), 1800*p, 6500) * g * np.minimum(t/.02, 1) * np.minimum((d-t)/.08, 1), .25))

TIPOS = {"swish": swish, "pop": pop, "click": click, "chime": chime, "stamp": stamp, "wipe": wipe, "draw": draw}
GANANCIA = {"swish": .55, "pop": .8, "click": .75, "chime": .9, "stamp": 1.0, "wipe": .7, "draw": .7}
PRIORIDAD = {"stamp": 9, "chime": 9, "pop": 6, "click": 6, "wipe": 5, "draw": 5, "swish": 3}

def wav(fn, x):
    x = np.clip(x, -1, 1); x = (x.T * 32767).astype(np.int16)
    with wave.open(fn, "wb") as f:
        f.setnchannels(x.shape[1] if x.ndim > 1 else 1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(x.tobytes())

def rms_db(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("eventos"); ap.add_argument("voz"); ap.add_argument("salida")
    ap.add_argument("--duracion", type=float); ap.add_argument("--fps", type=int, default=30); ap.add_argument("--rel", type=float, default=-6)
    a = ap.parse_args()
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", a.voz, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    voz = np.frombuffer(raw, np.float32).copy(); T = a.duracion or len(voz) / SR + 1
    N = int(T * SR); v = np.zeros(N); v[: min(N, len(voz))] = voz[:N]
    ev = sorted(([(np.floor(e[0] * a.fps + 1e-6) + 1) / a.fps, e[1], e[2] if len(e) > 2 else 1] for e in json.load(open(a.eventos))), key=lambda z: z[0])
    # a menos de 2 cuadros: se queda el de mayor prioridad (si es el mismo sonido, se descarta el repetido)
    keep = []
    for e in ev:
        if keep and e[0] - keep[-1][0] <= 2 / a.fps:
            if e[1] == keep[-1][1] or PRIORIDAD[e[1]] <= PRIORIDAD[keep[-1][1]]: continue
            keep[-1] = e
        else: keep.append(e)
    bus = np.zeros((2, N)); log = []
    for t, tipo, p in keep:
        vp = p * rng.uniform(.96, 1.04); g = GANANCIA[tipo] * 10 ** (rng.uniform(-1.5, 1.5) / 20)
        x = hp(TIPOS[tipo](vp) * g, 170 if tipo != "stamp" else 70)
        i = int(round(t * SR)); j = min(N, i + len(x)); pan = np.clip(rng.normal(0, .12), -.3, .3)
        bus[0, i:j] += x[: j - i] * np.cos((pan + 1) * np.pi / 4) * 1.414; bus[1, i:j] += x[: j - i] * np.sin((pan + 1) * np.pi / 4) * 1.414
        log.append({"t": round(float(t), 4), "sfx": tipo, "pitch": round(float(vp), 3), "gain_db": round(20 * np.log10(g), 1)})
    bus -= bp(bus, 1500, 4000) * (1 - 10 ** (-3 / 20))
    # duck: envolvente de la voz suavizada, ataque 10 ms / relajación 180 ms
    e = np.abs(v); w = int(.02 * SR); e = np.sqrt(np.convolve(e ** 2, np.ones(w) / w, "same")); act = (e > 10 ** (-38 / 20)).astype(float)
    ca, cr = 1 - np.exp(-1 / (.010 * SR)), 1 - np.exp(-1 / (.180 * SR)); g = np.zeros(N); y = 0.0
    for n in range(0, N, 48):
        y += (ca if act[n] > y else cr) * 48 * (act[n] - y); y = min(max(y, 0.0), 1.0); g[n:n + 48] = y
    bus *= 10 ** (-6 * g / 20)
    # nivel del bus respecto de la voz (RMS de la parte con voz; el LUFS fino lo ajusta exportar.sh)
    mask = act > 0
    if mask.any() and np.abs(bus).max() > 0:
        bus *= 10 ** ((rms_db(v[mask]) + a.rel - rms_db(bus[:, mask])) / 20)
    mezcla = np.vstack([v, v]) + bus
    wav(a.salida, mezcla); wav(a.salida.replace(".wav", "_bus.wav"), bus)
    json.dump(log, open(a.salida.replace(".wav", "_eventos.json"), "w"), indent=1)
    print(f"{len(log)} eventos (de {len(ev)} pedidos) · pico mezcla {20*np.log10(np.abs(mezcla).max()):.1f} dBFS")
