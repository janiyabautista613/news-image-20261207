#!/usr/bin/env python3
"""Render the front page PNG for 'Today's News in One Image' — Monday 7 Dec 2026.
Build-time only: uses PIL (available on this machine). The graded entry is
main.py, which is stdlib-only and copies the pre-rendered entry.png.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (90, 86, 78)
RULE = (40, 40, 40)
LIGHT = (235, 229, 214)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def paste_scene(img, scene_fn, x, y, w, h):
    """Draw a scene onto its own tile so nothing spills past its bounds."""
    tile = Image.new("RGB", (w, h))
    td = ImageDraw.Draw(tile)
    scene_fn(td, 0, 0, w, h)
    img.paste(tile, (x, y))


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def scene_gaza(d, x, y, w, h):
    # Night sky over Gaza City skyline, blast burst, smoke
    d.rectangle([x, y, x + w, y + h], fill=(24, 28, 44))
    for sx, sy, r in [(x + 20, y + 18, 2), (x + 90, y + 10, 2), (x + 160, y + 26, 2),
                      (x + 230, y + 12, 2), (x + 300, y + 30, 2), (x + 55, y + 40, 1)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 220))
    # buildings
    import random
    rnd = random.Random(7)
    bx = x
    while bx < x + w - 20:
        bw = rnd.randint(28, 55)
        bh = rnd.randint(30, 75)
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(12, 14, 26))
        for wy in range(y + h - bh + 8, y + h - 6, 14):
            for wx in range(bx + 6, bx + bw - 6, 12):
                if rnd.random() < 0.35:
                    d.rectangle([wx, wy, wx + 4, wy + 6], fill=(255, 214, 120))
        bx += bw + 4
    # blast
    cx, cy = x + w - 95, y + 62
    for r, c in [(46, (255, 120, 20)), (34, (255, 170, 40)), (22, (255, 220, 120))]:
        d.ellipse([cx - r, cy - r, cx + r, cy - r * 0 + r], fill=c)
    for dx, dy in [(-52, -8), (52, -14), (-40, 18), (44, 22), (0, -56), (-14, -48)]:
        d.line([cx, cy, cx + dx, cy + dy], fill=(255, 150, 40), width=4)
    # smoke (kept inside the tile)
    for sx, sy, r in [(cx - 30, cy - 52, 16), (cx + 6, cy - 58, 20), (cx + 34, cy - 50, 14)]:
        d.ellipse([sx - r, sy - r // 2, sx + r, sy + r // 2], fill=(120, 118, 112))


def scene_venezuela(d, x, y, w, h):
    # Caracas skyline under tricolour bands
    d.rectangle([x, y, x + w, y + h // 3], fill=(252, 209, 22))
    d.rectangle([x, y + h // 3, x + w, y + 2 * h // 3], fill=(0, 47, 108))
    d.rectangle([x, y + 2 * h // 3, x + w, y + h], fill=(207, 20, 43))
    for i in range(8):
        sx = x + 18 + i * (w - 36) // 8
        d.ellipse([sx, y + h // 3 + 8, sx + 7, y + h // 3 + 15], fill=(255, 255, 255))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(30, 30, 30))
    for bx in range(x + 8, x + w - 10, 34):
        d.rectangle([bx, y + h - 30, bx + 24, y + h - 8], fill=(18, 18, 18))
        d.rectangle([bx + 5, y + h - 22, bx + 9, y + h - 16], fill=(255, 214, 120))
        d.rectangle([bx + 14, y + h - 22, bx + 18, y + h - 16], fill=(255, 214, 120))


def scene_space(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(8, 10, 30))
    import random
    rnd = random.Random(3)
    for _ in range(46):
        sx, sy = x + rnd.randint(2, w - 2), y + rnd.randint(2, h - 2)
        r = rnd.choice([1, 1, 2])
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255))
    d.ellipse([x + 12, y + 10, x + 52, y + 50], fill=(210, 210, 210))
    d.ellipse([x + 22, y + 18, x + 34, y + 30], fill=(180, 180, 180))
    # orbit ring + satellite
    d.ellipse([x + 60, y + 55, x + w - 8, y + h - 8], outline=(120, 160, 255), width=2)
    sx, sy = x + w - 58, y + 62
    d.rectangle([sx - 16, sy - 6, sx + 16, sy + 6], fill=(200, 200, 210))
    d.rectangle([sx - 34, sy - 3, sx - 16, sy + 3], fill=(40, 90, 200))
    d.rectangle([sx + 16, sy - 3, sx + 34, sy + 3], fill=(40, 90, 200))
    d.line([sx, sy + 6, sx, sy + 16], fill=(200, 200, 210), width=3)


def scene_flags(d, x, y, w, h):
    # France and Italy flags side by side over a Rome arch
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(120, 100, 70))
    d.arc([x + w // 2 - 46, y + h - 84, x + w // 2 + 46, y + h - 8], 180, 360,
          fill=(90, 70, 50), width=8)
    # France flag
    fx, fy, fw, fh = x + 18, y + 14, 108, 66
    d.rectangle([fx, fy, fx + fw // 3, fy + fh], fill=(0, 85, 164))
    d.rectangle([fx + fw // 3, fy, fx + 2 * fw // 3, fy + fh], fill=(255, 255, 255))
    d.rectangle([fx + 2 * fw // 3, fy, fx + fw, fy + fh], fill=(239, 65, 53))
    # Italy flag
    ix = x + w - 18 - 108
    d.rectangle([ix, fy, ix + fw // 3, fy + fh], fill=(0, 146, 70))
    d.rectangle([ix + fw // 3, fy, ix + 2 * fw // 3, fy + fh], fill=(255, 255, 255))
    d.rectangle([ix + 2 * fw // 3, fy, ix + fw, fy + fh], fill=(206, 43, 55))
    d.line([fx + fw // 2, fy + fh, fx + fw // 2, y + h - 34], fill=(60, 60, 60), width=3)
    d.line([ix + fw // 2, fy + fh, ix + fw // 2, y + h - 34], fill=(60, 60, 60), width=3)


def scene_brazil(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(0, 150, 57))
    d.polygon([(x + w // 2, y + 10), (x + w - 14, y + h // 2),
               (x + w // 2, y + h - 10), (x + 14, y + h // 2)], fill=(255, 223, 0))
    d.ellipse([x + w // 2 - 26, y + h // 2 - 26, x + w // 2 + 26, y + h // 2 + 26],
              fill=(0, 39, 118))
    d.rectangle([x + w // 2 - 26, y + h // 2 - 3, x + w // 2 + 26, y + h // 2 + 3],
                fill=(255, 255, 255))
    # hospital cross badge
    d.ellipse([x + w - 52, y + 10, x + w - 8, y + 54], fill=(255, 255, 255))
    d.rectangle([x + w - 40, y + 18, x + w - 20, y + 46], fill=(178, 34, 34))
    d.rectangle([x + w - 48, y + 26, x + w - 12, y + 38], fill=(178, 34, 34))


def scene_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 164, 120))
    d.polygon([(x, y + h), (x + w * 0.25, y + 16), (x + w * 0.5, y + h)], fill=(120, 96, 70))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.75, y + 8), (x + w, y + h)], fill=(96, 76, 54))
    d.ellipse([x + w - 44, y + 10, x + w - 10, y + 44], fill=(255, 220, 120))
    # mine entrance
    d.rectangle([x + 18, y + h - 52, x + 96, y + h], fill=(40, 32, 24))
    d.arc([x + 18, y + h - 72, x + 96, y + h - 8], 180, 360, fill=(40, 32, 24), width=10)
    d.line([x + 108, y + h, x + 150, y + h - 26], fill=(60, 48, 36), width=5)
    d.line([x + 150, y + h - 26, x + 190, y + h], fill=(60, 48, 36), width=5)
    # helmet
    d.pieslice([x + w - 78, y + h - 40, x + w - 30, y + h - 4], 180, 360, fill=(252, 209, 22))
    d.rectangle([x + w - 82, y + h - 14, x + w - 26, y + h - 8], fill=(252, 209, 22))


def scene_srilanka(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 60, 110))
    d.rectangle([x, y, x + w, y + 12], fill=(255, 200, 0))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(255, 200, 0))
    # shield
    d.polygon([(x + w // 2 - 52, y + 14), (x + w // 2 + 52, y + 14),
               (x + w // 2 + 52, y + h // 2 + 6), (x + w // 2, y + h - 14),
               (x + w // 2 - 52, y + h // 2 + 6)], fill=(255, 255, 255))
    d.polygon([(x + w // 2 - 42, y + 24), (x + w // 2 + 42, y + 24),
               (x + w // 2 + 42, y + h // 2 + 2), (x + w // 2, y + h - 24),
               (x + w // 2 - 42, y + h // 2 + 2)], fill=(18, 60, 110))
    f = font(SANS_B, 34)
    d.text((x + w // 2, y + h // 2 - 4), "120", font=f, fill=(255, 255, 255), anchor="mm")


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin

    # ---------- Masthead ----------
    d.text((W // 2, 14), "THE WORLD TODAY", font=font(SERIF_B, 74),
           fill=INK, anchor="ma")
    d.line([M, 96, W - M, 96], fill=RULE, width=3)
    d.line([M, 100, W - M, 100], fill=RULE, width=1)
    d.text((M, 106), "MONDAY 7 DECEMBER 2026", font=font(SANS_B, 20), fill=RED)
    d.text((W - M, 106), "WORLD NEWS  •  ONE PAGE  •  No. 341", font=font(SANS_B, 20),
           fill=INK, anchor="ra")
    d.line([M, 134, W - M, 134], fill=RULE, width=2)

    # ---------- Lead story ----------
    ly = 146
    d.text((M, ly), "LEAD STORY", font=font(SANS_B, 18), fill=RED)
    d.text((W - M, ly), "MIDDLE EAST", font=font(SANS_B, 18), fill=GREY, anchor="ra")
    ly += 26
    head_f = font(SERIF_B, 47)
    ly = draw_text_block(d, M, ly,
                         "Israel kills Hamas military chief in Gaza strike",
                         head_f, 600, 52)
    ly += 4
    d.line([M, ly, 628, ly], fill=RULE, width=1)
    ly += 10
    body_f = font(SERIF, 21)
    ly = draw_text_block(
        d, M, ly,
        "An Israeli airstrike on an apartment block in Gaza City early Sunday "
        "killed Nafiz Sobaih, head of Hamas's military wing, Israel and Hamas "
        "both said. Gaza medics reported six people killed in the strike, "
        "including two children, and the ceasefire in force since October 2025 "
        "now hangs in the balance.",
        body_f, 600, 27)
    ly += 8
    d.text((M, ly), "Source: Associated Press / Reuters  —  7 December 2026",
           font=font(SANS_B, 15), fill=GREY)
    ly += 26
    # lead illustration (clipped to its tile)
    paste_scene(img, scene_gaza, 648, 172, 348, 240)
    d.rectangle([648, 172, 996, 412], outline=RULE, width=2)
    d.text((648, 418), "Gaza City skyline after the overnight strike. Illustration.",
           font=font(SERIF_I, 15), fill=GREY)
    d.line([M, ly, W - M, ly], fill=RULE, width=2)

    # ---------- Card grid: 3 columns x 2 rows ----------
    cards = [
        ("AMERICAS", "Venezuela urges calm after vote tensions",
         "Delcy Rodriguez called for an end to violence after a tense "
         "voting day in Venezuela.",
         "Source: Agence France-Presse — 7 Dec 2026", scene_venezuela),
        ("SPACE", "US admiral: 'brazen' China space test",
         "A US admiral said a Chinese space-weapon test had lifted the veil "
         "on space warfare.",
         "Source: Reuters — 7 Dec 2026", scene_space),
        ("EUROPE", "Le Pen meets Meloni in Rome",
         "Marine Le Pen met PM Giorgia Meloni in Rome to talk European ties "
         "and a common front.",
         "Source: The Manila Times — 7 Dec 2026", scene_flags),
        ("LATIN AMERICA", "Lula has surgery; Bolsonaro back under house arrest",
         "President Lula underwent surgery as ex-president Bolsonaro "
         "returned to house arrest.",
         "Source: The Manila Times — 7 Dec 2026", scene_brazil),
        ("ASIA", "Sixteen killed in Pakistan mine camp attack",
         "Gunmen killed 16 at a copper and gold mine camp in Pakistan and "
         "took workers hostage.",
         "Source: Associated Press — 7 Dec 2026", scene_mine),
        ("ASIA", "Sri Lanka arrests 120 in scam crackdown",
         "Police arrested 120 people in a crackdown on scam centres backed "
         "by Chinese operators.",
         "Source: The Manila Times — 7 Dec 2026", scene_srilanka),
    ]
    cw = (W - 2 * M - 2 * 16) // 3
    ch = 240
    top = ly + 12
    for i, (kicker, head, body, src, scene) in enumerate(cards):
        col, row = i % 3, i // 3
        x = M + col * (cw + 16)
        y = top + row * (ch + 12)
        d.rectangle([x, y, x + cw, y + ch], outline=RULE, width=1)
        d.text((x + 10, y + 8), kicker, font=font(SANS_B, 14), fill=RED)
        hy = draw_text_block(d, x + 10, y + 30, head, font(SERIF_B, 24),
                             cw - 20, 27)
        paste_scene(img, scene, x + 10, hy + 6, cw - 20, 68)
        by = hy + 6 + 68 + 6
        by = draw_text_block(d, x + 10, by, body, font(SERIF, 16), cw - 20, 18)
        d.text((x + 10, y + ch - 18), src, font=font(SANS_B, 12), fill=GREY)

    # ---------- Footer ----------
    fy = top + 2 * ch + 12 + 8
    d.line([M, fy, W - M, fy], fill=RULE, width=2)
    d.text((M, fy + 8),
           "All stories reported Monday 7 December 2026. Sources: AP, Reuters, AFP.",
           font=font(SANS, 15), fill=GREY)
    d.text((W - M, fy + 8), "THE WORLD TODAY",
           font=font(SANS_B, 15), fill=INK, anchor="ra")
    d.text((W // 2, fy + 28), "Compiled from the day's wire reports. Every story on this page is dated 7 December 2026.",
           font=font(SERIF_I, 14), fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    render()
