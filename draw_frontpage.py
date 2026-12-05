#!/usr/bin/env python3
"""Draw the front page for news-image-20261205 (make.fun).

One 1024x1024 newspaper front page summing up Saturday 5 December 2026:
Hormuz tankers, Papua unrest, the Sarov fire, Kyiv strikes, Duterte's
impeachment trial, and the RBI / DeepSeek market news, plus a briefs ticker.
Pure Pillow drawing, deterministic: same input, same PNG bytes.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

PAPER = (248, 244, 232)
INK = (20, 20, 20)
RED = (179, 32, 44)
BLUE = (29, 78, 137)
SEA = (38, 90, 130)
SEA_DARK = (22, 62, 96)
GREY = (90, 86, 76)
RULE = (60, 56, 48)

W, H = 1024, 1024


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_MAST = font("DejaVuSerif-Bold.ttf", 62)
F_DATE = font("DejaVuSans-Bold.ttf", 21)
F_KICK = font("DejaVuSans-Bold.ttf", 17)
F_H1 = font("DejaVuSerif-Bold.ttf", 46)
F_H2 = font("DejaVuSerif-Bold.ttf", 27)
F_H3 = font("DejaVuSerif-Bold.ttf", 24)
F_BODY = font("DejaVuSerif.ttf", 19)
F_TICK = font("DejaVuSans-Bold.ttf", 18)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, fill=INK, leading=None):
    lines = wrap(draw, text, fnt, width)
    step = leading or int(fnt.size * 1.32)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def headline(draw, x, y, text, fnt, width, fill=INK):
    return para(draw, x, y, text, fnt, width, fill=fill)


def sea_scene(draw, x, y, w, h):
    """Strait of Hormuz: three tankers on a blue sea, mine markers."""
    draw.rectangle([x, y, x + w, y + h], fill=SEA)
    draw.rectangle([x, y, x + w, y + int(h * 0.42)], fill=(196, 222, 235))
    sun_x, sun_y = x + w - 52, y + 34
    draw.ellipse([sun_x - 26, sun_y - 26, sun_x + 26, sun_y + 26],
                 fill=(240, 190, 80))
    for i, tx in enumerate((x + 18, x + w // 2 - 60, x + w - 150)):
        ty = y + int(h * 0.52) + (i % 2) * 12
        hull_w, hull_h = 118, 34
        draw.polygon([(tx, ty), (tx + hull_w, ty), (tx + hull_w - 12, ty + hull_h),
                      (tx + 8, ty + hull_h)], fill=(30, 30, 34))
        draw.rectangle([tx + 22, ty - 26, tx + 46, ty], fill=(30, 30, 34))
        draw.rectangle([tx + 62, ty - 18, tx + 78, ty], fill=(30, 30, 34))
        draw.rectangle([tx, ty - 4, tx + hull_w, ty + 2], fill=RED)
        for wx in range(tx + 12, tx + hull_w - 14, 18):
            draw.rectangle([wx, ty + 8, wx + 8, ty + 16], fill=(220, 220, 210))
    for mx, my in ((x + w - 40, y + h - 26), (x + 96, y + h - 18)):
        draw.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(20, 20, 20))
        for dx, dy in ((-9, 0), (9, 0), (0, -9), (0, 9)):
            draw.line([mx, my, mx + dx, my + dy], fill=(20, 20, 20), width=2)
    for wy in (y + int(h * 0.78), y + int(h * 0.88)):
        for wx in range(x + 10, x + w - 10, 46):
            draw.arc([wx, wy, wx + 34, wy + 12], 180, 360, fill=(255, 255, 255), width=2)


def flame_scene(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(52, 48, 44))
    for i, (fx, fh, col) in enumerate(((14, 52, (232, 120, 30)), (44, 74, (240, 170, 40)),
                                       (78, 58, (232, 120, 30)), (108, 40, (200, 80, 20)))):
        draw.polygon([(x + fx, y + h - 8), (x + fx + 12, y + h - 8 - fh),
                      (x + fx + 24, y + h - 8)], fill=col)
    draw.rectangle([x, y + h - 8, x + w, y + h], fill=(30, 28, 26))


def skyline_scene(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(58, 66, 84))
    for i, (bx, bw, bh) in enumerate(((8, 34, 70), (48, 26, 96), (80, 40, 58),
                                      (126, 30, 88), (162, 36, 64))):
        draw.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(24, 26, 34))
        for wy in range(y + h - bh + 8, y + h - 6, 16):
            for wx in range(x + bx + 5, x + bx + bw - 6, 12):
                draw.rectangle([wx, wy, wx + 5, wy + 7], fill=(240, 200, 90))
    draw.line([x + 20, y + 18, x + w - 30, y + 44], fill=(240, 200, 90), width=3)
    draw.ellipse([x + w - 34, y + 40, x + w - 26, y + 48], fill=(240, 200, 90))


def map_scene(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(214, 228, 205))
    draw.polygon([(x + 20, y + 26), (x + 96, y + 12), (x + 150, y + 44),
                  (x + 118, y + h - 18), (x + 40, y + h - 26), (x + 12, y + 62)],
                 fill=(150, 186, 130))
    draw.ellipse([x + 88, y + 8, x + 112, y + 32], fill=RED)
    draw.polygon([(x + 100, y + 32), (x + 94, y + 50), (x + 106, y + 50)], fill=RED)
    draw.text((x + 118, y + 12), "62", font=font("DejaVuSans-Bold.ttf", 26), fill=RED)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36

    # Masthead
    title = "THE WORLD IN ONE PAGE"
    tw = d.textlength(title, font=F_MAST)
    d.text(((W - tw) / 2, 26), title, font=F_MAST, fill=INK)
    d.line([mx, 104, W - mx, 104], fill=RULE, width=3)
    d.line([mx, 110, W - mx, 110], fill=RULE, width=1)
    dateline = "SATURDAY, 5 DECEMBER 2026  •  ONE DAY'S WORLD NEWS"
    dw = d.textlength(dateline, font=F_DATE)
    d.text(((W - dw) / 2, 122), dateline, font=F_DATE, fill=RED)

    # Lead story: Hormuz
    ly = 162
    d.text((mx, ly), "STRAIT OF HORMUZ  •  LEAD", font=F_KICK, fill=RED)
    y = headline(d, mx, ly + 28, "Three tankers hit by mines in the Strait of Hormuz",
                 F_H1, 560)
    y = para(d, mx, y + 8,
             "Iran says three tankers struck mines in the vital oil waterway, "
             "the passage for a fifth of the world's seaborne crude. Details "
             "were still emerging.", F_BODY, 560)
    sea_scene(d, 628, ly + 6, 360, 250)
    d.line([mx, 452, W - mx, 452], fill=RULE, width=2)

    # Middle row: three stories
    cols = [
        ("INDONESIA  •  PAPUA", "Papua unrest death toll rises to 62",
         "At least 62 people killed in unrest in Papua, police report.",
         "map"),
        ("RUSSIA  •  SAROV", "Five dead in fire at nuclear research centre",
         "Emergency at the Sarov institute kills five; no radiation risk.",
         "flame"),
        ("UKRAINE  •  KYIV", "Russian strikes kill 25 in Kyiv",
         "The German embassy is damaged; Berlin pledges more missiles, "
         "fast.", "skyline"),
    ]
    col_w, gap = 300, 24
    cy = 470
    for i, (kick, head, body, scene) in enumerate(cols):
        cx = mx + i * (col_w + gap)
        d.text((cx, cy), kick, font=F_KICK, fill=RED)
        y = headline(d, cx, cy + 26, head, F_H2, col_w)
        y = para(d, cx, y + 6, body, F_BODY, col_w)
        sy = cy + 216
        if scene == "map":
            map_scene(d, cx, sy, col_w, 54)
        elif scene == "flame":
            flame_scene(d, cx, sy, col_w, 54)
        else:
            skyline_scene(d, cx, sy, col_w, 54)
        if i < 2:
            d.line([cx + col_w + 12, cy, cx + col_w + 12, cy + 260],
                   fill=(200, 194, 178), width=1)
    d.line([mx, 748, W - mx, 748], fill=RULE, width=2)

    # Bottom row: two stories
    by = 766
    d.text((mx, by), "PHILIPPINES  •  MANILA", font=F_KICK, fill=RED)
    y = headline(d, mx, by + 26, "Duterte takes the stand at impeachment trial",
                 F_H3, 460)
    para(d, mx, y + 6,
         "Vice-President Sara Duterte testifies over unexplained wealth "
         "charges, calling the case persecution.", F_BODY, 460)
    bx = 540
    d.text((bx, by), "MARKETS  •  INDIA & AI", font=F_KICK, fill=RED)
    y = headline(d, bx, by + 26, "RBI lifts rate to 6% as DeepSeek curbs open models",
                 F_H3, 448)
    para(d, bx, y + 6,
         "India tightens to tame inflation. China limits open-source AI "
         "models as global risk fears grow.", F_BODY, 448)

    # Ticker of briefs
    ty = 936
    d.rectangle([mx, ty, W - mx, ty + 56], fill=INK)
    ticker = ("ITALY STRIKE HALTS TRANSIT  •  BOLTON JAILED 6 MONTHS  •  "
              "BRAZIL WEIGHS CUTTING BOLSONARO TERM  •  CUBA PROTESTS JET OVER "
              "HAVANA  •  GUKESH DRAWS GAME 7")
    lines = wrap(d, ticker, F_TICK, W - 2 * mx - 24)
    yy = ty + 8
    for line in lines:
        d.text((mx + 12, yy), line, font=F_TICK, fill=(248, 244, 232))
        yy += 22

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()
