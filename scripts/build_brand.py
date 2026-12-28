#!/usr/bin/env python3
"""Compose web-optimised cinematic banners from the hero illustration.

The source art is an artistic illustration, not a photograph of a device
or a laboratory result. Typography is baked in so GitHub can render it.
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "assets" / "brand" / "hero-art.jpg"
OUT = ROOT / "assets" / "brand"
FONT_DIR = ROOT / "showcase" / "fonts"

CYAN = (62, 232, 255, 255)
VIOLET = (186, 140, 255, 255)
ICE = (236, 244, 255, 255)
AMBER = (255, 186, 92, 255)
MUTED = (168, 190, 220, 255)


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / name), size)


def load_art() -> Image.Image:
    art = Image.open(SRC).convert("RGB")
    art = ImageEnhance.Contrast(art).enhance(1.06)
    art = ImageEnhance.Color(art).enhance(1.08)
    return art


def vertical_scrim(size, top=210, bottom=150, top_a=200, bot_a=170) -> Image.Image:
    w, h = size
    overlay = Image.new("RGBA", size, (0, 0, 0, 0))
    px = overlay.load()
    for y in range(h):
        a = 0
        if y < top:
            t = 1 - (y / top)
            a = int(top_a * (t ** 0.65))
        elif y > h - bottom:
            t = (y - (h - bottom)) / bottom
            a = int(bot_a * (t ** 0.7))
        if a:
            for x in range(w):
                px[x, y] = (2, 4, 12, a)
    return overlay


def hud_corners(draw: ImageDraw.ImageDraw, box, color, length=28, width=2):
    x0, y0, x1, y1 = box
    segs = [
        [(x0, y0 + length), (x0, y0), (x0 + length, y0)],
        [(x1 - length, y0), (x1, y0), (x1, y0 + length)],
        [(x0, y1 - length), (x0, y1), (x0 + length, y1)],
        [(x1 - length, y1), (x1, y1), (x1, y1 - length)],
    ]
    for pts in segs:
        draw.line(pts, fill=color, width=width)


def glow_text(base: Image.Image, xy, text, font_, fill, glow, radius=10, anchor="mm"):
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.text(xy, text, font=font_, fill=glow, anchor=anchor)
    blurred = layer.filter(ImageFilter.GaussianBlur(radius))
    base.alpha_composite(blurred)
    d2 = ImageDraw.Draw(base)
    d2.text(xy, text, font=font_, fill=fill, anchor=anchor)


def hairline(draw, y, w, color):
    draw.line([(int(w * 0.18), y), (int(w * 0.82), y)], fill=color, width=1)


def compose_desktop(art: Image.Image, theme: str) -> Image.Image:
    w, h = 1600, 900
    canvas_bg = (246, 248, 250) if theme == "light" else (4, 6, 13)
    frame = 18 if theme == "light" else 0
    canvas = Image.new("RGB", (w, h), canvas_bg)
    inner_w, inner_h = w - 2 * frame, h - 2 * frame
    plate = art.resize((inner_w, inner_h), Image.Resampling.LANCZOS).convert("RGBA")
    plate.alpha_composite(vertical_scrim((inner_w, inner_h), top=300, bottom=190, top_a=230, bot_a=185))
    # Keep the title readable where the ring hardware is brightest.
    title_plate = Image.new("RGBA", (inner_w, inner_h), (0, 0, 0, 0))
    td = ImageDraw.Draw(title_plate)
    td.rounded_rectangle((inner_w * 0.16, 48, inner_w * 0.84, 292), radius=8, fill=(2, 4, 12, 118))
    plate.alpha_composite(title_plate.filter(ImageFilter.GaussianBlur(10)))
    draw = ImageDraw.Draw(plate)
    hud_corners(draw, (28, 24, inner_w - 28, inner_h - 24), (62, 232, 255, 170), 36, 2)
    hud_corners(draw, (36, 32, inner_w - 36, inner_h - 32), (186, 140, 255, 90), 18, 1)

    cx = inner_w // 2
    glow_text(plate, (cx, 58), "ARTISTIC ILLUSTRATION  ·  NOT A DEVICE OR RESULT", font("Rajdhani-Bold.ttf", 22),
              (196, 220, 240, 255), (168, 190, 220, 70), 4)
    glow_text(plate, (cx, 96), "SPECULATIVE THOUGHT EXPERIMENT", font("Rajdhani-SemiBold.ttf", 28),
              CYAN, (62, 232, 255, 90), 8)
    glow_text(plate, (cx, 158), "COHERENCE-TELEPHONE", font("Orbitron-ExtraBold.ttf", 64),
              ICE, (62, 232, 255, 110), 14)
    hairline(draw, 214, inner_w, (62, 232, 255, 140))
    glow_text(plate, (cx, 252), "How E.T. Learned to phone home", font("Rajdhani-Medium.ttf", 40),
              AMBER, (255, 186, 92, 70), 8)

    chips = [
        ("NO EVIDENCE YET", CYAN),
        ("HONEST SIMULATION", AMBER),
        ("CAN FAIL", VIOLET),
    ]
    chip_font = font("Rajdhani-Bold.ttf", 22)
    gap = 18
    widths = []
    for label, _ in chips:
        bbox = chip_font.getbbox(label)
        widths.append(bbox[2] - bbox[0] + 36)
    total = sum(widths) + gap * (len(chips) - 1)
    x = (inner_w - total) // 2
    y = inner_h - 78
    for (label, color), cw in zip(chips, widths):
        draw.rounded_rectangle((x, y, x + cw, y + 40), radius=4, outline=color, width=2,
                               fill=(6, 10, 22, 180))
        draw.text((x + cw / 2, y + 20), label, font=chip_font, fill=ICE, anchor="mm")
        x += cw + gap

    canvas.paste(plate.convert("RGB"), (frame, frame))
    if theme == "light":
        d = ImageDraw.Draw(canvas)
        d.rectangle((0, 0, w - 1, h - 1), outline=(180, 196, 214), width=2)
        d.rectangle((frame - 1, frame - 1, w - frame, h - frame), outline=(62, 180, 210), width=1)
    return canvas


def compose_mobile(art: Image.Image, theme: str) -> Image.Image:
    w, h = 780, 1040
    bg = (246, 248, 250) if theme == "light" else (4, 6, 13)
    canvas = Image.new("RGB", (w, h), bg)
    art_h = 520
    plate = art.resize((w, art_h), Image.Resampling.LANCZOS).convert("RGBA")
    fade = Image.new("RGBA", (w, art_h), (0, 0, 0, 0))
    px = fade.load()
    for y in range(art_h):
        a = 0
        if y > art_h - 90:
            a = int(230 * ((y - (art_h - 90)) / 90) ** 0.8)
        if a:
            for x in range(w):
                px[x, y] = (4, 6, 13, a)
    plate.alpha_composite(fade)
    canvas.paste(plate.convert("RGB"), (0, 0))

    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    draw.rectangle((0, art_h - 8, w, h), fill=(4, 6, 13, 255))
    hud_corners(draw, (18, 16, w - 18, h - 16), (62, 232, 255, 160), 28, 2)
    canvas_rgba = canvas.convert("RGBA")
    canvas_rgba.alpha_composite(overlay)

    cx = w // 2
    glow_text(canvas_rgba, (cx, 556), "ARTISTIC ILLUSTRATION · NOT A DEVICE OR RESULT",
              font("Rajdhani-Bold.ttf", 22), (196, 220, 240, 255), (168, 190, 220, 50), 3)
    glow_text(canvas_rgba, (cx, 594), "SPECULATIVE THOUGHT EXPERIMENT",
              font("Rajdhani-SemiBold.ttf", 26), CYAN, (62, 232, 255, 90), 6)
    glow_text(canvas_rgba, (cx, 652), "COHERENCE-", font("Orbitron-ExtraBold.ttf", 58),
              ICE, (62, 232, 255, 110), 12)
    glow_text(canvas_rgba, (cx, 722), "TELEPHONE", font("Orbitron-ExtraBold.ttf", 58),
              ICE, (62, 232, 255, 110), 12)
    d = ImageDraw.Draw(canvas_rgba)
    d.line([(120, 766), (w - 120, 766)], fill=(62, 232, 255, 150), width=2)
    glow_text(canvas_rgba, (cx, 814), "How E.T. Learned to phone home",
              font("Rajdhani-Medium.ttf", 34), AMBER, (255, 186, 92, 70), 6)

    chips = [("NO EVIDENCE YET", CYAN), ("HONEST SIMULATION", AMBER), ("CAN FAIL", VIOLET)]
    chip_font = font("Rajdhani-Bold.ttf", 22)
    y = 868
    for label, color in chips:
        bbox = chip_font.getbbox(label)
        cw = bbox[2] - bbox[0] + 40
        x = (w - cw) // 2
        d.rounded_rectangle((x, y, x + cw, y + 42), radius=4, outline=color, width=2,
                            fill=(8, 12, 24, 220))
        d.text((w / 2, y + 21), label, font=chip_font, fill=ICE, anchor="mm")
        y += 52

    out = canvas_rgba.convert("RGB")
    if theme == "light":
        framed = Image.new("RGB", (w + 24, h + 24), (246, 248, 250))
        framed.paste(out, (12, 12))
        fd = ImageDraw.Draw(framed)
        fd.rectangle((0, 0, w + 23, h + 23), outline=(180, 196, 214), width=2)
        return framed
    return out


def save_jpeg(im: Image.Image, path: Path, quality=84):
    im.convert("RGB").save(path, "JPEG", quality=quality, optimize=True, progressive=True)
    print(f"wrote {path.relative_to(ROOT)} ({path.stat().st_size // 1024} KB)")


def doc_strip(theme: str, mobile: bool = False) -> Image.Image:
    w, h = (780, 168) if mobile else (1400, 110)
    if theme == "light":
        im = Image.new("RGB", (w, h), (246, 248, 250))
        ink = (12, 28, 48)
        accent = (0, 140, 180)
        mute = (70, 90, 120)
    else:
        im = Image.new("RGB", (w, h), (4, 6, 13))
        ink = (236, 244, 255)
        accent = (62, 232, 255)
        mute = (142, 164, 200)
    rgba = im.convert("RGBA")
    d = ImageDraw.Draw(rgba)
    d.rectangle((0, h - 4, w, h), fill=accent + (255,))
    d.rectangle((0, 0, 8, h), fill=(186, 140, 255, 255))
    title_size = 34 if mobile else 28
    sub_size = 24 if mobile else 22
    if mobile:
        d.text((28, 58), "COHERENCE-TELEPHONE", font=font("Orbitron-Bold.ttf", title_size), fill=ink, anchor="lm")
        d.text((28, 112), "SPECULATIVE  ·  HONEST SIMULATION  ·  CAN FAIL",
               font=font("Rajdhani-SemiBold.ttf", sub_size), fill=mute, anchor="lm")
    else:
        d.text((28, h / 2), "COHERENCE-TELEPHONE", font=font("Orbitron-Bold.ttf", title_size), fill=ink, anchor="lm")
        d.text((w - 28, h / 2), "SPECULATIVE  ·  HONEST SIMULATION  ·  CAN FAIL",
               font=font("Rajdhani-SemiBold.ttf", sub_size), fill=mute, anchor="rm")
    return rgba.convert("RGB")


def rule(theme: str) -> Image.Image:
    w, h = 1400, 18
    bg = (246, 248, 250) if theme == "light" else (13, 17, 23)
    im = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(im)
    mid = h // 2
    d.line([(0, mid), (w, mid)], fill=(62, 180, 210) if theme == "light" else (40, 70, 110), width=1)
    d.polygon([(w // 2 - 8, mid), (w // 2, mid - 6), (w // 2 + 8, mid), (w // 2, mid + 6)],
              fill=(0, 150, 190) if theme == "light" else (62, 232, 255))
    return im


def main():
    if not SRC.exists():
        raise SystemExit(f"missing source art: {SRC}")
    OUT.mkdir(parents=True, exist_ok=True)
    art = load_art()
    save_jpeg(art, OUT / "hero-art-web.jpg", quality=82)
    art.save(OUT / "hero-art.webp", "WEBP", quality=80, method=6)
    print(f"wrote assets/brand/hero-art.webp ({(OUT / 'hero-art.webp').stat().st_size // 1024} KB)")

    save_jpeg(compose_desktop(art, "dark"), OUT / "banner-dark.jpg", 86)
    save_jpeg(compose_desktop(art, "light"), OUT / "banner-light.jpg", 86)
    save_jpeg(compose_mobile(art, "dark"), OUT / "banner-mobile-dark.jpg", 86)
    save_jpeg(compose_mobile(art, "light"), OUT / "banner-mobile-light.jpg", 86)
    save_jpeg(doc_strip("dark"), OUT / "doc-strip-dark.jpg", 88)
    save_jpeg(doc_strip("light"), OUT / "doc-strip-light.jpg", 88)
    save_jpeg(doc_strip("dark", mobile=True), OUT / "doc-strip-mobile-dark.jpg", 88)
    save_jpeg(doc_strip("light", mobile=True), OUT / "doc-strip-mobile-light.jpg", 88)
    save_jpeg(rule("dark"), OUT / "rule-dark.jpg", 90)
    save_jpeg(rule("light"), OUT / "rule-light.jpg", 90)


if __name__ == "__main__":
    main()
