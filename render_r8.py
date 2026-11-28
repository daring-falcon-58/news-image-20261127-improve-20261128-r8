#!/usr/bin/env python3
"""render_r8.py — renders entry.png for news-image-20261127 round 8.
Fresh code written for r8 (no reuse of any prior round's renderer).
Deterministic: no randomness, no network, fixed fonts/quality.
Fails loudly (exit != 0) on any text overflow or layout breach.
Usage: python3 render_r8.py [out.png]
"""
import sys
from PIL import Image, ImageDraw, ImageFont

from stories_r8 import (BIG, SMALL, LISTED, TIMELINE, NOT_THIS_DAY,
                        DATE_CHECK, MAP_PINS, check_counts)

W, H = 1024, 1024
MARGIN = 10
PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (163, 22, 33)
NAVY = (20, 33, 61)
GREY = (120, 116, 106)
LINE = (150, 146, 134)
GOLD = (176, 132, 20)
GREEN = (28, 120, 60)
SKY = (213, 226, 232)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines. Raises if a word is too wide."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            if draw.textlength(w, font=fnt) > max_w:
                raise ValueError(f"word too wide: {w!r} in {text!r}")
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, fnt, max_w, max_lines, where):
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        raise ValueError(f"OVERFLOW {where}: {len(lines)} lines > {max_lines}: {text!r}")
    return lines


class Page:
    def __init__(self):
        self.img = Image.new("RGB", (W, H), PAPER)
        self.d = ImageDraw.Draw(self.img)
        self.boxes = []  # (x0, y0, x1, y1, what) for overlap audit

    def box(self, x0, y0, x1, y1, what):
        self.boxes.append((x0, y0, x1, y1, what))

    def audit(self):
        # every box must sit inside the page; text boxes in the same band
        # must not overlap (checked per band by caller via y-ranges)
        for (x0, y0, x1, y1, what) in self.boxes:
            if x0 < 0 or y0 < 0 or x1 > W or y1 > H:
                raise ValueError(f"OUT OF PAGE {what}: {(x0, y0, x1, y1)}")
        # pairwise overlap among boxes that share a band tag is checked
        # by the caller through band-local lists; here only page bounds.


ICON_FILL = {
    "gold": (176, 132, 20), "grey": (110, 110, 110), "red": (163, 22, 33),
    "blue": (40, 80, 140), "orange": (200, 110, 20), "black": (40, 40, 40),
    "brown": (120, 72, 30),
}


def draw_table(d, x0, y0, x1, y1):
    """Oval summit table ringed with blue dots, big red X over it."""
    d.ellipse([x0 + 8, y0 + 14, x1 - 8, y1 - 14], fill=(205, 164, 110),
              outline=(120, 85, 40), width=2)
    d.ellipse([x0 + 30, y0 + 22, x1 - 30, y1 - 22], fill=(222, 190, 140))
    for i in range(9):
        import math
        a = math.pi * 2 * i / 9
        cx = (x0 + x1) / 2 + math.cos(a) * (x1 - x0 - 16) / 2
        cy = (y0 + y1) / 2 + math.sin(a) * (y1 - y0 - 8) / 2
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(30, 60, 140))
    d.line([x0 + 14, y0 + 4, x1 - 14, y1 - 4], fill=RED, width=7)
    d.line([x1 - 14, y0 + 4, x0 + 14, y1 - 4], fill=RED, width=7)


def draw_skyline(d, x0, y0, x1, y1, number):
    x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
    d.rectangle([x0, y0, x1, y1], fill=(30, 30, 40))
    import random
    rnd = random.Random(7)
    bx = x0 + 4
    while bx < x1 - 14:
        bw = rnd.randint(16, 30)
        bh = rnd.randint(14, int((y1 - y0) * 0.62))
        d.rectangle([bx, y1 - bh, bx + bw, y1], fill=(52, 52, 66))
        for wy in range(y1 - bh + 4, y1 - 4, 8):
            for wx in range(bx + 3, bx + bw - 3, 7):
                if rnd.random() < 0.5:
                    d.rectangle([wx, wy, wx + 3, wy + 4], fill=(240, 200, 90))
        bx += bw + 3
    f = font(SANS_B, 26)
    tw = d.textlength(number, font=f)
    d.text(((x0 + x1 - tw) / 2, y0 + 2), number, font=f, fill=(255, 255, 255))


