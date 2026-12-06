import os
import re

owner = os.environ.get("GITHUB_REPOSITORY_OWNER", "afer92")
repo_full = os.environ.get("GITHUB_REPOSITORY", f"{owner}/esphome-ESP32-S3-RLCD-4.2")
repo_name = repo_full.split("/")[-1]

# Construction dynamique des URLs en morceaux
gh_host = "https://" + "github.com"
shields_host = "https://" + "img.shields.io"
pages_host = "https://" + f"{owner}.github.io"
esphome_host = "https://" + "esphome.io"

repo_url = f"{gh_host}/{repo_full}"
pages_url = f"{pages_host}/{repo_name}/"

badge_release = f"[![GitHub Release]({shields_host}/github/v/release/{repo_full})]({repo_url}/releases)"
badge_ci = f"[![ESPHome CI]({shields_host}/github/actions/workflow/status/{repo_full}/ci.yml?branch=main&label=ESPHome%20CI)]({repo_url}/actions/workflows/ci.yml)"
badge_web = f"[![Web Installer]({shields_host}/badge/Web%20Installer-ESP%20Web%20Tools-blue)]({pages_url})"
badge_esphome = f"[![ESPHome]({shields_host}/badge/ESPHome-2026.11-grey)]({esphome_host})"
badge_license = f"[![License]({shields_host}/badge/License-GPL%20v3-grey)]({repo_url}/blob/main/LICENSE)"

nav_langs = "🌐 **[English](#-english)** | **[Français](#-français)**  "
nav_links = (
    f"🚀 **[Web Installer (Flash via Browser)]({pages_url})** | "
    f"📋 **[Changelog (EN)](CHANGELOG.md)** | "
    f"**[Changelog (FR)](CHANGELOG.fr.md)** | "
    f"🤝 **[Contributing](CONTRIBUTING.md)**"
)

header_block = (
    "# ESP32-S3-RLCD-4.2 — ESPHome Configuration\n\n"
    f"{badge_release}\n"
    f"{badge_ci}\n"
    f"{badge_web}\n"
    f"{badge_esphome}\n"
    f"{badge_license}\n\n"
    f"{nav_langs}\n"
    f"{nav_links}"
)

with open("README.md", "r", encoding="utf-8") as f:
    readme = f.read()

# Remplace tout l'en-tête jusqu'à la première image ![Screen]
updated = re.sub(
    r"^# .*?(?=\n+!\[Screen\])",
    header_block,
    readme,
    count=1,
    flags=re.DOTALL,
)

with open("README.md", "w", encoding="utf-8") as f:
    f.write(updated)

print("README.md badges and Web Installer links updated successfully.")
