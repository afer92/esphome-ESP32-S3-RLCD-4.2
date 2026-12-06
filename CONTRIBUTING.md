# Contributing / Contribuer

🌐 **[English](#-english)** | **[Français](#-français)**

---

## 🇬🇧 English

Thank you for your interest in contributing to the **Waveshare ESP32-S3-RLCD-4.2 ESPHome Configuration** project!

### 🐛 Reporting Bugs & Suggesting Improvements
* **Open an Issue**: Before creating a new issue, please check existing issues to avoid duplicates.
* **Include Details**: Specify your **ESPHome version** (must be `2026.11.0+`), Home Assistant version, relevant logs, and the exact section of `esp32s3rlcd.yaml` concerned.

### 🔧 Submitting Pull Requests
1. **Fork & Branch**: Fork the repository and create a dedicated branch (`feat/my-feature` or `fix/my-fix`).
2. **Keep Secrets Safe**: Never commit real Wi-Fi credentials (`secrets.yaml`), personal static IPs, or private entity names. Keep generic placeholders in the main YAML.
3. **Preserve Localization**: If you add or modify on-screen text, update both the default French strings and the commented English examples under `substitutions:` in `esp32s3rlcd.yaml`.
4. **Validate Configuration**: Ensure the file compiles cleanly with `esphome config esp32s3rlcd.yaml` before submitting.
5. **Documentation**: Update `README.md` (both English and French sections) if your change introduces new entities, pins, or setup steps.

### 📝 Changelog & Releases
* Do **not** manually edit `CHANGELOG.md` or `CHANGELOG.fr.md` in Pull Requests—both files are automatically generated from bilingual GitHub Releases via GitHub Actions.

---

## 🇫🇷 Français

Merci pour votre intérêt et vos contributions au projet **Configuration ESPHome pour Waveshare ESP32-S3-RLCD-4.2** !

### 🐛 Signaler un bug ou proposer une amélioration
* **Ouvrir une Issue** : Vérifiez d'abord qu'aucune issue similaire n'existe déjà.
* **Fournir le contexte** : Indiquez votre **version d'ESPHome** (`2026.11.0+` requise), votre version de Home Assistant, les journaux (logs) pertinents ainsi que la section concernée de `esp32s3rlcd.yaml`.

### 🔧 Proposer une Pull Request
1. **Fork & Branche** : Forkez le dépôt et créez une branche dédiée (`feat/ma-fonctionnalite` ou `fix/mon-correctif`).
2. **Protéger vos données privées** : Ne publiez jamais vos vrais identifiants Wi-Fi (`secrets.yaml`), votre IP publique ou des entités strictement personnelles. Conservez les valeurs génériques dans le fichier principal.
3. **Respecter le support bilingue** : Si vous ajoutez ou modifiez un texte affiché à l'écran, mettez à jour les chaînes par défaut en français **et** les exemples commentés en anglais sous `substitutions:` dans `esp32s3rlcd.yaml`.
4. **Valider la compilation** : Vérifiez que la configuration est valide via `esphome config esp32s3rlcd.yaml` avant de soumettre votre Pull Request.
5. **Documentation** : Mettez à jour le `README.md` (dans les sections anglaise et française) si votre modification ajoute de nouvelles entités, broches ou étapes de configuration.

### 📝 Changelog et Releases
* Ne modifiez **pas** manuellement `CHANGELOG.md` ni `CHANGELOG.fr.md` dans vos Pull Requests : ces deux fichiers sont générés automatiquement par GitHub Actions à chaque publication de release bilingue.