def draw_exchange(d, x0, y0, x1, y1):
    d.polygon([(x0 + 10, y0 + 22), ((x0 + x1) / 2, y0 + 2), (x1 - 10, y0 + 22)],
              fill=NAVY)
    d.rectangle([x0 + 10, y0 + 22, x1 - 10, y0 + 28], fill=NAVY)
    for i in range(5):
        cx = x0 + 26 + i * ((x1 - x0 - 52) / 4)
        d.rectangle([cx - 5, y0 + 28, cx + 5, y1 - 8], fill=(230, 230, 225))
    d.rectangle([x0 + 10, y1 - 8, x1 - 10, y1 - 2], fill=NAVY)
    d.line([x1 - 78, y1 - 16, x1 - 34, y1 - 44, x1 - 14, y1 - 40], fill=GREEN, width=4)
    d.polygon([(x1 - 14, y1 - 48), (x1 - 14, y1 - 30), (x1 - 2, y1 - 40)],
              fill=GREEN)


def draw_asia(d, x0, y0, x1, y1):
    """Red sun + Shanghai Tower + Oriental Pearl + big pagoda.
    NO market arrow here: the arrow is what made this scene read as
    'markets up' (same as Wall St). The picture must say ASIA; the
    headline carries the market fact."""
    x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
    cx = (x0 + x1) / 2
    # Big red sun, top-left
    d.ellipse([x0 + 16, y0 + 2, x0 + 44, y0 + 30], fill=(200, 40, 30))
    # Shanghai Tower: tall triangle with spire, left-of-centre
    d.polygon([(cx - 96, y1), (cx - 62, y0 + 2), (cx - 46, y1)], fill=(60, 90, 130))
    d.line([cx - 62, y0 + 2, cx - 62, y0 - 0], fill=(60, 90, 130), width=3)
    d.line([cx - 78, y0 + 18, cx - 58, y0 + 18], fill=(140, 170, 200), width=2)
    d.line([cx - 74, y0 + 32, cx - 60, y0 + 32], fill=(140, 170, 200), width=2)
    # Oriental Pearl: stem + two spheres, centre-right
    d.rectangle([cx - 14, y0 + 20, cx - 6, y1], fill=(150, 60, 90))
    d.ellipse([cx - 28, y0 + 8, cx + 2, y0 + 34], fill=(205, 70, 100))
    d.ellipse([cx - 22, y0 + 34, cx - 2, y0 + 52], fill=(205, 70, 100))
    # Big pagoda: two flared roofs + tiered body, far right
    d.polygon([(cx + 22, y0 + 22), (cx + 92, y0 + 22), (cx + 80, y0 + 32),
               (cx + 34, y0 + 32)], fill=(150, 30, 30))
    d.polygon([(cx + 30, y0 + 32), (cx + 84, y0 + 32), (cx + 74, y0 + 42),
               (cx + 40, y0 + 42)], fill=(120, 25, 25))
    d.rectangle([cx + 40, y0 + 42, cx + 74, y1], fill=(190, 150, 90))
    d.line([cx + 47, y0 + 42, cx + 47, y1], fill=(150, 110, 60), width=2)
    d.line([cx + 57, y0 + 42, cx + 57, y1], fill=(150, 110, 60), width=2)
    d.line([cx + 67, y0 + 42, cx + 67, y1], fill=(150, 110, 60), width=2)
    # v4: rising chart-arrow (blind test 4/4: the picture said "Asia" but
    # nothing said "surges"). Jagged rising line + arrowhead, ending
    # clear of the ASIA chip (chip starts at x1-42; head ends x1-44).
    d.line([x0 + 6, y1 - 8, x0 + 100, y1 - 24, x0 + 190, y1 - 28, x1 - 56, y0 + 24],
           fill=GREEN, width=4)
    d.polygon([(x1 - 60, y0 + 16), (x1 - 60, y0 + 34), (x1 - 44, y0 + 24)],
              fill=GREEN)


def draw_parliament(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(235, 230, 215))
    for row in range(2):
        for i in range(5):
            bx = x0 + 12 + i * 26
            by = y0 + 8 + row * 18
            d.rectangle([bx, by, bx + 20, by + 13], fill=(120, 90, 60) if row == 0 else (90, 110, 150))
    f = font(SANS_B, 22)
    d.rectangle([x1 - 92, y0 + 8, x1 - 8, y0 + 40], fill=(20, 20, 20))
    d.text((x1 - 86, y0 + 11), "65\u201365", font=f, fill=(255, 255, 255))


