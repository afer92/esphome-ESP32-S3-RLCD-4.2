# Changelog

All notable changes to this project are documented in this file.

## [Unreleased]

---

## [v1.2.1] - 2026-12-20

#### ✨ What's New & Power Optimizations
* **On-Demand Wi-Fi Sleep Mode (`Wi-Fi Sleep (Eco)`)**: Automatically disables the Wi-Fi radio (`wifi.disable`) between 15-minute sync cycles (~23.5 hours continuous runtime measured on internal battery), featuring a dedicated sleep icon (`zZ`) and autonomous hardware RTC clock updates (`pcf85063`).
* **Hardware I2C Audio Codec Power-Down**: Puts the **ES8311 DAC (`0x18`)** and **ES7210 ADC (`0x40`)** into hardware I2C deep sleep (`< 10 µA`) and powers off the speaker amplifier (`GPIO46`) when idle, automatically waking and re-initializing them on demand (`Boot` / `GPIO0`, wake word, or `Play Tune`).
* **ESP-IDF Light Sleep & Grouped Display Updates**: Dynamic CPU frequency scaling (`10–80 MHz`), unused PSRAM disabled, and grouped screen updates (`freq_refresh: 5` min) to eliminate redundant SPI redraws.
* **Low-Battery Protection (< 20%) & Smoothed Li-Ion Curve**: Evenly spaced linear voltage curve (`4.16 V` = 100% down to `3.42 V` = 20%) with a 5-second bilingual warning screen before entering **infinite deep sleep** (manual wake-up via the `KEY` button / GPIO18).

#### 🔧 Controls & Live Home Assistant Calibration
* **Runtime Calibration Entities**: Added persistent configuration sliders for **Battery Voltage Multiplier** (default `2.989`), **Temperature Offset** (default `-3.0 °C`), and **Humidity Offset** (default `+10.0 %`) without recompiling.
* **New Wi-Fi Control Entities**: Added the **Always Keep WiFi On** switch (for OTA updates or continuous wake-word listening) and the **Sync WiFi Now** button.
* **ESP-IDF CI Build Fix**: Removed the pinned `espressif/esp-nn==1.1.2` dependency to resolve version conflicts with `esp-tflite-micro` (1.4.1).

---

## [v1.2.0] - 2026-12-18

#### ✨ What's New & Power Optimizations
* **On-Demand Wi-Fi Sleep Mode (`Wi-Fi Sleep (Eco)`)**: Automatically disables the Wi-Fi radio (`wifi.disable`) between 15-minute sync cycles to drastically reduce battery drain while displaying a dedicated sleep icon (`zZ`) and status message on screen.
* **Autonomous Hardware RTC (`pcf85063`)**: Keeps the on-screen clock and date updated every minute directly from the onboard RTC while Wi-Fi is sleeping.
* **ESP-IDF Light Sleep (10–80 MHz)**: Enabled dynamic power management (`CONFIG_PM_ENABLE`, `Tickless Idle`, 10–80 MHz CPU scaling) and disabled unused PSRAM to keep the volatile RLCD screen continuously readable with minimal idle draw.
* **Low-Battery Protection (< 20%)**: Displays a 5-second bilingual warning screen when battery drops below 20%, followed by an automatic **infinite deep sleep** state to prevent over-discharge (manual wake-up via the `KEY` button / GPIO18).

#### 🔧 Controls & Improvements
* **Smart On-Demand Wi-Fi Wakeup**: Pressing the `BOOT` button (GPIO0) automatically wakes Wi-Fi before starting the Push-to-Talk Voice Assistant, then returns Wi-Fi to sleep after the response finishes.
* **New Home Assistant Entities**: Added the **Always Keep WiFi On** switch (to keep Wi-Fi active during OTA updates or continuous wake-word listening) and the **Sync WiFi Now** button for immediate manual synchronization.
* **Idle Audio Shutdown & Build Fix**: Powered off the audio amplifier (`GPIO46`) and disabled continuous wake-word listening (`ALWAYS_OFF`) at boot, increased sensor polling intervals, and removed the pinned `espressif/esp-nn==1.1.2` dependency to fix ESP-IDF CI builds.

---

## [v1.1.1] - 2026-12-17

#### ✨ What's New & Power Optimizations
* **Automatic Light Sleep Mode**: Enabled ESP-IDF dynamic power management (`CONFIG_PM_ENABLE`, `Tickless Idle`), capped CPU frequency at 80 MHz, and enabled Wi-Fi `power_save_mode: LIGHT` to maximize battery life while keeping the volatile RLCD screen continuously powered.
* **Low-Battery Protection (< 20%)**: Displays a 5-second bilingual warning screen when battery drops below 20%, followed by an automatic **infinite deep sleep** state to prevent over-discharge (manual wake-up via the `KEY` button / GPIO18).

