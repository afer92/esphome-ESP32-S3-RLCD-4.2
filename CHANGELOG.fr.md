# Journal des modifications (Changelog)

🇬🇧 **[English](CHANGELOG.md)** | 🇫🇷 **Français**

Toutes les modifications notables apportées à **CrownPanelMeteoStation** sont documentées dans ce fichier.

---

## [Unreleased]

---
## [v1.1.1] - 2026-12-17

#### ✨ Nouveautés & Optimisations Énergétiques
* **Mode Veille Légère (Light Sleep)** : Activation de la gestion dynamique d'alimentation ESP-IDF (`CONFIG_PM_ENABLE`, `Tickless Idle`), plafonnement de la fréquence CPU à 80 MHz et activation du mode d'économie Wi-Fi (`power_save_mode: LIGHT`) pour prolonger l'autonomie sur batterie tout en conservant l'affichage RLCD actif en permanence.
* **Protection batterie faible (< 20 %)** : Affichage d'un écran d'alerte bilingue pendant 5 secondes lorsque la batterie passe sous 20 %, suivi d'un passage automatique en **deep sleep infini** (réveil manuel par appui sur le bouton `KEY` / GPIO18).

#### 🔧 Corrections & Améliorations
* **Gestion intelligente de l'audio** : Désactivation de l'écoute vocale continue (`micro_wake_word`) et coupure matérielle de l'amplificateur audio (GPIO46) au démarrage afin d'autoriser la mise en veille du processeur (l'assistant vocal reste activable via le bouton `BOOT` / GPIO0 ou depuis Home Assistant).
* **Réduction de l'activité périodique** : Espacement des relevés de capteurs (batterie, signal Wi-Fi, température/humidité SHTC3) à 5 minutes, suppression du scan I2C au démarrage et passage des journaux en niveau `WARN`.
* **Compilation ESP-IDF** : Suppression du verrouillage de version `espressif/esp-nn==1.1.2` pour assurer la compatibilité avec `esp-tflite-micro` (1.4.1) lors de la compilation automatique.

---

## [v1.1.0] - 2026-12-06

#### ✨ Nouveautés
* **Installateur Web (ESP Web Tools)** : Possibilité de flasher directement la carte **Waveshare ESP32-S3-RLCD-4.2** depuis Google Chrome ou Microsoft Edge via GitHub Pages (avec configuration Wi-Fi intégrée via Improv Serial / portail captif).
* **Changement de langue dynamique depuis Home Assistant** : Ajout d'une entité de sélection **Language** (`Français` / `English`) permettant de basculer instantanément toute l'interface de l'écran (libellés, directions du vent, prévisions météo et format de date) sans recompiler le firmware.

#### 🔧 Corrections & Améliorations
* **Configuration Wi-Fi** : Correction de la référence `!secret wifi_ssid` dans `esp32s3rlcd.yaml`.
* **Automatisation CI/CD & Documentation** : Compilation automatique du binaire `firmware.factory.bin`, mise à jour des aperçus d'écran et synchronisation automatique des journaux de modifications (`CHANGELOG.md` et `CHANGELOG.fr.md`).

---

## [v1.0.0] - 2026-12-06

#### 📝 Présentation
Première version stable (**v1.0.0**) de la configuration **ESPHome** dédiée à l'écran réflectif **Waveshare ESP32-S3-RLCD-4.2** (400×300 px) avec intégration complète à **Home Assistant**.

#### ✨ Fonctionnalités principales
* **Affichage RLCD complet (ST7305)** :
  * **Intérieur** : Température et humidité en temps réel via le capteur intégré **SHTC3**.
  * **Extérieur** : Température, humidité, vitesse/direction du vent et prochaine évolution météo synchronisées depuis Home Assistant.
  * **Système** : Niveau de batterie (tension, pourcentage et jauge dynamique), qualité du signal Wi-Fi, état du microphone, heure/date (RTC PCF85063 + synchronisation HA), SSID et adresse IP.
* **Assistant Vocal & Audio** :
  * Détection locale du mot-clé (`okay_nabu`) via `micro_wake_word` (codec ADC ES7210) et réponses vocales via le DAC ES8311.
  * Boutons physiques fonctionnels : **Boot (GPIO0)** pour déclencher l'écoute manuelle et **Key (GPIO18)** pour couper le micro ou réveiller l'appareil.
* **Gestion de l'énergie** :
  * Mode **Deep Sleep** configurable directement depuis Home Assistant (durée de sommeil ajustable, mode OTA et interrupteur de maintien éveillé).
* **Localisation intégrée** :
  * Interface en **français** par défaut avec possibilité de basculer facilement en **anglais** via les substitutions en tête de fichier.

#### ⚙️ Prérequis
* Carte **Waveshare ESP32-S3-RLCD-4.2**.
* Fichiers de polices requis dans votre dossier ESPHome : `fonts/materialdesignicons-webfont.ttf`.
* Entités Home Assistant configurées : `weather.forecast_maison`, `sensor.meteo_prochain_changement` et `input_boolean.ota_mod` (adaptables dans le YAML).

---

Toutes les modifications notables de ce projet sont documentées dans ce fichier.

[Unreleased]: https://github.com/afer92/esphome-ESP32-S3-RLCD-4.2/compare/v1.1.1...HEAD
[v1.1.1]: https://github.com/afer92/esphome-ESP32-S3-RLCD-4.2/compare/Unreleased...v1.1.1
[v1.1.0]: https://github.com/afer92/esphome-ESP32-S3-RLCD-4.2/compare/v1.0.0...v1.1.0
[v1.0.0]: https://github.com/afer92/esphome-ESP32-S3-RLCD-4.2/releases/tag/v1.0.0
