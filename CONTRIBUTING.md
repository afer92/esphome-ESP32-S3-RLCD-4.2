# Contributing / Contribuer

🌐 **[English](#-english)** | **[Français](#-français)**

---

## 🇬🇧 English

Thank you for your interest in contributing to the **Waveshare ESP32-S3-RLCD-4.2 ESPHome Configuration** project!

### 🐛 Reporting Bugs & Suggesting Improvements
* **Open an Issue**: Before creating a new issue, please check existing issues to avoid duplicates and use the provided [Issue Templates](.github/ISSUE_TEMPLATE).
* **Include Details**: Specify your **ESPHome version** (must be `2026.11.0+`), Home Assistant version, installation method (Web Installer or local CLI), relevant logs, and the exact section of `esp32s3rlcd.yaml` concerned.

### 🔧 Submitting Pull Requests
1. **Fork & Branch**: Fork the repository and create a dedicated branch (`feat/my-feature` or `fix/my-fix`).
2. **Keep Secrets Safe**: Never commit real Wi-Fi credentials (`secrets.yaml`), personal static IPs, or private entity names. Keep generic placeholders in the main YAML.
3. **Preserve Dynamic Localization**: On-screen UI language is switched dynamically at runtime via the `ui_language` selector (`Français` / `English`). If you add or modify on-screen text inside the display `lambda:`, make sure both `is_en` (English) and default French strings are updated.
4. **Respect Power Management & Hardware Codec Sleep**: Keep battery efficiency in mind:
   * Preserve the 15-minute on-demand Wi-Fi sleep cycle (`wifi_sync_cycle` / `Wi-Fi Sleep (Eco)`), `reboot_timeout: 0s` on `wifi:` and `api:`, grouped display refreshes (`freq_refresh`), and hardware RTC updates (`pcf85063`).
   * Keep ESP-IDF **Light Sleep** (10–80 MHz CPU scaling, PSRAM disabled), hardware I2C power-down of the audio codecs (`audio_codecs_sleep` / `audio_codecs_wake` for ES8311 `0x18` & ES7210 `0x40` + `GPIO46` amp off), and `< 20%` low-battery deep sleep protection intact.
5. **Validate Configuration**: Ensure the file compiles cleanly with `esphome config esp32s3rlcd.yaml` before submitting.
6. **Documentation**: Update `README.md` (both English and French sections) if your change introduces new entities, pins, or setup steps.

### 📝 Changelog & Releases
* Do **not** manually edit `CHANGELOG.md` or `CHANGELOG.fr.md` in Pull Requests—both files are automatically generated from bilingual GitHub Releases via GitHub Actions.

---

## 🇫🇷 Français

Merci pour votre intérêt et vos contributions au projet **Configuration ESPHome pour Waveshare ESP32-S3-RLCD-4.2** !

### 🐛 Signaler un bug ou proposer une amélioration
* **Ouvrir une Issue** : Vérifiez d'abord qu'aucune issue similaire n'existe déjà et utilisez les [modèles d'issues](.github/ISSUE_TEMPLATE) mis à disposition.
* **Fournir le contexte** : Indiquez votre **version d'ESPHome** (`2026.11.0+` requise), votre version de Home Assistant, la méthode d'installation (Installateur Web ou CLI locale), les journaux (logs) pertinents ainsi que la section concernée de `esp32s3rlcd.yaml`.

### 🔧 Proposer une Pull Request
1. **Fork & Branche** : Forkez le dépôt et créez une branche dédiée (`feat/ma-fonctionnalite` ou `fix/mon-correctif`).
2. **Protéger vos données privées** : Ne publiez jamais vos vrais identifiants Wi-Fi (`secrets.yaml`), votre IP publique ou des entités strictement personnelles. Conservez les valeurs génériques dans le fichier principal.
3. **Respecter la traduction dynamique** : La langue de l'écran bascule dynamiquement à l'exécution via le sélecteur `ui_language` (`Français` / `English`). Si vous ajoutez ou modifiez un texte dans le `lambda:` de l'affichage, veillez à mettre à jour les deux langues (`is_en` pour l'anglais et la valeur par défaut pour le français).
4. **Préserver la gestion énergétique et la veille des codecs audio** : Veillez à maintenir l'autonomie sur batterie :
   * Préservez le cycle de veille Wi-Fi toutes les 15 minutes (`wifi_sync_cycle` / `Wi-Fi en veille (Éco)`), l'option `reboot_timeout: 0s` sur `wifi:` et `api:`, les rafraîchissements groupés de l'écran (`freq_refresh`) ainsi que la synchronisation de l'horloge RTC matérielle (`pcf85063`).
   * Conservez le mode **Light Sleep** ESP-IDF (plage CPU 10–80 MHz, PSRAM désactivée), la mise en veille matérielle I2C des codecs audio (`audio_codecs_sleep` / `audio_codecs_wake` pour ES8311 `0x18` et ES7210 `0x40` + coupure ampli `GPIO46`) et la protection batterie faible (`< 20 %`).
5. **Valider la compilation** : Vérifiez que la configuration est valide via `esphome config esp32s3rlcd.yaml` avant de soumettre votre Pull Request.
6. **Documentation** : Mettez à jour le `README.md` (dans les sections anglaise et française) si votre modification ajoute de nouvelles entités, broches ou étapes de configuration.

### 📝 Changelog et Releases
* Ne modifiez **pas** manuellement `CHANGELOG.md` ni `CHANGELOG.fr.md` dans vos Pull Requests : ces deux fichiers sont générés automatiquement par GitHub Actions à chaque publication de release bilingue.
