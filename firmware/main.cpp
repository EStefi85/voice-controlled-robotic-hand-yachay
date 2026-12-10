//para grabar 

#include <Arduino.h>
#include <driver/i2s.h>

constexpr i2s_port_t I2S_PORT    = I2S_NUM_0;
constexpr int        I2S_SCK_PIN = 16;
constexpr int        I2S_WS_PIN  = 17;
constexpr int        I2S_SD_PIN  = 18;

constexpr uint32_t SERIAL_BAUD = 921600; // Velocidad suficiente para audio en vivo
constexpr uint32_t SAMPLE_RATE = 16000;
constexpr size_t   CHUNK_N     = 512;

int32_t raw_samples[CHUNK_N];
int16_t pcm16_samples[CHUNK_N];

// Cabecera de sincronización para que Python nunca pierda el orden de los bytes
const uint8_t SYNC_HEADER[4] = {0xAA, 0x55, 0xAA, 0x55};

void setup_i2s() {
  i2s_config_t i2s_config = {
      .mode = (i2s_mode_t)(I2S_MODE_MASTER | I2S_MODE_RX),
      .sample_rate = SAMPLE_RATE,
      .bits_per_sample = I2S_BITS_PER_SAMPLE_32BIT,
      .channel_format = I2S_CHANNEL_FMT_ONLY_LEFT, // L/R conectado a GND
      .communication_format = I2S_COMM_FORMAT_STAND_I2S,
      .intr_alloc_flags = ESP_INTR_FLAG_LEVEL1,
      .dma_buf_count = 8,
      .dma_buf_len = 512,
      .use_apll = false,
      .tx_desc_auto_clear = false,
      .fixed_mclk = 0,
  };

  i2s_pin_config_t pin_config = {
      .bck_io_num = I2S_SCK_PIN,
      .ws_io_num = I2S_WS_PIN,
      .data_out_num = I2S_PIN_NO_CHANGE,
      .data_in_num = I2S_SD_PIN,
  };

  i2s_driver_install(I2S_PORT, &i2s_config, 0, nullptr);
  i2s_set_pin(I2S_PORT, &pin_config);
  i2s_zero_dma_buffer(I2S_PORT);
}

void setup() {
  Serial.begin(SERIAL_BAUD);
  delay(500);
  setup_i2s();
}

void loop() {
  size_t bytes_read = 0;
  if (i2s_read(I2S_PORT, raw_samples, sizeof(raw_samples), &bytes_read, portMAX_DELAY) == ESP_OK && bytes_read > 0) {
    int n = bytes_read / sizeof(int32_t);
    for (int i = 0; i < n; i++) {
      // Conversión limpia y directa de 24-bit reales a 16-bit PCM
      int32_t val = raw_samples[i] >> 14;
      if (val > 32767) val = 32767;
      if (val < -32768) val = -32768;
      pcm16_samples[i] = static_cast<int16_t>(val);
    }
    // Enviar cabecera de sincronización + bloque de audio alineado
    Serial.write(SYNC_HEADER, 4);
    Serial.write(reinterpret_cast<const uint8_t*>(pcm16_samples), n * sizeof(int16_t));
  }
}