#### 🔧 Fixes & Improvements
* **Smart Audio Power Management**: Disabled continuous wake-word listening (`micro_wake_word`) and powered off the audio amplifier (GPIO46) at boot so the CPU can enter sleep states (the voice assistant remains available on-demand via the `BOOT` button / GPIO0 or Home Assistant).
* **Reduced Polling & Boot Overhead**: Increased sensor polling intervals (battery, Wi-Fi signal, SHTC3 temperature/humidity) to 5 minutes, disabled boot I2C scanning, and set logger verbosity to `WARN`.
* **ESP-IDF Build Fix**: Removed the pinned `espressif/esp-nn==1.1.2` dependency to resolve version conflicts with `esp-tflite-micro` (1.4.1) in CI builds.

---

## [v1.1.0] - 2026-12-06

#### ✨ What's New
* **Web Installer (ESP Web Tools)**: Flash the **Waveshare ESP32-S3-RLCD-4.2** board directly from Google Chrome or Microsoft Edge via GitHub Pages (with built-in Wi-Fi provisioning via Improv Serial / captive portal).
* **Runtime Language Switch in Home Assistant**: Added a **Language** selector entity (`Français` / `English`) to dynamically switch the entire on-screen UI (labels, wind directions, forecast text, and date format) without recompiling the firmware.

#### 🔧 Fixes & Improvements
* **Wi-Fi Configuration**: Fixed the `!secret wifi_ssid` reference in `esp32s3rlcd.yaml`.
* **CI/CD & Documentation Automation**: Automated `firmware.factory.bin` builds, screen preview generation, and bilingual changelog updates (`CHANGELOG.md` and `CHANGELOG.fr.md`).

---

## [v1.0.0] - 2026-12-06

#### 📝 Overview
First stable release (**v1.0.0**) of the **ESPHome** configuration for the **Waveshare ESP32-S3-RLCD-4.2** reflective display (400×300 px) with full **Home Assistant** integration.

#### ✨ Key Features
* **Comprehensive RLCD Dashboard (ST7305)**:
  * **Indoor**: Real-time temperature and humidity via the onboard **SHTC3** sensor.
  * **Outdoor**: Temperature, humidity, wind speed/direction, and upcoming weather forecast synced from Home Assistant.
  * **System**: Battery level (voltage, percentage, and dynamic gauge), Wi-Fi signal strength, microphone status, time/date (PCF85063 RTC + HA sync), SSID, and IP address.
* **Voice Assistant & Audio**:
  * On-device wake word detection (`okay_nabu`) via `micro_wake_word` (ES7210 ADC) and voice playback via the ES8311 DAC.
  * Functional hardware buttons: **Boot (GPIO0)** for push-to-talk and **Key (GPIO18)** for mute toggle or deep sleep wakeup.
* **Power Management**:
  * Configurable **Deep Sleep** controlled from Home Assistant (adjustable sleep duration, OTA mode lock, and sleep prevention switch).
* **Built-in Localization**:
  * Defaults to **French** with ready-to-use **English** substitutions included at the top of the configuration file.

#### ⚙️ Requirements
* **Waveshare ESP32-S3-RLCD-4.2** board.
* Font file placed in your ESPHome directory: `fonts/materialdesignicons-webfont.ttf`.
* Configured Home Assistant entities: `weather.forecast_maison`, `sensor.meteo_prochain_changement`, and `input_boolean.ota_mod` (customizable in the YAML file).

---

All notable changes to this project are documented in this file.

[Unreleased]: https://github.com/afer92/esphome-ESP32-S3-RLCD-4.2/compare/v1.2.1...HEAD
[v1.2.1]: https://github.com/afer92/esphome-ESP32-S3-RLCD-4.2/compare/v1.2.0...v1.2.1
[v1.2.0]: https://github.com/afer92/esphome-ESP32-S3-RLCD-4.2/compare/v1.1.1...v1.2.0
[v1.1.1]: https://github.com/afer92/esphome-ESP32-S3-RLCD-4.2/compare/v1.1.0...v1.1.1
[v1.1.0]: https://github.com/afer92/esphome-ESP32-S3-RLCD-4.2/compare/v1.0.0...v1.1.0
[v1.0.0]: https://github.com/afer92/esphome-ESP32-S3-RLCD-4.2/releases/tag/v1.0.0
