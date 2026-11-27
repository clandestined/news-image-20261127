#!/usr/bin/env python3
"""Draw the 27 November 2026 front page: THE WORLD TODAY.

A dense one-page newspaper front page, 1024x1024, rendered with PIL from
the verified story list in news-research.md. No network, no randomness:
the same run always writes the same bytes.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
CONTENT = W - 2 * MARGIN  # 952

PAPER = (246, 241, 227)
INK = (20, 20, 20)
SOFT = (58, 58, 58)
RED = (176, 30, 36)
RULE = (30, 30, 30)
FAINT = (150, 140, 120)

FONT_DIR = "/usr/share/fonts/truetype"


def load(name, size):
    """Load a font by relative path under the system font tree."""
    path = os.path.join(FONT_DIR, name)
    return ImageFont.truetype(path, size)


def fonts():
    return {
        "mast": lambda s: load("noto/NotoSerif-CondensedExtraBold.ttf", s),
        "serif": lambda s: load("noto/NotoSerif-Bold.ttf", s),
        "serif_body": lambda s: load("noto/NotoSerif-Regular.ttf", s),
        "cond": lambda s: load("noto/NotoSans-CondensedBold.ttf", s),
        "xcond": lambda s: load("noto/NotoSans-ExtraCondensedBold.ttf", s),
        "sans": lambda s: load("noto/NotoSans-Regular.ttf", s),
        "sans_b": lambda s: load("noto/NotoSans-Bold.ttf", s),
    }


F = fonts()


def wrap(draw, text, font, width):
    """Greedy word wrap; returns a list of lines that fit width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, maker, width, max_lines, start, stop):
    """Largest font size in [stop, start] that wraps into max_lines."""
    for size in range(start, stop - 1, -1):
        font = maker(size)
        lines = wrap(draw, text, font, width)
        if len(lines) <= max_lines:
            return font, lines
    font = maker(stop)
    return font, wrap(draw, text, font, width)


def hline(draw, x0, x1, y, weight=1):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=weight)


def vline(draw, x, y0, y1, weight=1):
    draw.line([(x, y0), (x, y1)], fill=FAINT, width=weight)


def draw_lines(draw, lines, x, y, font, fill=INK, leading=None):
    """Draw stacked lines; returns the y below the last line."""
    if leading is None:
        leading = int(font.size * 1.12)
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, size=15):
    font = F["cond"](size)
    draw.text((x, y), text, font=font, fill=RED)
    return y + size + 4


def chip_row(draw, x, y, labels):
    """Outlined pill chips in a row; returns y below the row."""
    font = F["sans_b"](12)
    pad_x, pad_y = 9, 4
    height = 20
    cx = x
    for label in labels:
        tw = int(draw.textlength(label, font=font))
        draw.rounded_rectangle(
            [cx, y, cx + tw + 2 * pad_x, y + height],
            radius=height // 2,
            outline=INK,
            width=1,
        )
        draw.text((cx + pad_x, y + pad_y), label, font=font, fill=INK)
        cx += tw + 2 * pad_x + 10
    return y + height


# ---------------------------------------------------------------- stories

HERO = {
    "kick": "GULF WAR · KUWAIT",
    "head": "DRONE STRIKE KILLS TWO ITALIANS AS GULF WAR SPREADS",
    "deck": (
        "Iran denies blame as attacks hit Kuwait and Bahrain in the fight "
        "for the Strait of Hormuz; Brent crude nears $97 and Abu Dhabi "
        "limits tanker entry."
    ),
    "chips": ["2 ITALIANS KILLED IN KUWAIT", "BRENT NEAR $97", "ADNOC CURBS TANKERS"],
}

TRIO = [
    {
        "kick": "JUSTICE · THE HAGUE",
        "head": "DUTERTE FACES ICC TRIAL ON MONDAY",
        "deck": (
            "First former Asian leader tried at the ICC. "
            "85 murder counts; 500 victims represented."
        ),
    },
    {
        "kick": "NUCLEAR · ZAPORIZHZHIA",
        "head": "ZAPORIZHZHIA DARK FOR 28TH TIME",
        "deck": (
            "Ninth ceasefire sought to fix the line. Diesel covers "
            "10+ days; heating shut off."
        ),
    },
    {
        "kick": "DIPLOMACY · WASHINGTON",
        "head": "TRUMP: PUTIN WELCOME AT G20 IN FLORIDA",
        "deck": (
            "Summit set for 14–15 December. Trump told Putin to pull "
            "back aggression in Europe."
        ),
    },
]

