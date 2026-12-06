import glob
import os
import re
from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 400, 300
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


def find_font(candidates, fallback="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
    for pattern in candidates:
        matches = glob.glob(pattern, recursive=True)
        if matches:
            return matches[0]
    return fallback


ROBOTO_REG = find_font([
    "fonts/Roboto-Regular.ttf",
    "/usr/share/fonts/**/Roboto-Regular.ttf",
    "/usr/share/fonts/**/LiberationSans-Regular.ttf",
])
ROBOTO_BOLD = find_font(
    [
        "fonts/Roboto-Bold.ttf",
        "/usr/share/fonts/**/Roboto-Bold.ttf",
        "/usr/share/fonts/**/LiberationSans-Bold.ttf",
    ],
    fallback="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
)
MDI_FONT = find_font(
    [
        "fonts/materialdesignicons-webfont.ttf",
        "/usr/share/fonts/**/materialdesignicons-webfont.ttf",
    ],
    fallback=ROBOTO_REG,
)

# Chargement des polices aux tailles et graisses exactes du YAML
font_label = ImageFont.truetype(ROBOTO_FONT, 16)
font_title = ImageFont.truetype(ROBOTO_FONT, 20)
font_small = ImageFont.truetype(ROBOTO_FONT, 13)

font_value = ImageFont.truetype(ROBOTO_FONT, 56)
font_value.set_variation_by_axes([100, 700])

font_humidity = ImageFont.truetype(ROBOTO_FONT, 42)
font_humidity.set_variation_by_axes([100, 700])

font_medium = ImageFont.truetype(ROBOTO_FONT, 20)
font_medium.set_variation_by_axes([100, 700])

font_mdi_weather = ImageFont.truetype(MDI_FONT, 42)
font_mdi_weather_small = ImageFont.truetype(MDI_FONT, 28)
font_mdi_humidity = ImageFont.truetype(MDI_FONT, 32)
font_mdi_status = ImageFont.truetype(MDI_FONT, 24)
font_mdi_inline = ImageFont.truetype(MDI_FONT, 19)


def parse_substitutions(yaml_path="esp32s3rlcd.yaml"):
    with open(yaml_path, "r", encoding="utf-8") as f:
        content = f.read()

    fr_subs = {
        "txt_title": "ESP32-S3-RLCD-4.2",
        "txt_indoor": "INTÉRIEUR",
        "txt_outdoor": "EXTÉRIEUR",
        "txt_wind_dir": "SO",
        "txt_next_at": "Ensuite : à 15h",
        "fmt_time": "14:32",
        "fmt_date": "06/12/2026",
    }
    en_subs = {
        "txt_title": "ESP32-S3-RLCD-4.2",
        "txt_indoor": "INDOOR",
        "txt_outdoor": "OUTDOOR",
        "txt_wind_dir": "SW",
        "txt_next_at": "Next: at 15:00",
        "fmt_time": "14:32",
        "fmt_date": "2026-12-06",
    }

    # Extraction dynamique des substitutions actives si modifiées dans le YAML
    for key in ["txt_title", "txt_indoor", "txt_outdoor"]:
        m = re.search(rf'^\s*{key}:\s*"([^"]+)"', content, re.MULTILINE)
        if m:
            fr_subs[key] = m.group(1)

    return fr_subs, en_subs


def draw_text(draw, xy, text, font, fill=BLACK, anchor="la"):
    draw.text(xy, text, font=font, fill=fill, anchor=anchor)
    return draw.textbbox(xy, text, font=font, anchor=anchor)


def render_screen(subs, output_path):
    img = Image.new("RGB", (WIDTH, HEIGHT), WHITE)
    draw = ImageDraw.Draw(img)

    # 1. Barre de titre noire (0 -> 40 px)
    draw.rectangle([0, 0, 400, 40], fill=BLACK)
    draw_text(draw, (200, 20), subs["txt_title"], font_title, fill=WHITE, anchor="mm")

    # Icône Micro actif (en haut à gauche) & Wi-Fi plein (en haut à droite)
    draw_text(draw, (12, 20), "\U000F036C", font_mdi_status, fill=WHITE, anchor="lm")
    draw_text(draw, (388, 20), "\U000F0928", font_mdi_status, fill=WHITE, anchor="rm")

    # Séparateurs principaux
    draw.line([(200, 40), (200, 215)], fill=BLACK, width=1)
    draw.line([(0, 215), (400, 215)], fill=BLACK, width=1)
    draw.line([(0, 245), (400, 245)], fill=BLACK, width=1)

    # 2A. Colonne Gauche : INTÉRIEUR
    draw_text(draw, (15, 58), "\U000F02DC", font_mdi_status, fill=BLACK, anchor="lm")
    draw_text(draw, (44, 58), subs["txt_indoor"], font_label, fill=BLACK, anchor="lm")

    bbox = draw_text(draw, (15, 78), "21.4", font_value, fill=BLACK, anchor="la")
    w_tin = bbox[2] - bbox[0]
    draw_text(draw, (15 + w_tin + 4, 86), "°C", font_label, fill=BLACK, anchor="la")

    draw_text(draw, (15, 178), "\U000F058C", font_mdi_humidity, fill=BLACK, anchor="lm")
    draw_text(draw, (50, 178), "48 %", font_humidity, fill=BLACK, anchor="lm")

    # 2B. Colonne Droite : EXTÉRIEUR
    draw_text(draw, (215, 58), "\U000F0405", font_mdi_status, fill=BLACK, anchor="lm")
    draw_text(draw, (244, 58), subs["txt_outdoor"], font_label, fill=BLACK, anchor="lm")

    bbox_out = draw_text(draw, (212, 74), "12.8", font_value, fill=BLACK, anchor="la")
    w_tout = bbox_out[2] - bbox_out[0]
    draw_text(draw, (212 + w_tout + 3, 82), "°C", font_label, fill=BLACK, anchor="la")

    # Icône météo principale (partly-cloudy)
    draw_text(draw, (392, 66), "\U000F0595", font_mdi_weather, fill=BLACK, anchor="ra")

    # Humidité extérieure
    bbox_hum = draw_text(draw, (390, 122), "74 %", font_label, fill=BLACK, anchor="rm")
    w_hum = bbox_hum[2] - bbox_hum[0]
    draw_text(draw, (390 - w_hum - 4, 122), "\U000F058C", font_mdi_inline, fill=BLACK, anchor="rm")

    # Vent
    draw_text(draw, (215, 152), "\U000F059D", font_mdi_status, fill=BLACK, anchor="lm")
    draw_text(draw, (244, 152), f"18 km/h ({subs['txt_wind_dir']})", font_medium, fill=BLACK, anchor="lm")

    # Prochaine évolution météo
    bbox_next = draw_text(draw, (215, 186), subs["txt_next_at"], font_medium, fill=BLACK, anchor="lm")
    w_next = bbox_next[2] - bbox_next[0]
    draw_text(draw, (215 + w_next + 6, 186), "\U000F0597", font_mdi_weather_small, fill=BLACK, anchor="lm")

    # 3. Zone Batterie (215 -> 245 px)
    bbox_bat_ico = draw_text(draw, (15, 230), "\U000F0079", font_mdi_status, fill=BLACK, anchor="lm")
    bx = 15 + (bbox_bat_ico[2] - bbox_bat_ico[0]) + 8

    bbox_bat_txt = draw_text(draw, (385, 230), "3.98V (84%)", font_label, fill=BLACK, anchor="rm")
    w_bat = bbox_bat_txt[2] - bbox_bat_txt[0]

    bw = (385 - w_bat - 14) - bx
    by, bh = 222, 16
    draw.rectangle([bx, by, bx + bw, by + bh], outline=BLACK, width=1)
    draw.rectangle([bx + bw, by + 4, bx + bw + 3, by + bh - 4], fill=BLACK)
    fill_w = int((bw - 4) * 0.84)
    draw.rectangle([bx + 2, by + 2, bx + 2 + fill_w, by + bh - 2], fill=BLACK)

    # 4. Pied de page (245 -> 300 px)
    draw_text(draw, (15, 262), subs["fmt_time"], font_label, fill=BLACK, anchor="la")
    draw_text(draw, (385, 262), subs["fmt_date"], font_label, fill=BLACK, anchor="ra")
    draw_text(draw, (200, 254), "Maison_WiFi", font_small, fill=BLACK, anchor="ma")
    draw_text(draw, (200, 272), "192.168.0.102", font_small, fill=BLACK, anchor="ma")

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    img.save(output_path, "JPEG", quality=95)
    print(f"Generated {output_path}")


if __name__ == "__main__":
    fr_subs, en_subs = parse_substitutions()
    render_screen(fr_subs, "docs/screen.jpg")
    render_screen(en_subs, "docs/screen_en.jpg")
