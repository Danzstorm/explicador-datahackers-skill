#!/usr/bin/env python3
"""Mayor hueco entre eventos visuales/sonoros: ninguna pantalla debe quedarse quieta ≥ 2 s.

  python auditoria_movimiento.py eventos.json [--max 2.0]

eventos.json: lista de tiempos [1.2, 2.0, ...] o de objetos con campo "t" (p. ej. mezcla_eventos.json).
"""
import argparse, json, sys
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("eventos"); ap.add_argument("--max", type=float, default=2.0)
    a = ap.parse_args(); ev = json.load(open(a.eventos))
    ts = sorted(float(e["t"] if isinstance(e, dict) else e[0] if isinstance(e, list) else e) for e in ev)
    huecos = [(round(x, 2), round(y - x, 2)) for x, y in zip(ts, ts[1:]) if y - x >= a.max]
    print(f"{len(ts)} eventos · mayor hueco {max((y - x for x, y in zip(ts, ts[1:])), default=0):.2f} s")
    print("huecos ≥ %.1f s:" % a.max, huecos or "ninguno"); sys.exit(1 if huecos else 0)