GRID = [
    ("EUROPE", "EU SPLIT OVER €45BN UKRAINE LOAN",
     "Leaders split as the loan is weighed."),
    ("UKRAINE WAR", "ZELENSKY WARNS OF NEW MASS STRIKE",
     "Kyiv braces as grid attacks continue."),
    ("NEW ZEALAND", "NZ RULING COALITION LOSES MAJORITY",
     "One seat short; needs the Opportunity Party."),
    ("BRITAIN", "UK NET MIGRATION AT NEAR 30-YEAR LOW",
     "Lowest in almost 30 years bar the pandemic."),
    ("U.S. WEATHER", "STORM HITS THANKSGIVING: 400 FLIGHTS AXED",
     "724,000 without power; 2,000 more delayed."),
    ("INDIA", "DELHI POLICE FREE 164 IN CYBER SLAVERY RAID",
     "92 Indonesians and 72 Malaysians freed."),
    ("BUSINESS", "ALTRIA EYES £26BN IMPERIAL TAKEOVER",
     "Imperial says no approach received yet."),
    ("BRITAIN", "UK CAR OUTPUT UP 4.8% IN OCTOBER",
     "Cars up 6.2%; third monthly rise in a row."),
    ("AFRICA", "LEAKED FILES: 349 RUSSIANS DEAD IN MALI",
     "Guardian analysis of leaked Rosstat records."),
    ("ARGENTINA", "ARGENTINA BANS CENTRAL BANK MONEY PRINTING",
     "Milei ends printing money to fund the state."),
    ("FLORIDA", "TRUMP SENDS AID AS FLORIDA FLOODS WORSEN",
     "Declaration signed Thursday to speed relief."),
    ("WASHINGTON", "TRUMP USES THANKSGIVING TO ATTACK FOES",
     "Truth Social post hits liberals, immigrants."),
    ("TECH", "TRUMP BACKS HUANG'S NVIDIA RETURN",
     "Says return is good for US and global tech."),
    ("CALIFORNIA", "KING TIDES FLOOD CALIFORNIA COAST",
     "El Niño and king tides flood the coast."),
    ("AFGHANISTAN", "TALIBAN ERASE WOMEN'S NAMES IN BALKH",
     "Names swapped for 'Bibi', 'goat' and 'cow'."),
]

ALSO = [
    "BBC APPEALS IN TRUMP FLORIDA DEFAMATION CASE",
    "VIETNAM RACES TO CLOSE US TRADE DEAL",
    "EUROPA LEAGUE GAME HALTED AFTER FAN CLASH",
    "SINGAPORE, CMA CGM TEST CLEANER SHIP FUEL",
    "STEELERS RELEASE AARON RODGERS",
    "BLACK FRIDAY: SHOPPERS BUY ESSENTIALS FIRST",
    "NZ TEST: DEBUTANT STRUCK IN CHRISTCHURCH",
    "WORLD CHESS CHAMPIONSHIP: GAME 3 DRAWN",
    "UN: MARITIME TRADE SET FOR ZERO GROWTH",
    "TRUMP DEMANDS PROBE OF 'FAKE' GDP DATA",
    "HASINA'S EX-AIDE ARRESTED IN BANGLADESH",
    "EX-SPAIN BANK CHIEF NAMED NEXT ECB HEAD",
    "F1 QATAR: PRACTICE OPENS TITLE WEEKEND",
    "TRUMP ADMIN DROPS 248 'WEAPONISED' FILES",
    "SENATORS GRILL HEGSETH OVER IRAN WAR",
]


# ---------------------------------------------------------------- sections

def strap(draw, y):
    font = F["cond"](14)
    draw.text((MARGIN, y), "WORLD NEWS IN FULL", font=font, fill=SOFT)
    right = "ONE DAY, ONE PAGE"
    draw.text((W - MARGIN - draw.textlength(right, font=font), y),
              right, font=font, fill=SOFT)
    return y + 18


def masthead(draw, y):
    font = F["mast"](66)
    title = "THE WORLD TODAY"
    tw = draw.textlength(title, font=font)
    draw.text(((W - tw) / 2, y), title, font=font, fill=INK)
    return y + 72


def dateline(draw, y):
    small = F["cond"](14)
    draw.text((MARGIN, y + 5), "THE DAY'S NEWS", font=small, fill=SOFT)
    big = F["serif"](26)
    centre = "FRIDAY, 27 NOVEMBER 2026"
    tw = draw.textlength(centre, font=big)
    draw.text(((W - tw) / 2, y), centre, font=big, fill=INK)
    right = "34 STORIES"
    draw.text((W - MARGIN - draw.textlength(right, font=small), y + 5),
              right, font=small, fill=SOFT)
    return y + 30


def hero(draw, y):
    y = kicker(draw, MARGIN, y, HERO["kick"], size=17)
    font, lines = fit(draw, HERO["head"], F["xcond"], CONTENT, 2, 52, 40)
    y = draw_lines(draw, lines[:2], MARGIN, y + 2, font, leading=int(font.size * 1.02))
    deck_font = F["serif_body"](19)
    deck = wrap(draw, HERO["deck"], deck_font, CONTENT)
    y = draw_lines(draw, deck[:2], MARGIN, y + 6, deck_font, fill=SOFT, leading=23)
    y = chip_row(draw, MARGIN, y + 6, HERO["chips"])
    return y + 4


