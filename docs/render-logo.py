#!/usr/bin/env python3
# Render logo-512.png and social-preview.png (1280x640) for deid-publish-kit.
# Pure Pillow drawing — mirrors docs/assets/logo.svg (prose lines + redaction bar + verdict seal).
# Usage: run inside docs/:  python render-logo.py   (outputs into assets/)
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets") + os.sep

BG = (16, 22, 35)
GLOW = (29, 42, 69)
GOLD = (232, 184, 75)
GOLD_HI = (240, 199, 94)
BAR = (4, 7, 13)
SEAL_EDGE = (47, 163, 107)
SEAL_BG = (23, 52, 37)
CHECK = (67, 193, 126)
TXT = (238, 242, 250)
SUB = (143, 163, 200)


def font(size, bold=True):
    for name in (["segoeuib.ttf", "arialbd.ttf"] if bold else ["segoeui.ttf", "arial.ttf"]):
        try:
            return ImageFont.truetype("C:/Windows/Fonts/" + name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def glow_bg(img, center, radius):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx, cy = center
    steps = 48
    for i in range(steps, 0, -1):
        r = radius * i / steps
        a = int(255 * (1 - i / steps) * 0.85)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GLOW + (a,))
    img.alpha_composite(layer)


def draw_mark(img, ox, oy, s):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([ox, oy, ox + s, oy + s], radius=int(s * 0.19), fill=BG + (255,), outline=(38, 51, 79), width=max(2, s // 170))
    glow_bg(img, (ox + s * 0.5, oy + s * 0.36), s * 0.62)

    lw = max(4, s // 36)
    for i, y in enumerate((0.29, 0.41, 0.53)):
        x1 = ox + s * 0.25
        x2 = ox + s * (0.70 if i != 1 else 0.62)
        gd = ImageDraw.Draw(img)
        # gold line with soft two-tone
        gd.line([(x1, oy + s * y), (x2, oy + s * y)], fill=GOLD + (255,), width=lw)

    # redaction bar over the middle line tail
    bx1, by1, bx2, by2 = ox + s * 0.42, oy + s * 0.372, ox + s * 0.69, oy + s * 0.448
    d.rounded_rectangle([bx1, by1, bx2, by2], radius=int(s * 0.016), fill=BAR + (255,), outline=CHECK + (255,), width=max(3, s // 100))

    # verdict seal
    scx, scy, sr = ox + s * 0.5, oy + s * 0.73, s * 0.09
    d.ellipse([scx - sr, scy - sr, scx + sr, scy + sr], fill=SEAL_BG + (255,), outline=SEAL_EDGE + (255,), width=max(4, s // 64))
    d.line([(scx - sr * 0.42, scy + 0), (scx - sr * 0.12, scy + sr * 0.34)], fill=CHECK + (255,), width=max(5, s // 52))
    d.line([(scx - sr * 0.12, scy + sr * 0.34), (scx + sr * 0.48, scy - sr * 0.36)], fill=CHECK + (255,), width=max(5, s // 52))


def main():
    img = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    draw_mark(img, 0, 0, 512)
    img.save(OUT + "logo-512.png")

    sp = Image.new("RGBA", (1280, 640), BG + (255,))
    glow_bg(sp, (640, 240), 620)
    d = ImageDraw.Draw(sp)
    d.rounded_rectangle([8, 8, 1272, 632], radius=28, outline=(38, 51, 79), width=3)

    draw_mark(sp, 66, 132, 376)

    d.text((510, 176), "deid-publish-kit", font=font(80), fill=TXT + (255,))
    d.text((514, 286), "Publish real incident prose without leaking it:", font=font(30), fill=SUB + (255,))
    d.text((514, 330), "De-identification gate, derived variants,", font=font(30), fill=SUB + (255,))
    d.text((514, 374), "mechanically recomputed numbers.", font=font(30), fill=SUB + (255,))
    d.text((514, 444), "Rules are public; the name list never is.", font=font(28, bold=False), fill=(180, 195, 220) + (255,))

    d.text((514, 524), "ProofDeck · Agent-Evals · Fleet-Discipline · deid-publish-kit", font=font(25), fill=GOLD + (255,))
    sp.convert("RGB").save(OUT + "social-preview.png", "PNG")
    print("OK: assets written")


if __name__ == "__main__":
    main()
