#!/usr/bin/env python3
"""ElevenLabs con tiempos por palabra, una llamada por línea del guion.

Por defecto es un ENSAYO: muestra qué enviaría y cuánto costaría, sin llamar a la API.
Para generar de verdad hay que pasar --confirmo (la puerta de costo de la skill).

  python tts_elevenlabs.py guion.txt --voz-id <ID> [--modelo eleven_multilingual_v2] [--velocidad 1.08]
         [--pronunciaciones pronunciaciones.json] [--salida voz/] [--solo clave1 clave2] [--forzar] [--confirmo]

Credencial: variable de entorno ELEVENLABS_API_KEY (nunca se imprime ni se guarda).
Reutiliza tomas: si voz/n_<clave>.mp3 existe no se vuelve a pedir, salvo --forzar o --solo.
Genera, por línea: n_<clave>.mp3 y n_<clave>_ts.json (texto enviado, texto de pantalla, alineación).
"""
import argparse, base64, json, os, pathlib, re, sys, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from contar_caracteres import cargar_guion, respelar

API = "https://api.elevenlabs.io/v1"

def saldo(clave):
    r = urllib.request.Request(f"{API}/user/subscription", headers={"xi-api-key": clave})
    u = json.load(urllib.request.urlopen(r, timeout=30))
    return u["character_limit"] - u["character_count"]

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("guion"); ap.add_argument("--voz-id", required=True)
    ap.add_argument("--modelo", default="eleven_multilingual_v2")
    ap.add_argument("--velocidad", type=float, default=1.0)
    ap.add_argument("--estabilidad", type=float, default=0.8)
    ap.add_argument("--pronunciaciones"); ap.add_argument("--salida", default="voz")
    ap.add_argument("--solo", nargs="*", default=[]); ap.add_argument("--forzar", action="store_true")
    ap.add_argument("--confirmo", action="store_true", help="sin esto no se gasta ningún crédito")
    a = ap.parse_args()

    tabla = json.load(open(a.pronunciaciones, encoding="utf-8")) if a.pronunciaciones else {}
    filas = cargar_guion(a.guion); out = pathlib.Path(a.salida); out.mkdir(parents=True, exist_ok=True)
    pendientes = []
    for i, (k, t) in enumerate(filas):
        if a.solo and k not in a.solo: continue
        if (out / f"n_{k}.mp3").exists() and not a.forzar and not a.solo: continue
        s = respelar(t, tabla)
        assert len(s.split()) == len(t.split()), f"{k}: la respelada cambió el número de palabras"
        pendientes.append((i, k, t, s))
    total = sum(len(s) for *_, s in pendientes)
    print(f"voz {a.voz_id} · modelo {a.modelo} · velocidad {a.velocidad}")
    print(f"líneas a generar: {len(pendientes)} de {len(filas)} · caracteres ≈ créditos: {total}")
    if not a.confirmo:
        print("ENSAYO: no se llamó a la API. Muestra este costo al usuario y repite con --confirmo cuando apruebe.")
        sys.exit(0)

    clave = os.environ.get("ELEVENLABS_API_KEY") or sys.exit("falta ELEVENLABS_API_KEY en el entorno")
    antes = saldo(clave); print("saldo antes:", antes)
    if total > antes: sys.exit("el saldo no alcanza: recorta el guion o recarga")
    for i, k, t, s in pendientes:
        cuerpo = {"text": s, "model_id": a.modelo, "language_code": "es",
                  "voice_settings": {"stability": a.estabilidad, "similarity_boost": 0.5, "style": 0.0,
                                     "use_speaker_boost": False, "speed": a.velocidad}}
        if i: cuerpo["previous_text"] = filas[i - 1][1]
        if i + 1 < len(filas): cuerpo["next_text"] = filas[i + 1][1]
        r = urllib.request.Request(f"{API}/text-to-speech/{a.voz_id}/with-timestamps?output_format=mp3_44100_128",
                                   data=json.dumps(cuerpo).encode(),
                                   headers={"xi-api-key": clave, "Content-Type": "application/json"})
        d = json.load(urllib.request.urlopen(r, timeout=120))
        (out / f"n_{k}.mp3").write_bytes(base64.b64decode(d["audio_base64"]))
        json.dump({"text": s, "display": t, "alignment": d["alignment"]},
                  open(out / f"n_{k}_ts.json", "w", encoding="utf-8"), ensure_ascii=False)
        print("ok", k, len(s))
    print("saldo después:", saldo(clave))
