# 🦾 Voice-Controlled Robotic Hand — Yachay Tech

Sistema autónomo de control por voz en tiempo real para una mano robótica antropomórfica de 5 grados de libertad (5 servomotores independientes), desarrollado para la asignatura **Biomechanics of Gait** (Universidad Yachay Tech, Urcuquí, Ecuador).

El sistema utiliza un microcontrolador **ESP32**, un micrófono digital omnidireccional I2S **INMP441** y un modelo embebido de reconocimiento de palabras clave (*Keyword Spotting* - TFLite Micro cuantizado `int8`) entrenado en **Edge Impulse**.


## 📋 Vocabulario de Comandos y Cinemática
El modelo clasifica **12 clases** (10 comandos funcionales + `noise` + `unknown`) con procesamiento continuo en doble núcleo (*FreeRTOS*) y un umbral de confianza mínimo del **80%** para prevenir falsos positivos:

| Comando | Categoría | Acción en la Mano Robótica |
| :--- | :--- | :--- |
| **`pulgar`** | Dedo individual | Flexión del pulgar (`180°`) |
| **`indice`** | Dedo individual | Flexión del índice (`180°`) |
| **`medio`** | Dedo individual | Flexión del medio (`180°`) |
| **`anular`** | Dedo individual | Flexión del anular (`180°`) |
| **`meñique`** | Dedo individual | Flexión del meñique (`180°`) |
| **`puño`** | Agarre funcional | Agarre cilíndrico completo (5 dedos flexionados a `180°`) |
| **`pinza`** | Agarre funcional | Pinza de precisión (pulgar + índice a `140°`) |
| **`tripode`** | Agarre funcional | Agarre trípode (pulgar + índice + medio a `120°`) |
| **`abrir`** | Control | Retorno no bloqueante a posición inicial abierta (`0°`) |
| **`alto`** | Seguridad | Parada de emergencia inmediata y retorno a posición *Home* |

##Arquitectura de Hardware y Pinout (ESP32)

* **Alimentación de potencia (5 Servos):** Fuente externa dedicada de **5V / 5A** con capacitor electrolítico de desacoplo de `1000 µF` y tierra común (`GND`) conectada en estrella al ESP32.
* **Micrófono I2S INMP441 (Alimentado a `3.3V` con filtro cerámico de `100 nF`):**
  * `SCK` → `GPIO 16`
  * `WS` → `GPIO 17`
  * `SD` → `GPIO 18`
  * `L/R` → `GND` (Canal izquierdo)
* **Servomotores (PWM):**
  * Pulgar: `GPIO 25` | Índice: `GPIO 26` | Medio: `GPIO 27` | Anular: `GPIO 14` | Meñique: `GPIO 12`
* **Interfaz y Seguridad:**
  * LED de confirmación y estado: `GPIO 2`
  * Botón físico *Push-to-Talk* (PTT): `GPIO 4` (`INPUT_PULLUP` a `GND`)



##Estructura del Repositorio

* **`/firmware/`**: Proyecto de PlatformIO (`platformio.ini` y código fuente `src/main.cpp` con librería C++ de Edge Impulse).
* **`/scripts_dataset/`**: Scripts en Python (`grabar_wav.py` y `cortar_audios.py`) para captura serial sincronizada a `921600` baudios y segmentación automática de muestras de `1.0 s`.
* **`/cad_stl/`**: Archivos CAD editables, piezas `.stl` listas para impresión 3D y parámetros de manufactura (`print_settings.md`).
* **`/hardware/`**: Diagrama de conexiones eléctricas y lista de materiales con costos (`bom_presupuesto.csv`).
* **`/validation_data/`**: Matriz de confusión, métricas de latencia y resultados de pruebas con múltiples hablantes en ambientes silenciosos y ruidosos.


##Instrucciones de Compilación y Uso
1. Clonar o descargar este repositorio.
2. Abrir la carpeta `/firmware` en **Visual Studio Code** con la extensión **PlatformIO**.
3. Verificar que los archivos exportados de Edge Impulse (`edge-impulse-sdk/`, `model-parameters/`, `tflite-model/`) estén dentro de `/firmware/src/`.
4. Conectar el ESP32 y ejecutar **PlatformIO: Upload** (Monitor Serial configurado a `921600` baudios).
5. Encender la fuente dedicada de **5V / 5A** para los servomotores y presionar el botón *Push-to-Talk* para emitir comandos.



##Integrantes y Contribuciones del Equipo
* **Carolina Córdoba:** Diseño CAD y modificación de piezas STL, manufactura por impresión 3D, ensamblaje mecánico de tendones/servos y pruebas de validación.
* **Estefanía Paicar:** Captura y curaduría del dataset de audio I2S, entrenamiento del modelo en Edge Impulse, desarrollo del firmware en PlatformIO (ESP32) e integración electrónica.


##Referencias y Atribuciones (Anexo B)
* **Motor de Inferencia Embebido:** Edge Impulse C++ SDK / TensorFlow Lite Micro — [Edge Impulse](https://edgeimpulse.com).
* **Control PWM en ESP32:** Librería `ESP32Servo` por Kevin Harrington y John K. Bennett.
* **Diseño 3D Base:** *[Completar con el enlace/autor del modelo base modificado o indicar diseño original]*.
