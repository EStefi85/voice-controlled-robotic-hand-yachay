# Voice-Controlled Robotic Hand — Yachay Tech

Real-time autonomous voice-controlled system for a 5-degree-of-freedom anthropomorphic robotic hand (5 independent servo motors), developed for the **Biomechanics of Gait** course (Yachay Tech University, Urcuquí, Ecuador).

The system runs on an **ESP32** microcontroller, an **INMP441** omnidirectional I2S digital microphone, and an embedded Keyword Spotting model (quantized `int8` TensorFlow Lite Micro) trained in **Edge Impulse**.

---

## Command Vocabulary & Kinematics
The model classifies **12 classes** (10 active commands + `noise` + `unknown`) using continuous dual-core processing (*FreeRTOS*) and a minimum confidence threshold of **80%** to prevent false positives:

| Command | Category | Robotic Hand Action |
| :--- | :--- | :--- |
| **`pulgar`** | Individual finger | Thumb flexion (`180°`) |
| **`indice`** | Individual finger | Index finger flexion (`180°`) |
| **`medio`** | Individual finger | Middle finger flexion (`180°`) |
| **`anular`** | Individual finger | Ring finger flexion (`180°`) |
| **`meñique`** | Individual finger | Little finger flexion (`180°`) |
| **`puño`** | Functional grasp | Cylindrical power grasp (all 5 fingers flexed to `180°`) |
| **`pinza`** | Functional grasp | Precision pinch grasp (thumb + index flexed to `140°`) |
| **`tripode`** | Functional grasp | Tripod grasp (thumb + index + middle flexed to `120°`) |
| **`abrir`** | Control | Non-blocking return to initial open position (`0°`) |
| **`alto`** | Safety | Immediate emergency stop and return to *Home* position |

---

## Hardware Architecture & Pinout (ESP32)

* **Power Supply (5 Servos):** Dedicated external **5V / 5A** switching power supply with a `1000 µF` electrolytic decoupling capacitor and common star ground (`GND`) connected to the ESP32.
* **INMP441 I2S Microphone (Powered at `3.3V` with a `100 nF` ceramic decoupling capacitor):**
  * `SCK` → `GPIO 16`
  * `WS` → `GPIO 17`
  * `SD` → `GPIO 18`
  * `L/R` → `GND` (Left channel)
* **Servo Motors (PWM):**
  * Thumb (`pulgar`): `GPIO 25` | Index (`indice`): `GPIO 26` | Middle (`medio`): `GPIO 27` | Ring (`anular`): `GPIO 14` | Little (`meñique`): `GPIO 12`
* **User Interface & Safety:**
  * Status / Confirmation LED: `GPIO 2`
  * Physical *Push-to-Talk* (PTT) Button: `GPIO 4` (`INPUT_PULLUP` to `GND`)

---

## Repository Structure

* **`/firmware/`**: PlatformIO project (`platformio.ini` and `src/main.cpp` source code with the Edge Impulse C++ library).
* **`/scripts_dataset/`**: Python scripts (`grabar_wav.py` and `cortar_audios.py`) for synchronized serial audio capture at `921600` baud and automated `1.0 s` sample segmentation.
* **`/cad_stl/`**: Editable CAD files, 3D-printable `.stl` parts, and manufacturing parameters (`print_settings.md`).
* **`/hardware/`**: Electrical wiring diagram and Bill of Materials (`bom_budget.csv`).
* **`/validation_data/`**: Confusion matrices, latency measurements, and multi-speaker test results in quiet and noisy environments.

---

## Build & Run Instructions
1. Clone or download this repository.
2. Open the `/firmware` folder in **Visual Studio Code** with the **PlatformIO** extension.
3. Verify that the exported Edge Impulse C++ files (`edge-impulse-sdk/`, `model-parameters/`, `tflite-model/`) are located inside `/firmware/src/`.
4. Connect the ESP32 via USB and run **PlatformIO: Upload** (Serial Monitor set to `921600` baud).
5. Power on the dedicated **5V / 5A** supply for the servo motors and hold the *Push-to-Talk* button to issue voice commands.

---

## Team Members & Contributions
* **Carolina Córdoba:** CAD design and STL modifications, 3D printing manufacturing, mechanical assembly of tendons/servos, and physical validation testing.
* **Estefanía Paicar:** I2S audio dataset acquisition and curation, Edge Impulse model training, PlatformIO (ESP32) firmware development, and electronics integration.

---

## References & Attributions (Appendix B)
* **Embedded Inference Engine:** Edge Impulse C++ SDK / TensorFlow Lite Micro — [Edge Impulse](https://edgeimpulse.com).
* **ESP32 PWM Control:** `ESP32Servo` library by Kevin Harrington and John K. Bennett.
* **Base 3D Model:** *[Complete with the link/author of the modified base CAD model or state original design]*.
