import os
import requests


API_KEY = ""
CARPETA_BASE = "dataset_final_completo"
URL = "https://ingestion." + "edgeimpulse.com" + "/api/training/files"

for etiqueta in os.listdir(CARPETA_BASE):
    ruta_clase = os.path.join(CARPETA_BASE, etiqueta)
    if not os.path.isdir(ruta_clase):
        continue

    archivos = [f for f in os.listdir(ruta_clase) if f.endswith(".wav")]
    print(f"Subiendo {len(archivos)} muestras para '{etiqueta}'...")

    # Subir en lotes de 50 archivos para que sea muy rápido
    for i in range(0, len(archivos), 50):
        lote = archivos[i:i+50]
        files_payload = []
        abiertos = []

        for nombre in lote:
            f_obj = open(os.path.join(ruta_clase, nombre), "rb")
            abiertos.append(f_obj)
            files_payload.append(("data", (nombre, f_obj, "audio/wav")))

        headers = {
            "x-api-key": API_KEY,
            "x-label": etiqueta,
            "x-disallow-duplicates": "1"
        }

        res = requests.post(URL, headers=headers, files=files_payload)
        for f_obj in abiertos:
            f_obj.close()

        if res.status_code != 200:
            print(f"Aviso en lote {i}: {res.text}")

    print(f"✔ Clase '{etiqueta}' completada.")

print("\n¡Subida finalizada! Ve a Edge Impulse -> Data acquisition -> Rebalance dataset (80/20).")



