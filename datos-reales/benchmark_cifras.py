#!/usr/bin/env python3
"""Plantilla de BENCHMARK real (formato C): mide dos formas de hacer lo mismo y guarda cifras.json.

Ejemplo incluido: sumar 5 millones de números con un `for` de Python vs con NumPy. Cámbialo por lo que
explique el tema (pandas vs bucle, Parquet vs CSV, join con índice vs sin índice, PySpark local vs pandas...).
Regla: en pantalla solo van estas cifras (mediana de N repeticiones), con la máquina y las versiones.

  python benchmark_cifras.py [salida.json] [--repeticiones 7]
"""
import argparse, json, platform, statistics, time
import numpy as np

def medir(fn, repeticiones):
    fn()  # calentamiento
    t = []
    for _ in range(repeticiones):
        a = time.perf_counter(); fn(); t.append(time.perf_counter() - a)
    return statistics.median(t) * 1000, (min(t) * 1000, max(t) * 1000)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("salida", nargs="?", default="cifras_benchmark.json")
    ap.add_argument("--repeticiones", type=int, default=7); a = ap.parse_args()
    N = 5_000_000; datos = list(range(N)); arr = np.arange(N)
    def con_for():
        s = 0
        for x in datos: s += x
        return s
    ms_for, rango_for = medir(con_for, a.repeticiones)
    ms_np, rango_np = medir(lambda: arr.sum(), a.repeticiones)
    assert con_for() == int(arr.sum())  # mismo resultado: si no, la comparación no vale
    cifras = {"tarea": f"sumar {N:,} enteros", "for_python_ms": round(ms_for, 1), "numpy_ms": round(ms_np, 2),
              "veces_mas_rapido": round(ms_for / ms_np, 1), "repeticiones": a.repeticiones,
              "rango_for_ms": [round(x, 1) for x in rango_for], "rango_numpy_ms": [round(x, 2) for x in rango_np],
              "python": platform.python_version(), "numpy": np.__version__, "cpu": platform.processor() or platform.machine()}
    json.dump(cifras, open(a.salida, "w"), indent=2, ensure_ascii=False); print(json.dumps(cifras, indent=2, ensure_ascii=False))
