#!/usr/bin/env python3
"""Plantilla de "datos reales" para temas de ML/MLOps (formato C).

Entrena un modelo pequeño de verdad, registra las corridas en MLflow (carpeta local),
simula un cambio en los datos y mide el drift con Evidently. Todo lo que el video muestre
en pantalla debe salir de cifras.json, nunca de memoria.

Uso:  python ml_cifras_reales.py [carpeta_salida]
Deps: pip install scikit-learn mlflow evidently "pandas<3"
"""
import json, sys, time, pathlib
import numpy as np, pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score
import mlflow

out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "salida"); out.mkdir(exist_ok=True, parents=True)
# MLflow 3.x ya no admite la carpeta ./mlruns por defecto: usa SQLite local.
mlflow.set_tracking_uri(f"sqlite:///{(out / 'mlflow.db').resolve()}")
mlflow.set_experiment("demo-explicador")

X, y = load_breast_cancer(return_X_y=True, as_frame=True)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
cifras = {"filas_entrenamiento": len(Xtr), "filas_prueba": len(Xte), "columnas": X.shape[1], "corridas": []}

for nombre, modelo in [("logreg", LogisticRegression(max_iter=5000)),
                       ("random_forest", RandomForestClassifier(n_estimators=100, random_state=0))]:
    with mlflow.start_run(run_name=nombre) as run:
        t0 = time.perf_counter(); modelo.fit(Xtr, ytr); seg = time.perf_counter() - t0
        pred = modelo.predict(Xte)
        m = {"accuracy": accuracy_score(yte, pred), "f1": f1_score(yte, pred), "segundos_entrenar": seg}
        mlflow.log_params({"modelo": nombre}); mlflow.log_metrics(m)
        cifras["corridas"].append({"nombre": nombre, "run_id": run.info.run_id[:8], **{k: round(v, 4) for k, v in m.items()}})

# Drift: datos "de hoy" con una columna desplazada a propósito (se dice EJEMPLO en pantalla)
actual = Xte.copy(); col = X.columns[0]; actual[col] = actual[col] * 1.35
try:
    from evidently import Report
    from evidently.presets import DataDriftPreset
    snap = Report([DataDriftPreset()]).run(actual, Xtr)
    d = snap.dict()
    cifras["drift_evidently"] = {"columna_desplazada": col, "metricas_crudas": json.loads(json.dumps(d, default=str))["metrics"][:1]}
except Exception as e:  # la versión de Evidently cambia su API seguido: registra el error, no inventes
    cifras["drift_evidently"] = {"error": repr(e)}

(out / "cifras.json").write_text(json.dumps(cifras, indent=2, ensure_ascii=False))
print(json.dumps(cifras["corridas"], indent=2)); print("drift:", str(cifras["drift_evidently"])[:300])