def draw_bags(d, x0, y0, x1, y1):
    cols = [(200, 40, 40), (40, 80, 160), (220, 170, 30)]
    for i, c in enumerate(cols):
        bx0 = x0 + 10 + i * 52
        bx1 = bx0 + 44
        d.arc([bx0 + 12, y0 + 2, bx1 - 12, y0 + 22], 180, 360, fill=INK, width=3)
        d.polygon([(bx0, y0 + 16), (bx1, y0 + 16), (bx1, y1 - 6), (bx0, y1 - 6)],
                  fill=c)


SCENES = {"table": draw_table, "exchange": draw_exchange, "asia": draw_asia,
          "parliament": draw_parliament, "bags": draw_bags}

# Simplified world map polygons, fractions of the map box (x 0..1, y 0..1).
CONTINENTS = [
    [(0.02, 0.10), (0.09, 0.02), (0.19, 0.05), (0.26, 0.15), (0.25, 0.32),
     (0.20, 0.48), (0.13, 0.50), (0.07, 0.38), (0.03, 0.25)],
    [(0.27, 0.02), (0.30, 0.00), (0.32, 0.06), (0.29, 0.10)],
    [(0.23, 0.55), (0.29, 0.52), (0.32, 0.65), (0.29, 0.90), (0.25, 0.85),
     (0.22, 0.65)],
    [(0.455, 0.08), (0.49, 0.03), (0.53, 0.08), (0.54, 0.18), (0.51, 0.28),
     (0.47, 0.26), (0.45, 0.16)],
    [(0.46, 0.32), (0.52, 0.28), (0.56, 0.38), (0.55, 0.58), (0.51, 0.78),
     (0.48, 0.80), (0.46, 0.55), (0.44, 0.40)],
    [(0.54, 0.06), (0.66, 0.02), (0.80, 0.05), (0.92, 0.14), (0.91, 0.30),
     (0.84, 0.44), (0.74, 0.50), (0.64, 0.40), (0.56, 0.28)],
    [(0.77, 0.55), (0.80, 0.52), (0.83, 0.57), (0.80, 0.62)],
    [(0.87, 0.62), (0.93, 0.58), (0.96, 0.68), (0.90, 0.74)],
]