def trio(draw, y):
    col_w = (CONTENT - 2 * 26) // 3
    xs = [MARGIN, MARGIN + col_w + 26, MARGIN + 2 * (col_w + 26)]
    bottom = y
    for x, story in zip(xs, TRIO):
        cy = kicker(draw, x, y, story["kick"], size=13)
        font, lines = fit(draw, story["head"], F["cond"], col_w, 2, 23, 18)
        cy = draw_lines(draw, lines[:2], x, cy, font, leading=int(font.size * 1.04))
        deck_font = F["sans"](14)
        deck = wrap(draw, story["deck"], deck_font, col_w)
        cy = draw_lines(draw, deck[:2], x, cy + 2, deck_font, fill=SOFT, leading=15)
        bottom = max(bottom, cy)
    vline(draw, xs[1] - 13, y + 2, bottom - 4)
    vline(draw, xs[2] - 13, y + 2, bottom - 4)
    return bottom


def grid(draw, y):
    col_w = (CONTENT - 2 * 26) // 3
    xs = [MARGIN, MARGIN + col_w + 26, MARGIN + 2 * (col_w + 26)]
    row_h = 84
    top = y
    for row in range(5):
        for col in range(3):
            kick, head, deck = GRID[row * 3 + col]
            x = xs[col]
            cy = y + row * row_h
            cy = kicker(draw, x, cy, kick, size=12)
            font, lines = fit(draw, head, F["cond"], col_w, 2, 19, 15)
            cy = draw_lines(draw, lines[:2], x, cy, font, leading=int(font.size * 1.05))
            deck_font = F["sans"](13)
            deck = wrap(draw, deck, deck_font, col_w)
            draw_lines(draw, deck[:1], x, cy + 1, deck_font, fill=SOFT, leading=14)
        if row < 4:
            hline(draw, MARGIN, W - MARGIN, y + (row + 1) * row_h - 5, weight=1)
    vline(draw, xs[1] - 13, top, top + 5 * row_h - 8)
    vline(draw, xs[2] - 13, top, top + 5 * row_h - 8)
    return top + 5 * row_h - 4


def footer(draw, y):
    y = kicker(draw, MARGIN, y, "ALSO TODAY", size=13)
    col_w = (CONTENT - 2 * 26) // 3
    xs = [MARGIN, MARGIN + col_w + 26, MARGIN + 2 * (col_w + 26)]
    font = F["cond"](13)
    for row in range(5):
        for col in range(3):
            item = ALSO[row * 3 + col]
            x = xs[col]
            cy = y + row * 13
            draw.rectangle([x, cy + 4, x + 6, cy + 10], fill=RED)
            text = item
            while draw.textlength(text, font=font) > col_w - 12 and len(text) > 4:
                text = text[:-1]
            draw.text((x + 11, cy), text, font=font, fill=INK)
    return y + 5 * 13 + 3


def bottom_line(draw, y):
    font = F["cond"](12)
    draw.text((MARGIN, y), "FRIDAY 27 NOVEMBER 2026 · THE WORLD TODAY",
              font=font, fill=SOFT)
    right = "ALL STORIES REPORTED ON 27 NOVEMBER 2026"
    draw.text((W - MARGIN - draw.textlength(right, font=font), y),
              right, font=font, fill=SOFT)
    return y + 16


def build(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    y = 10
    y = strap(draw, y)
    hline(draw, MARGIN, W - MARGIN, y, weight=1)
    y = masthead(draw, y + 4)
    hline(draw, MARGIN, W - MARGIN, y, weight=3)
    hline(draw, MARGIN, W - MARGIN, y + 5, weight=1)
    y = dateline(draw, y + 8)
    hline(draw, MARGIN, W - MARGIN, y, weight=1)
    y = hero(draw, y + 6)
    hline(draw, MARGIN, W - MARGIN, y + 4, weight=2)
    y = trio(draw, y + 8)
    hline(draw, MARGIN, W - MARGIN, y + 5, weight=1)
    y = grid(draw, y + 8)
    hline(draw, MARGIN, W - MARGIN, y + 4, weight=1)
    y = footer(draw, y + 5)
    hline(draw, MARGIN, W - MARGIN, y + 2, weight=1)
    y = bottom_line(draw, y + 4)

    if y > H - 4:
        raise SystemExit("layout overflow: final y=%d" % y)
    img.save(out_path, format="PNG", optimize=True)
    print("wrote %s (%dx%d)" % (out_path, W, H))


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
