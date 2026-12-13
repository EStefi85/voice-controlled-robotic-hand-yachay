import os
import numpy as np
import librosa
import soundfile as sf

CARPETA_BASE = "dataset_final_completo"
SAMPLE_RATE = 16000
DURACION_S = 1.0
muestras_fijas = int(SAMPLE_RATE * DURACION_S)

total_clips = 0

for etiqueta in os.listdir(CARPETA_BASE):
    dir_clase = os.path.join(CARPETA_BASE, etiqueta)
    if not os.path.isdir(dir_clase):
        continue

    archivos_voz = [
        f for f in os.listdir(dir_clase)
        if "_voz" in f.lower() and (f.endswith(".mp3") or f.endswith(".wav"))
    ]

    if not archivos_voz:
        continue

    clips_clase = 0
    for archivo in archivos_voz:
        ruta_larga = os.path.join(dir_clase, archivo)
        prefijo = os.path.splitext(archivo)[0]

        # Cargar audio y estandarizar a 16 kHz Mono
        y, _ = librosa.load(ruta_larga, sr=SAMPLE_RATE, mono=True)

        # Detectar automáticamente los intervalos donde hay voz (ignora silencios)
        intervalos = librosa.effects.split(y, top_db=30)

        idx_corte = 1
        for inicio_voz, fin_voz in intervalos:
            # Descartar micro-ruidos menores a 0.15 segundos
            if (fin_voz - inicio_voz) < int(0.15 * SAMPLE_RATE):
                continue

            # Centrar la palabra detectada dentro de una ventana exacta de 1.0 segundo
            centro = (inicio_voz + fin_voz) // 2
            inicio_ventana = max(0, centro - (muestras_fijas // 2))
            fin_ventana = inicio_ventana + muestras_fijas

            if fin_ventana > len(y):
                fin_ventana = len(y)
                inicio_ventana = max(0, fin_ventana - muestras_fijas)

            recorte = y[inicio_ventana:fin_ventana]
            if len(recorte) < muestras_fijas:
                recorte = np.pad(recorte, (0, muestras_fijas - len(recorte)), mode='constant')

            nombre_out = f"{prefijo}_rep_{idx_corte:02d}.wav"
            sf.write(os.path.join(dir_clase, nombre_out), recorte, SAMPLE_RATE)
            idx_corte += 1
            clips_clase += 1

        # Eliminar el archivo largo original para dejar solo los cortes de 1s
        os.remove(ruta_larga)

    total_clips += clips_clase
    print(f"✔ [{etiqueta}] -> {clips_clase} clips extraídos (Total en carpeta: {len(os.listdir(dir_clase))} archivos)")

print(f"\n¡Completado! Se extrajeron {total_clips} muestras sintéticas limpias.")
