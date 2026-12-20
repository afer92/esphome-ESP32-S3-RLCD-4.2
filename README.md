# ESP32-S3-RLCD-4.2 — ESPHome Configuration

[![GitHub Release](https://img.shields.io/github/v/release/afer92/esphome-ESP32-S3-RLCD-4.2)](https://github.com/afer92/esphome-ESP32-S3-RLCD-4.2/releases)
[![ESPHome CI](https://img.shields.io/github/actions/workflow/status/afer92/esphome-ESP32-S3-RLCD-4.2/ci.yml?branch=main&label=ESPHome%20CI)](https://github.com/afer92/esphome-ESP32-S3-RLCD-4.2/actions/workflows/ci.yml)
[![Web Installer](https://img.shields.io/badge/Web%20Installer-ESP%20Web%20Tools-blue)](https://afer92.github.io/esphome-ESP32-S3-RLCD-4.2/)
[![ESPHome](https://img.shields.io/badge/ESPHome-2026.11-grey)](https://esphome.io)
[![License](https://img.shields.io/badge/License-GPL%20v3-grey)](https://github.com/afer92/esphome-ESP32-S3-RLCD-4.2/blob/main/LICENSE)

🌐 **[English](#-english)** | **[Français](#-français)**  
🚀 **[Web Installer (Flash via Browser)](https://afer92.github.io/esphome-ESP32-S3-RLCD-4.2/)** | 📋 **[Changelog (EN)](CHANGELOG.md)** | **[Changelog (FR)](CHANGELOG.fr.md)** | 🤝 **[Contributing](CONTRIBUTING.md)**

![Screen](docs/screen_en.jpg)

---

## 🇬🇧 English

A complete ESPHome YAML configuration for the **Waveshare ESP32-S3-RLCD-4.2** development board (4.2" 400×300 Reflective LCD display).

This setup turns the board into an ultra-low-power indoor/outdoor weather station and an on-demand Home Assistant Voice Assistant node.

### ✨ Features

* **4.2" Reflective LCD (`st7305`)**: Uses the native ESPHome `st7305` display driver (ESPHome **2026.11.0+**) with grouped screen refreshes (`freq_refresh: 5` min) to avoid redundant SPI redraws.
* **Indoor Climate with Runtime Calibration**: Reads local temperature and humidity via the onboard **SHTC3** I2C sensor, with live offset sliders exposed in Home Assistant.
* **Outdoor Weather**: Fetches outdoor temperature, humidity, wind speed/direction, and weather condition icons directly from a Home Assistant `weather` entity, plus the next upcoming weather change (`Next: at x:00`).
* **Network & Status Header/Footer**: Displays Wi-Fi connection status (RSSI or `Wi-Fi Sleep (Eco)` icon), active/muted microphone indicator, connected SSID, IP address, and autonomous RTC-backed date/time (`pcf85063`).
* **Multi-Layer Power Management & Deep Sleep Protection**:
  * Cuts Wi-Fi radio between 15-minute sync cycles (`wifi.disable`).
  * Scales CPU frequency dynamically between **10 MHz and 80 MHz** (ESP-IDF Light Sleep) while keeping the volatile RLCD screen continuously readable.
  * Puts the **ES8311 DAC** and **ES7210 ADC** audio codecs into hardware I2C deep sleep (`< 10 µA`) when idle and wakes them on demand.
  * Enters infinite **deep sleep** with a 5-second bilingual warning screen when battery drops below **20%** (~23.5 hours continuous runtime on internal battery).
* **Home Assistant Voice Assistant**: Supports Push-to-Talk via hardware button (`GPIO0` — automatically wakes Wi-Fi and audio codecs first), optional continuous wake word detection (`micro_wake_word` with *"Okay Nabu"*), ES8311 DAC audio playback, and ES7210 ADC microphone input.

### 📋 Requirements

* **Hardware**: [Waveshare ESP32-S3-RLCD-4.2](https://docs.waveshare.com/ESP32-S3-RLCD-4.2)
* **ESPHome**: Version **2026.11.0** or newer (required for native `st7305` support).
* **Fonts**: Place `materialdesignicons-webfont.ttf` inside your ESPHome `fonts/` directory.

### ⚙️ Configuration & Customization

Before compiling and flashing `esp32s3rlcd.yaml`, update the following parameters to match your environment:

1. **`secrets.yaml`** — Add your Wi-Fi credentials:
   ```yaml
   wifi_ssid: "Your_WiFi_SSID"
   wifi_password: "Your_WiFi_Password"
   ```

2. **Language / Localization** — The display defaults to French and can be switched between **Français** and **English** at any time directly from Home Assistant via the **Language** selector entity (`select.waveshare_esp32_s3_rlcd_42_language`) under the device's **Configuration** section (no recompilation required).

3. **Sensor & Battery Calibration in Home Assistant** — Under the device's **Configuration** section, three persistent sliders allow fine-tuning without reflashing:
   * **Battery Voltage Multiplier** (`2.500`–`3.500`, default `2.989`): Calibrates the ADC voltage divider against a multimeter.
   * **Temperature Offset** (`-10.0` to `+10.0 °C`, default `-3.0 °C`): Adjusts the onboard SHTC3 temperature reading.
   * **Humidity Offset** (`-30.0` to `+30.0 %`, default `+10.0 %`): Adjusts the onboard SHTC3 humidity reading.

4. **Static IP Address (Recommended for Fast Reconnect)** — Update or remove the `manual_ip` section under `wifi:` (a static IP enables ~1-second reconnection during 15-minute sync cycles):
   ```yaml
   wifi:
     manual_ip:
       static_ip: 192.168.0.102
       gateway: 192.168.0.254
       subnet: 255.255.255.0
       dns1: 192.168.0.254
   ```

5. **Home Assistant Local URL (Required for TTS Audio)** — In Home Assistant, go to **Settings → System → Network** and set your local IP address under **Local Network** (e.g., `http://192.168.0.xxx`). Without this, Home Assistant may send an external URL that the ESP32 cannot reach locally.

6. **Weather Entity** — Update `.variables` at the top of `esp32s3rlcd.yaml`:
   ```yaml
   .variables:
     - &weather_entity "weather.forecast_maison"
   ```

### 🔘 Hardware Controls & Home Assistant Entities

| Control / Entity | Pin / Type | Action |
| :--- | :--- | :--- |
| **Boot Button** | `GPIO0` | Hold for Push-to-Talk Voice Assistant (automatically wakes audio codecs & Wi-Fi) |
| **Key Button** | `GPIO18` | Toggles microphone mute; also wakes the ESP32 from low-battery deep sleep |
| **Always Keep WiFi On** | HA Switch (`Config`) | Prevents Wi-Fi from sleeping between cycles (useful for OTA updates or continuous voice) |
| **Sync WiFi Now** | HA Button | Triggers an immediate Wi-Fi wake-up and Home Assistant data synchronization |
| **Battery Voltage Multiplier** | HA Number (`Config`) | Live calibration factor for battery voltage (`GPIO4` ADC divider) |
| **Temperature / Humidity Offset** | HA Numbers (`Config`) | Live calibration offsets for the indoor SHTC3 sensor |

### 🔋 Power Management & Low-Battery Protection

* **On-Demand Wi-Fi Cycle (`Wi-Fi Sleep (Eco)`)**: At boot and every **15 minutes**, the ESP32 enables Wi-Fi, connects to Home Assistant, syncs the hardware RTC (`pcf85063`), fetches outdoor weather, and publishes sensor updates before disabling the Wi-Fi radio (`wifi.disable`) and triggering a single grouped display update. While Wi-Fi is off, the display shows **`Wi-Fi Sleep (Eco)`** with a sleep icon (`zZ`).
* **ESP-IDF Light Sleep (10–80 MHz)**: Because a Reflective LCD (RLCD) is volatile and requires continuous power to retain its image, the firmware uses ESP-IDF dynamic power management (`CONFIG_PM_ENABLE`, `Tickless Idle`, 10–80 MHz CPU scaling) with PSRAM disabled to minimize idle current while keeping the screen always readable.
* **Hardware I2C Codec Power-Down**: At boot and after each voice session, `audio_codecs_sleep` writes directly to the I2C power-down registers of the **ES8311 DAC (`0x18`)** and **ES7210 ADC (`0x40`)** and cuts the speaker amplifier (`GPIO46`). They are automatically re-initialized (`audio_codecs_wake`) whenever Push-to-Talk (`GPIO0`), wake word, or `Play Tune` is triggered.
* **Smoothed Li-Ion Curve & Deep Sleep (< 20%)**: A smoothed linear calibration curve (`4.16 V` = 100% down to `3.42 V` = 20%) prevents sudden drops below 40%. When battery falls below **20%**, a 5-second bilingual warning screen is shown before entering **infinite deep sleep** (turning off the display to protect the cell). Press **Key** (`GPIO18`) or reboot after recharging to wake the device.

### 🌦️ Home Assistant Sensor for Next Weather Change (`sensor.meteo_prochain_changement`)

To display the time and weather icon for the next upcoming weather change in the **Outdoor** column, add this `template:` sensor to your Home Assistant `configuration.yaml` (replace `weather.forecast_maison` with your own weather entity):

```yaml
template:
  - trigger:
      - trigger: time_pattern
        minutes: "/15"
      - trigger: state
        entity_id: weather.forecast_maison
      - trigger: homeassistant
        event: start
    action:
      - action: weather.get_forecasts
        target:
          entity_id: weather.forecast_maison
        data:
          type: hourly
        response_variable: hourly_forecast
    sensor:
      - name: "Meteo Prochain Changement"
        unique_id: meteo_prochain_changement
        icon: mdi:weather-partly-cloudy
        state: >
          {% set current = states('weather.forecast_maison') %}
          {% set forecasts = hourly_forecast['weather.forecast_maison'].forecast %}
          {% set ns = namespace(found=false, result='Stable 24h') %}
          {% for item in forecasts[:24] %}
            {% if not ns.found and as_datetime(item.datetime) > now() and item.condition != current %}
              {% set hour = as_local(as_datetime(item.datetime)).strftime('%Hh') %}
              {% set ns.result = hour ~ ' ' ~ item.condition %}
              {% set ns.found = true %}
            {% endif %}
          {% endfor %}
          {{ ns.result }}
```

> **How it works**: Every 15 minutes (or whenever the weather entity updates), Home Assistant scans the next 24 hourly forecasts and outputs the first hour where the weather condition changes (e.g., `15h rainy`), which the ESP32 automatically renders as **`Next: at 15:00`** (or **`Ensuite : à 15h`**) alongside the matching weather icon.

---

![Screen](docs/screen.jpg)

## 🇫🇷 Français

Une configuration YAML ESPHome complète pour la carte de développement **Waveshare ESP32-S3-RLCD-4.2** (écran LCD réflectif 4,2" 400×300).

Ce projet transforme la carte en station météo intérieure/extérieure très basse consommation et en satellite vocal à la demande pour Home Assistant.

### ✨ Fonctionnalités

* **Écran LCD Réflectif 4,2" (`st7305`)** : Utilise le pilote natif `st7305` d'ESPHome (**2026.11.0+**) avec rafraîchissement groupé (`freq_refresh: 5` min) pour éviter les redessins SPI redondants.
* **Climat intérieur avec calibration en direct** : Mesure la température et l'humidité locales via le capteur I2C intégré **SHTC3**, avec curseurs d'ajustement exposés dans Home Assistant.
* **Météo extérieure** : Récupère la température, l'humidité, la vitesse/direction du vent et les icônes météo depuis une entité `weather` de Home Assistant, ainsi que le prochain changement de temps (`Ensuite : à xh`).
* **En-tête et pied de page complets** : Affiche l'état du Wi-Fi (RSSI ou icône `Wi-Fi en veille (Éco)`), l'indicateur micro actif/muet, le SSID connecté, l'adresse IP, ainsi que l'heure et la date autonomes gérées par l'horloge RTC (`pcf85063`).
* **Gestion énergétique avancée & Sécurité batterie** :
  * Coupe complètement la radio Wi-Fi entre les cycles de synchronisation de 15 minutes (`wifi.disable`).
  * Ajuste dynamiquement la fréquence CPU entre **10 MHz et 80 MHz** (Light Sleep ESP-IDF) pour garder l'écran RLCD allumé en continu.
  * Place les codecs audio **ES8311 (DAC)** et **ES7210 (ADC)** en veille matérielle I2C (`< 10 µA`) au repos et les réveille à la demande.
  * Bascule en **deep sleep infini** avec écran d'alerte bilingue de 5 secondes sous **20 %** de batterie (~23,5 h d'autonomie continue sur batterie interne).
* **Assistant Vocal Home Assistant** : Activation Push-to-Talk via bouton physique (`GPIO0` — réveille automatiquement les codecs audio et le Wi-Fi), détection locale optionnelle du mot-clé *"Okay Nabu"* (`micro_wake_word`), sortie audio via DAC ES8311 et microphone via ADC ES7210.

### 📋 Prérequis

* **Matériel** : [Waveshare ESP32-S3-RLCD-4.2](https://docs.waveshare.com/ESP32-S3-RLCD-4.2)
* **ESPHome** : Version **2026.11.0** ou supérieure (requise pour le support natif du pilote `st7305`).
* **Polices** : Placez le fichier `materialdesignicons-webfont.ttf` dans votre dossier `fonts/` d'ESPHome.

### ⚙️ Configuration et personnalisation

Avant de compiler et flasher `esp32s3rlcd.yaml`, adaptez les éléments suivants à votre installation :

1. **`secrets.yaml`** — Ajoutez vos identifiants Wi-Fi :
   ```yaml
   wifi_ssid: "Votre_SSID_WiFi"
   wifi_password: "Votre_Mot_De_Passe_WiFi"
   ```

2. **Langue de l'affichage** — L'interface est configurée en français par défaut et peut être basculée entre **Français** et **English** à tout moment directement depuis Home Assistant via le sélecteur **Language** (`select.waveshare_esp32_s3_rlcd_42_language`) dans la section **Configuration** de l'appareil (aucune recompilation requise).

3. **Calibration des capteurs et de la batterie dans Home Assistant** — Dans la section **Configuration** de l'appareil, trois curseurs sauvegardés en mémoire Flash permettent d'ajuster les mesures sans recompiler :
   * **Battery Voltage Multiplier** (`2.500`–`3.500`, défaut `2.989`) : Étalonne le pont diviseur de tension batterie par rapport à un multimètre.
   * **Temperature Offset** (`-10.0` à `+10.0 °C`, défaut `-3.0 °C`) : Corrige la température intérieure du capteur SHTC3.
   * **Humidity Offset** (`-30.0` à `+30.0 %`, défaut `+10.0 %`) : Corrige l'humidité intérieure du capteur SHTC3.

4. **Adresse IP statique (Recommandée pour une reconnexion rapide)** — Modifiez ou supprimez le bloc `manual_ip` sous `wifi:` (une IP statique permet de se reconnecter en ~1 seconde lors des cycles de 15 minutes) :
   ```yaml
   wifi:
     manual_ip:
       static_ip: 192.168.0.102
       gateway: 192.168.0.254
       subnet: 255.255.255.0
       dns1: 192.168.0.254
   ```

5. **URL locale Home Assistant (Requise pour l'audio TTS)** — Dans Home Assistant, allez dans **Paramètres → Système → Réseau** et renseignez votre adresse IP locale sous **Réseau local** (ex. `http://192.168.0.xxx`). Sans cela, Home Assistant risque d'envoyer une URL externe inaccessible localement par l'ESP32.

6. **Entité météo** — Modifiez l'ancre `.variables` en haut de `esp32s3rlcd.yaml` :
   ```yaml
   .variables:
     - &weather_entity "weather.forecast_maison"
   ```

### 🔘 Boutons physiques et entités Home Assistant

| Contrôle / Entité | Broche / Type | Action |
| :--- | :--- | :--- |
| **Boot Button** | `GPIO0` | Maintenir appuyé pour parler à l'assistant vocal (réveille automatiquement codecs audio & Wi-Fi) |
| **Key Button** | `GPIO18` | Active/désactive le micro (muet) ; réveille également l'ESP32 du *deep sleep* batterie faible |
| **Always Keep WiFi On** | Interrupteur HA (`Config`) | Maintient le Wi-Fi actif en continu (utile pour les mises à jour OTA ou l'écoute vocale continue) |
| **Sync WiFi Now** | Bouton HA | Force un réveil immédiat du Wi-Fi et une synchronisation avec Home Assistant |
| **Battery Voltage Multiplier** | Curseur HA (`Config`) | Coefficient d'étalonnage en direct de la tension batterie (ADC `GPIO4`) |
| **Temperature / Humidity Offset** | Curseurs HA (`Config`) | Offsets d'étalonnage en direct du capteur intérieur SHTC3 |

### 🔋 Gestion de l'énergie et protection batterie faible

* **Cycles Wi-Fi à la demande (`Wi-Fi en veille (Éco)`)** : Au démarrage puis toutes les **15 minutes**, l'ESP32 active le Wi-Fi, se connecte à Home Assistant, synchronise l'horloge matérielle (`pcf85063`), récupère la météo extérieure et envoie les mesures capteurs avant de couper la radio (`wifi.disable`) et d'effectuer un unique rafraîchissement groupé de l'écran. Pendant la veille radio, l'écran affiche **`Wi-Fi en veille (Éco)`** avec une icône sommeil (`zZ`).
* **Light Sleep ESP-IDF (10–80 MHz)** : Un écran LCD réflectif (RLCD) étant volatil et nécessitant une alimentation continue pour conserver son affichage, le firmware exploite la gestion dynamique d'alimentation ESP-IDF (`CONFIG_PM_ENABLE`, `Tickless Idle`, fréquence CPU 10–80 MHz) avec la PSRAM désactivée pour minimiser la consommation tout en gardant l'écran lisible en permanence.
* **Mise en veille matérielle I2C des codecs audio** : À la fin du cycle de démarrage et après chaque interaction vocale, le script `audio_codecs_sleep` écrit directement dans les registres de mise en veille des puces **ES8311 (`0x18`)** et **ES7210 (`0x40`)** et coupe l'amplificateur (`GPIO46`). Ils sont réveillés et réinitialisés automatiquement (`audio_codecs_wake`) lors d'un appui sur **Boot** (`GPIO0`), d'une détection de mot-clé ou de **Play Tune**.
* **Courbe Li-Ion lissée & Deep Sleep (< 20 %)** : Une courbe de calibration linéaire régulière (`4,16 V` = 100 % jusqu'à `3,42 V` = 20 %) évite toute chute brutale sous 40 %. Si le niveau de batterie descend sous **20 %**, un message d'alerte bilingue s'affiche à l'écran pendant 5 secondes avant de basculer en **deep sleep infini** (coupant l'écran pour protéger l'accumulateur). Appuyez sur le bouton **Key** (`GPIO18`) ou redémarrez la carte après recharge pour la réveiller.

### 🌦️ Capteur Home Assistant pour « Ensuite : à xh » (`sensor.meteo_prochain_changement`)

Pour afficher l'heure et l'icône du prochain changement de météo dans la colonne **Extérieur**, ajoutez ce capteur `template:` dans le fichier `configuration.yaml` de Home Assistant (en remplaçant `weather.forecast_maison` par votre entité météo) :

```yaml
template:
  - trigger:
      - trigger: time_pattern
        minutes: "/15"
      - trigger: state
        entity_id: weather.forecast_maison
      - trigger: homeassistant
        event: start
    action:
      - action: weather.get_forecasts
        target:
          entity_id: weather.forecast_maison
        data:
          type: hourly
        response_variable: hourly_forecast
    sensor:
      - name: "Meteo Prochain Changement"
        unique_id: meteo_prochain_changement
        icon: mdi:weather-partly-cloudy
        state: >
          {% set current = states('weather.forecast_maison') %}
          {% set forecasts = hourly_forecast['weather.forecast_maison'].forecast %}
          {% set ns = namespace(found=false, result='Stable 24h') %}
          {% for item in forecasts[:24] %}
            {% if not ns.found and as_datetime(item.datetime) > now() and item.condition != current %}
              {% set hour = as_local(as_datetime(item.datetime)).strftime('%Hh') %}
              {% set ns.result = hour ~ ' ' ~ item.condition %}
              {% set ns.found = true %}
            {% endif %}
          {% endfor %}
          {{ ns.result }}
```

> **Fonctionnement** : Toutes les 15 minutes (ou à chaque mise à jour de l'entité météo), Home Assistant parcourt les 24 prochaines prévisions horaires et renvoie la première heure où le temps change (ex. `15h rainy`), que l'ESP32 convertit automatiquement en **`Ensuite : à 15h`** accompagné de l'icône correspondante.

---

## 📄 License / Licence

This project is open-source and available under the [GNU General Public License v3.0](LICENSE).