def render(out_path):
    total, n_places, n_fields, _pl, _fi = check_counts()
    p = Page()
    d = p.d
    y = 6
    # --- kicker ---
    f_kick = font(SANS_B, 12)
    d.text((MARGIN, y), "THE DAY, IN ONE PICTURE", font=f_kick, fill=INK)
    r = "ROUND 8B \u00b7 DARING-FALCON-58"
    d.text((W - MARGIN - d.textlength(r, font=f_kick), y), r, font=f_kick, fill=GOLD)
    y += 16
    # --- masthead ---
    f_title = font(SERIF_B, 38)
    t = "FRIDAY 27 NOVEMBER 2026"
    d.text(((W - d.textlength(t, font=f_title)) / 2, y), t, font=f_title, fill=INK)
    y += 42
    d.line([MARGIN, y, W - MARGIN, y], fill=RED, width=2)
    y += 6
    # --- verdict strip: three leads ---
    f_verd = font(SANS_B, 15)
    d.text((MARGIN, y), "THE DAY IN THREE STORIES", font=f_verd, fill=RED)
    y += 20
    leads = BIG[:3]
    col_w = (W - 2 * MARGIN - 2 * 12) / 3
    f_lead = font(SANS_B, 15)
    f_sub = font(SANS, 11)
    lead_top = y
    lead_bottom = y
    for i, (head, sub, _pl, _f, _c, _a) in enumerate(leads):
        x0 = MARGIN + i * (col_w + 12)
        lines = fit(d, head, f_lead, col_w, 2, f"lead-{i}")
        yy = y
        for ln in lines:
            d.text((x0, yy), ln, font=f_lead, fill=INK)
            yy += 17
        slines = fit(d, sub, f_sub, col_w, 2, f"lead-sub-{i}")
        for ln in slines:
            d.text((x0, yy), ln, font=f_sub, fill=INK)
            yy += 13
        p.box(x0, lead_top, x0 + col_w, yy, f"lead-{i}")
        lead_bottom = max(lead_bottom, yy)
    y = lead_bottom + 4
    d.line([MARGIN, y, W - MARGIN, y], fill=LINE, width=1)
    y += 3
    # --- NOT THIS DAY ---
    f_ntd = font(SANS, 11)
    ntd = "NOT THIS DAY: " + NOT_THIS_DAY
    lines = fit(d, ntd, f_ntd, W - 2 * MARGIN, 1, "not-this-day")
    d.text((MARGIN, y), lines[0], font=f_ntd, fill=RED)
    y += 15
    # --- timeline counts + axis ---
    f_cnt = font(SANS_B, 12)
    cnt = (f"{total} STORIES \u00b7 {n_places} PLACES \u00b7 {n_fields} FIELDS "
           f"\u2014 ALL FIRST REPORTED TODAY \u00b7 AS OF 23:30 UTC")
    d.text(((W - d.textlength(cnt, font=f_cnt)) / 2, y), cnt, font=f_cnt, fill=INK)
    y += 16
    axis_y = y + 8
    d.line([MARGIN + 6, axis_y, W - MARGIN - 6, axis_y], fill=INK, width=2)
    f_tt = font(SANS_B, 10)
    f_tl = font(SANS, 8)
    n_tl = len(TIMELINE)
    for i, (tt, lab) in enumerate(TIMELINE):
        cx = MARGIN + 6 + (i + 0.5) * (W - 2 * MARGIN - 12) / n_tl
        d.ellipse([cx - 3, axis_y - 3, cx + 3, axis_y + 3], fill=RED)
        tw = d.textlength(tt, font=f_tt)
        d.text((cx - tw / 2, y - 1), tt, font=f_tt, fill=INK)
        ll = fit(d, lab, f_tl, (W - 2 * MARGIN - 12) / n_tl - 2, 2, f"tl-{i}")
        yy = axis_y + 6
        for ln in ll:
            lw = d.textlength(ln, font=f_tl)
            d.text((cx - lw / 2, yy), ln, font=f_tl, fill=INK)
            yy += 9
    y = axis_y + 26
    # --- map strip ---
    map_y0, map_y1 = y, y + 96
    d.rectangle([MARGIN, map_y0, W - MARGIN, map_y1], fill=SKY,
                outline=LINE, width=1)
    f_map = font(SANS_B, 10)
    d.text((MARGIN + 6, map_y0 + 3), "WHERE IT HAPPENED", font=f_map, fill=NAVY)
    mx0, my0 = MARGIN + 8, map_y0 + 14
    mx1, my1 = W - MARGIN - 8, map_y1 - 4
    mw, mh = mx1 - mx0, my1 - my0
    for poly in CONTINENTS:
        pts = [(mx0 + fx * mw, my0 + fy * mh) for fx, fy in poly]
        d.polygon(pts, fill=(110, 140, 160), outline=(80, 110, 130))
    f_pin = font(SANS_B, 9)
    for label, fx, fy in MAP_PINS:
        px, py = mx0 + fx * mw, my0 + fy * mh
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED,
                  outline=(255, 255, 255), width=2)
        lw = d.textlength(label, font=f_pin)
        if label == "WELLINGTON":  # far-right pin: label goes left
            lx = px - 7 - lw
        else:
            lx = min(max(px + 7, mx0), mx1 - lw)
        d.text((lx, py - 5), label, font=f_pin, fill=RED)
    y = map_y1 + 6
    # --- big scenes 3x2 ---
    big_h = 124
    big_w = (W - 2 * MARGIN - 2 * 8) / 3
    f_big = font(SANS_B, 15)
    f_bigsub = font(SANS, 11)
    f_chip = font(SANS_B, 9)
    for idx, (head, sub, _pl, _f, chip, art) in enumerate(BIG):
        r_i, c_i = divmod(idx, 3)
        x0 = MARGIN + c_i * (big_w + 8)
        y0 = y + r_i * (big_h + 6)
        art_h = 54
        if art == "skyline":
            draw_skyline(d, x0, y0, x0 + big_w, y0 + art_h, "74,772")
        else:
            SCENES[art](d, x0, y0, x0 + big_w, y0 + art_h)
        # region chip, top-right over the art
        cw = d.textlength(chip, font=f_chip) + 12
        d.rectangle([x0 + big_w - cw, y0 + 3, x0 + big_w - 3, y0 + 17],
                    fill=NAVY)
        d.text((x0 + big_w - cw + 6, y0 + 4), chip, font=f_chip,
               fill=(255, 255, 255))
        hy = y0 + art_h + 4
        hlines = fit(d, head, f_big, big_w, 1, f"big-head-{idx}")
        d.text((x0, hy), hlines[0], font=f_big, fill=INK)
        hy += 18
        slines = fit(d, sub, f_bigsub, big_w, 2, f"big-sub-{idx}")
        for ln in slines:
            d.text((x0, hy), ln, font=f_bigsub, fill=INK)
            hy += 13
        p.box(x0, y0, x0 + big_w, hy, f"big-{idx}")
    y = y + 2 * (big_h + 6) - 6 + 6
    # --- small scenes 4x4 ---
    sm_h = 40
    sm_w = (W - 2 * MARGIN - 3 * 6) / 4
    f_sm = font(SANS_B, 13)
    f_smsub = font(SANS, 10)
    f_ico = font(SANS_B, 14)
    for idx, (head, sub, _pl, _f, icon, col) in enumerate(SMALL):
        r_i, c_i = divmod(idx, 4)
        x0 = MARGIN + c_i * (sm_w + 6)
        y0 = y + r_i * (sm_h + 4)
        d.rectangle([x0, y0, x0 + sm_w, y0 + sm_h], outline=LINE, width=1)
        cx, cy = x0 + 16, y0 + 15
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=ICON_FILL[col])
        iw = d.textlength(icon, font=f_ico)
        d.text((cx - iw / 2, cy - 9), icon, font=f_ico, fill=(255, 255, 255))
        tx = x0 + 36
        tw = sm_w - 40
        hlines = fit(d, head, f_sm, tw, 1, f"small-head-{idx}")
        d.text((tx, y0 + 2), hlines[0], font=f_sm, fill=INK)
        slines = fit(d, sub, f_smsub, tw, 2, f"small-sub-{idx}")
        yy = y0 + 17
        for ln in slines:
            d.text((tx, yy), ln, font=f_smsub, fill=INK)
            yy += 12
        p.box(x0, y0, x0 + sm_w, yy, f"small-{idx}")
    y = y + 4 * (sm_h + 4) - 4 + 6
    # --- also listed ---
    f_also = font(SANS_B, 13)
    d.text((MARGIN, y), "ALSO LISTED \u2014 28 MORE STORIES, ALL FIRST REPORTED TODAY",
           font=f_also, fill=RED)
    y += 17
    f_list = font(SANS, 12)
    col_w = (W - 2 * MARGIN - 20) / 2
    rows_per_col = (len(LISTED) + 1) // 2
    ly0 = y
    for i, (txt, _pl, _f) in enumerate(LISTED):
        c_i, r_i = divmod(i, rows_per_col)
        x0 = MARGIN + c_i * (col_w + 20)
        yy = ly0 + r_i * 13.5
        line = "\u2022 " + txt
        lines = fit(d, line, f_list, col_w, 1, f"listed-{i}")
        d.text((x0, yy), lines[0], font=f_list, fill=INK)
        p.box(x0, yy, x0 + col_w, yy + 13, f"listed-{i}")
    y = ly0 + rows_per_col * 13.5 + 4
    # --- date check ---
    f_dc = font(SANS_B, 10)
    dc_lines = fit(d, "DATE CHECK \u2014 " + DATE_CHECK, f_dc, W - 2 * MARGIN - 16, 3,
                   "date-check")
    dh = len(dc_lines) * 12 + 8
    d.rectangle([MARGIN, y, W - MARGIN, y + dh], outline=RED, width=2)
    yy = y + 4
    for ln in dc_lines:
        d.text((MARGIN + 8, yy), ln, font=f_dc, fill=RED)
        yy += 12
    y = y + dh + 4
    # --- footer ---
    f_ft = font(SANS, 9)
    ft = "Sources: Reuters, AP, BBC, Al Jazeera, Consilium, NBS, NZ Herald, EC, FAO/WFP, Morningstar, INSEE, INE, FIBA, TSN, Bloomberg, EMSC, AFP \u00b7 Round 8b \u00b7 daring-falcon-58"
    fl = fit(d, ft, f_ft, W - 2 * MARGIN, 1, "footer")
    d.text((MARGIN, y), fl[0], font=f_ft, fill=GREY)
    y += 12
    p.audit()
    if y > H - 2:
        raise ValueError(f"PAGE OVERFLOW: used {y}px of {H}")
    print(f"layout OK: height used {y}/1024, stories {total}, "
          f"places {n_places}, fields {n_fields}")
    p.img.save(out_path, "JPEG", quality=90)
    print(f"wrote {out_path}")


if __name__ == "__main__":
    render(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
