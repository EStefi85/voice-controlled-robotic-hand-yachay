import os
import random
import numpy as np
import librosa
import soundfile as sf

CARPETAS_ORIGEN = ["training", "testing"]
CARPETA_SALIDA = "dataset_10k_librosa"
SAMPLE_RATE = 16000
DURACION_S = 1.0
OBJETIVO_POR_CLASE = 834  # 834 * 12 clases = 10,008 muestras balanceadas

muestras_fijas = int(SAMPLE_RATE * DURACION_S)
os.makedirs(CARPETA_SALIDA, exist_ok=True)

def ajustar_longitud(y):
    if len(y) > muestras_fijas:
        return y[:muestras_fijas]
    elif len(y) < muestras_fijas:
        return np.pad(y, (0, muestras_fijas - len(y)), mode='constant')
    return y

def aplicar_variacion(y, sr, tipo):
    if tipo == 0:
        return y
    elif tipo == 1:
        return librosa.effects.pitch_shift(y=y, sr=sr, n_steps=2.0)
    elif tipo == 2:
        return librosa.effects.pitch_shift(y=y, sr=sr, n_steps=-2.0)
    elif tipo == 3:
        return librosa.effects.pitch_shift(y=y, sr=sr, n_steps=3.5)
    elif tipo == 4:
        return librosa.effects.pitch_shift(y=y, sr=sr, n_steps=-3.5)
    elif tipo == 5:
        return librosa.effects.time_stretch(y=y, rate=1.10)
    elif tipo == 6:
        return librosa.effects.time_stretch(y=y, rate=0.90)
    else:
        pasos = random.uniform(-3.0, 3.0)
        y_mod = librosa.effects.pitch_shift(y=y, sr=sr, n_steps=pasos)
        return y_mod + np.random.normal(0, 0.003, len(y_mod))

if __name__ == "__main__":
    archivos_por_clase = {}

    for carpeta in CARPETAS_ORIGEN:
        if not os.path.exists(carpeta):
            continue
        for root, _, files in os.walk(carpeta):
            for f in files:
                if f.endswith(".wav"):
                    carpeta_padre = os.path.basename(root)
                    if carpeta_padre not in CARPETAS_ORIGEN:
                        etiqueta = carpeta_padre
                    else:
                        etiqueta = f.split(".")[0].split("_")[0].lower()
                    archivos_por_clase.setdefault(etiqueta, []).append(os.path.join(root, f))

    total_generados = 0
    for etiqueta, lista_wavs in archivos_por_clase.items():
        dir_clase = os.path.join(CARPETA_SALIDA, etiqueta)
        os.makedirs(dir_clase, exist_ok=True)

        generados_clase = 0
        idx_archivo = 0
        variacion = 0

        while generados_clase < OBJETIVO_POR_CLASE:
            ruta_wav = lista_wavs[idx_archivo % len(lista_wavs)]
            y, sr = librosa.load(ruta_wav, sr=SAMPLE_RATE)

            y_aug = aplicar_variacion(y, sr, variacion)
            y_aug = ajustar_longitud(y_aug)

            nombre_out = f"{etiqueta}_aug_{generados_clase:04d}.wav"
            sf.write(os.path.join(dir_clase, nombre_out), y_aug, SAMPLE_RATE)

            generados_clase += 1
            total_generados += 1
            idx_archivo += 1
            if idx_archivo % len(lista_wavs) == 0:
                variacion += 1

        print(f"Clase '{etiqueta}': {generados_clase} muestras listas.")

    print(f"\n¡Completado! Total: {total_generados} muestras en '{CARPETA_SALIDA}'.")
