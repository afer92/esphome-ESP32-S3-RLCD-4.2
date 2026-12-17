# Changelog

🇬🇧 **English** | 🇫🇷 **[Français](CHANGELOG.fr.md)**

All notable changes to **CrownPanelMeteoStation** are documented in this file.

---

## [Unreleased]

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

[Unreleased]: https://github.com/afer92/esphome-ESP32-S3-RLCD-4.2/compare/v1.1.0...HEAD
[v1.1.0]: https://github.com/afer92/esphome-ESP32-S3-RLCD-4.2/compare/v1.0.0...v1.1.0
[v1.0.0]: https://github.com/afer92/esphome-ESP32-S3-RLCD-4.2/releases/tag/v1.0.0
