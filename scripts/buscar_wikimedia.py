#!/usr/bin/env python3
"""Busca imágenes en Wikimedia Commons y muestra LICENCIA, autor y URL, para decidir si se pueden usar.

  python buscar_wikimedia.py "Databricks logo" [--n 8] [--descargar 1 --salida assets/ref]

No exige clave. Solo ofrece resultados con licencia libre declarada (CC0, dominio público, CC BY, CC BY-SA...)
y marca cuáles obligan a atribuir. Los LOGOS de marcas suelen estar en Commons como "dominio público por
simplicidad" o con marca registrada: úsalos solo para identificar, sin alterarlos y sin dar a entender que
el video es oficial; ante la duda, toma el logo del kit de prensa oficial de la marca.
"""
import argparse, json, pathlib, re, urllib.parse, urllib.request

API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "explicador-datahackers-skill/1.0 (herramienta de búsqueda de recursos libres)"}

def pedir(params):
    url = API + "?" + urllib.parse.urlencode({**params, "format": "json"})
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("consulta"); ap.add_argument("--n", type=int, default=8)
    ap.add_argument("--descargar", type=int, default=0, help="descarga los primeros N resultados válidos")
    ap.add_argument("--salida", default="assets/ref")
    a = ap.parse_args()
    r = pedir({"action": "query", "generator": "search", "gsrsearch": a.consulta + " filetype:bitmap|drawing", "gsrnamespace": 6,
               "gsrlimit": a.n * 2, "prop": "imageinfo", "iiprop": "url|extmetadata|size", "iiurlwidth": 1200})
    libres = []
    for p in sorted(r.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0)):
        ii = (p.get("imageinfo") or [{}])[0]; md = ii.get("extmetadata", {})
        lic = md.get("LicenseShortName", {}).get("value", "?")
        if not re.search(r"CC0|Public domain|CC BY|PD|GFDL|Attribution", lic, re.I) or "NC" in lic: continue
        autor = re.sub(r"<[^>]+>", "", md.get("Artist", {}).get("value", "?"))
        libres.append({"titulo": p["title"], "licencia": lic, "autor": autor[:80], "atribuir": "BY" in lic.upper() or "SA" in lic.upper(),
                       "ancho": ii.get("width"), "alto": ii.get("height"), "url": ii.get("thumburl") or ii.get("url"), "original": ii.get("url")})
    for x in libres[: a.n]: print(json.dumps(x, ensure_ascii=False))
    if not libres: print("sin resultados con licencia libre; prueba otra consulta")
    if a.descargar:
        d = pathlib.Path(a.salida); d.mkdir(parents=True, exist_ok=True)
        for x in libres[: a.descargar]:
            f = d / re.sub(r"[^\w.-]", "_", x["titulo"].replace("File:", "")); f = f.with_suffix(".jpg") if not f.suffix else f
            f.write_bytes(urllib.request.urlopen(urllib.request.Request(x["url"], headers=UA), timeout=60).read()); print("descargado", f)
