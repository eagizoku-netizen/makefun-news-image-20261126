#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news image (1024x1024 PNG)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "news.png")
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

def font(bold, size):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

# ---- icons (simple vector drawings, one per story) ----
def icon_tariff(d, x, y, s):
    # bar chart with a % sign
    d.rectangle([x, y + s * 0.55, x + s * 0.22, y + s], fill="#c0392b")
    d.rectangle([x + s * 0.30, y + s * 0.35, x + s * 0.52, y + s], fill="#e67e22")
    d.rectangle([x + s * 0.60, y + s * 0.12, x + s * 0.82, y + s], fill="#27ae60")
    d.line([x, y + s, x + s, y + s], fill="#2c3e50", width=4)
    d.text((x + s * 0.62, y - s * 0.28), "%", font=font(True, int(s * 0.42)),
           fill="#2c3e50")

def icon_missile(d, x, y, s):
    # rocket streaking down-left with a burst
    d.polygon([(x + s * 0.75, y), (x + s * 0.95, y + s * 0.45),
               (x + s * 0.55, y + s * 0.55)], fill="#7f8c8d")
    d.polygon([(x + s * 0.75, y), (x + s * 0.60, y + s * 0.18),
               (x + s * 0.82, y + s * 0.28)], fill="#c0392b")
    d.line([x + s * 0.55, y + s * 0.55, x + s * 0.15, y + s * 0.95],
           fill="#e67e22", width=6)
    for cx, cy, r in [(x + s * 0.18, y + s * 0.78, 14),
                      (x + s * 0.05, y + s * 0.95, 9),
                      (x + s * 0.35, y + s * 0.95, 8)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#f39c12")
    # building silhouette
    d.rectangle([x + s * 0.55, y + s * 0.62, x + s, y + s], fill="#34495e")
    for i in range(3):
        d.rectangle([x + s * 0.62 + i * 14, y + s * 0.70,
                     x + s * 0.70 + i * 14, y + s * 0.78], fill="#f1c40f")

def icon_tanker(d, x, y, s):
    # tanker ship on waves
    d.polygon([(x, y + s * 0.45), (x + s * 0.18, y + s * 0.45),
               (x + s * 0.10, y + s * 0.75), (x + s * 0.95, y + s * 0.75),
               (x + s, y + s * 0.45)], fill="#2c3e50")
    d.rectangle([x + s * 0.28, y + s * 0.18, x + s * 0.45, y + s * 0.45],
                fill="#e74c3c")
    d.rectangle([x + s * 0.62, y + s * 0.28, x + s * 0.80, y + s * 0.45],
                fill="#ecf0f1")
    for i, wy in enumerate([0.84, 0.93]):
        d.arc([x + i * 8, y + s * wy, x + s * 0.5 + i * 8, y + s * wy + 22],
              0, 180, fill="#2980b9", width=4)
    # mine, close to the hull
    d.ellipse([x + s * 0.74, y + s * 0.30, x + s * 0.94, y + s * 0.50],
              fill="#1a1a1a")
    for a, b in [(0.84, 0.30), (0.74, 0.40), (0.94, 0.40)]:
        d.line([x + s * a, y + s * b, x + s * a, y + s * (b - 0.06)],
               fill="#1a1a1a", width=3)

def icon_gaza(d, x, y, s):
    # explosion burst over buildings
    cx, cy = x + s * 0.5, y + s * 0.38
    for ang in range(0, 360, 45):
        import math
        r1, r2 = s * 0.18, s * 0.42
        x1 = cx + r1 * math.cos(math.radians(ang))
        y1 = cy + r1 * math.sin(math.radians(ang))
        x2 = cx + r2 * math.cos(math.radians(ang))
        y2 = cy + r2 * math.sin(math.radians(ang))
        d.line([x1, y1, x2, y2], fill="#e67e22", width=7)
    d.ellipse([cx - s * 0.20, cy - s * 0.20, cx + s * 0.20, cy + s * 0.20],
              fill="#f39c12")
    d.ellipse([cx - s * 0.10, cy - s * 0.10, cx + s * 0.10, cy + s * 0.10],
              fill="#c0392b")
    d.rectangle([x, y + s * 0.72, x + s * 0.38, y + s], fill="#34495e")
    d.rectangle([x + s * 0.58, y + s * 0.80, x + s, y + s], fill="#34495e")

def icon_fire(d, x, y, s):
    # flame over a tanker truck
    d.polygon([(x + s * 0.5, y), (x + s * 0.78, y + s * 0.35),
               (x + s * 0.62, y + s * 0.55), (x + s * 0.85, y + s * 0.45),
               (x + s * 0.5, y + s * 0.75), (x + s * 0.15, y + s * 0.45),
               (x + s * 0.38, y + s * 0.55), (x + s * 0.22, y + s * 0.35)],
              fill="#e67e22")
    d.polygon([(x + s * 0.5, y + s * 0.28), (x + s * 0.66, y + s * 0.52),
               (x + s * 0.5, y + s * 0.68), (x + s * 0.34, y + s * 0.52)],
              fill="#f1c40f")
    d.rounded_rectangle([x, y + s * 0.78, x + s * 0.72, y + s * 0.98],
                        radius=8, fill="#bdc3c7")
    d.rectangle([x + s * 0.74, y + s * 0.82, x + s * 0.98, y + s * 0.98],
                fill="#2c3e50")
    for wx in (0.18, 0.55, 0.86):
        d.ellipse([x + s * wx - 9, y + s * 0.95, x + s * wx + 9, y + s * 0.95 + 18],
                  fill="#1a1a1a")

def icon_parade(d, x, y, s):
    # balloon + rain cloud
    d.ellipse([x + s * 0.15, y, x + s * 0.85, y + s * 0.55], fill="#e74c3c")
    d.ellipse([x + s * 0.28, y + s * 0.10, x + s * 0.48, y + s * 0.28],
              fill="#f1948a")
    d.polygon([(x + s * 0.42, y + s * 0.55), (x + s * 0.58, y + s * 0.55),
               (x + s * 0.5, y + s * 0.68)], fill="#c0392b")
    d.line([x + s * 0.5, y + s * 0.68, x + s * 0.5, y + s * 0.82],
           fill="#7f8c8d", width=3)
    d.ellipse([x, y + s * 0.62, x + s * 0.55, y + s * 0.85], fill="#7f8c8d")
    d.ellipse([x + s * 0.35, y + s * 0.55, x + s * 0.95, y + s * 0.85],
              fill="#95a5a6")
    for rx in (0.15, 0.45, 0.75):
        d.line([x + s * rx, y + s * 0.90, x + s * (rx - 0.06), y + s],
               fill="#2980b9", width=4)

STORIES = [
    ("US TARIFFS ON 14 PARTNERS", "#8e44ad",
     "USTR proposes new tariffs on 14 trade partners, including China, the EU and Japan, after a probe into overcapacity. China faces up to 20%. A hearing is set for 25 January.",
     icon_tariff),
    ("MISSILES HIT KYIV", "#c0392b",
     "A Russian overnight missile and drone attack hit a shopping centre in Kyiv's Desnianskyi district, injuring seven. Russia fired 112 drones; Ukraine says it shot down 88.",
     icon_missile),
    ("TANKERS HIT NEAR HORMUZ", "#2471a3",
     "Iran's Revolutionary Guard says two oil tankers struck mines near Khasab, Oman, by the Strait of Hormuz. One is a supertanker carrying over 2m barrels. Britain also reported a blast near a tanker west of Dubai.",
     icon_tanker),
    ("GAZA STRIKES KILL NINE", "#b9770e",
     "Israeli air strikes on Gaza killed nine people, including Hamas-appointed deputy education minister Khaled Abu Nada. Strikes continued for a third straight night despite a ceasefire.",
     icon_gaza),
    ("CAIRO TANKER FIRE KILLS 31", "#ca6f1e",
     "A fuel tanker overturned and exploded on Cairo's ring road, killing 31 people and burning 27 vehicles.",
     icon_fire),
    ("PARADE POSTPONED BY STORM", "#1e8449",
     "The Macy's Thanksgiving Day Parade is postponed by a storm \u2014 the first delay in its 100-year history. It moves to Saturday 28 November.",
     icon_parade),
]

def main():
    img = Image.new("RGB", (W, H), "#f4f6f7")
    d = ImageDraw.Draw(img)

    # header panel
    d.rectangle([0, 0, W, 168], fill="#1a252f")
    d.rectangle([0, 168, W, 174], fill="#f1c40f")
    d.text((32, 22), "THE WORLD IN ONE DAY", font=font(True, 58),
           fill="#ffffff")
    d.text((32, 100), "Thursday 26 November 2026",
           font=font(True, 40), fill="#f1c40f")
    d.text((700, 112), "6 TOP STORIES", font=font(True, 26), fill="#ffffff")

    # story grid: 2 cols x 3 rows
    px, py, pw, ph = 16, 190, 488, 252
    gx, gy = 16, 16
    for i, (head, color, body, icon) in enumerate(STORIES):
        x = px + (i % 2) * (pw + gx)
        y = py + (i // 2) * (ph + gy)
        d.rounded_rectangle([x, y, x + pw, y + ph], radius=12, fill="#ffffff")
        d.rounded_rectangle([x, y, x + pw, y + 48], radius=12, fill=color)
        d.rectangle([x, y + 36, x + pw, y + 48], fill=color)
        d.text((x + 14, y + 10), head, font=font(True, 21), fill="#ffffff")
        lines = wrap(d, body, font(False, 19), 330)
        ty = y + 60
        for ln in lines:
            d.text((x + 14, ty), ln, font=font(False, 19), fill="#2c3e50")
            ty += 25
        icon(d, x + 356, y + 96, 110)

    d.text((32, 990), "Sources: news reports, 26 November 2026",
           font=font(False, 16), fill="#7f8c8d")
    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    main()
