"""Draw the news-image-20261127 front page: a dense PIL newspaper summing up
Friday 27 November 2026 world news. Deterministic: fixed fonts, fixed text,
fixed JPEG quality, no timestamps. Writes entry.png (1024x1024) beside this file.

Every story below was verified against reporting published on 27 Nov 2026
(see news-research.md for sources, and for the two items dropped).
"""

import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

PAGE_W, PAGE_H = 1024, 1024
MARGIN = 18
TEXT_W = PAGE_W - 2 * MARGIN          # 988
GUTTER = 14

NEWSPRINT = (251, 247, 239)
INK = (20, 20, 20)
ACCENT = (178, 28, 28)               # kickers, rules, bullets
NAVY = (30, 58, 95)                  # ALSO TODAY label
MUTED = (85, 85, 85)
FAINT = (150, 145, 135)

FONT_ROOT = "/usr/share/fonts/truetype"


def _pick(paths, size):
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def condensed_bold(size):
    return _pick([
        os.path.join(FONT_ROOT, "noto/NotoSans-ExtraCondensedBold.ttf"),
        os.path.join(FONT_ROOT, "dejavu/DejaVuSans-Bold.ttf"),
    ], size)


def condensed_semi(size):
    return _pick([
        os.path.join(FONT_ROOT, "noto/NotoSans-ExtraCondensedSemiBold.ttf"),
        os.path.join(FONT_ROOT, "noto/NotoSans-ExtraCondensedBold.ttf"),
        os.path.join(FONT_ROOT, "dejavu/DejaVuSans-Bold.ttf"),
    ], size)


def serif(size):
    return _pick([
        os.path.join(FONT_ROOT, "noto/NotoSerif-Regular.ttf"),
        os.path.join(FONT_ROOT, "dejavu/DejaVuSerif.ttf"),
    ], size)


def serif_bold(size):
    return _pick([
        os.path.join(FONT_ROOT, "noto/NotoSerif-Bold.ttf"),
        os.path.join(FONT_ROOT, "dejavu/DejaVuSerif-Bold.ttf"),
    ], size)


def blackletter(size):
    return _pick([
        os.path.join(FONT_ROOT, "noto/NotoSerifDisplay-Black.ttf"),
        os.path.join(FONT_ROOT, "noto/NotoSerif-Bold.ttf"),
        os.path.join(FONT_ROOT, "dejavu/DejaVuSerif-Bold.ttf"),
    ], size)


def sans(size):
    return _pick([
        os.path.join(FONT_ROOT, "noto/NotoSans-SemiBold.ttf"),
        os.path.join(FONT_ROOT, "noto/NotoSans-Bold.ttf"),
        os.path.join(FONT_ROOT, "dejavu/DejaVuSans-Bold.ttf"),
    ], size)


def split_lines(draw, text, font, width):
    """Greedy wrap; returns lines that each fit `width` pixels."""
    out, current = [], ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def put_lines(draw, x, y, text, font, width, fill, spacing=None):
    """Draw wrapped text starting at (x, y); return y below the last line."""
    step = spacing if spacing is not None else int(font.size * 1.18)
    for line in split_lines(draw, text, font, width):
        draw.text((x, y), line, font=font, fill=fill)
        y += step
    return y


def rule(draw, y, weight=1, color=INK):
    draw.line([(MARGIN, y), (PAGE_W - MARGIN, y)], fill=color, width=weight)


# ------------------------------------------------------------------ content

TITLE = "THE WORLD TODAY"
DATE = "FRIDAY, 27 NOVEMBER 2026"

HERO_KICKER = "GULF WAR  -  KUWAIT"
HERO_HEAD = "DRONE STRIKE KILLS TWO ITALIANS AS GULF WAR SPREADS"
HERO_DECK = ("Iran denies blame as attacks hit Kuwait and Bahrain in the fight "
             "for the Strait of Hormuz; Brent crude nears $97 and Abu Dhabi "
             "limits tanker entry.")
HERO_TAGS = ["2 ITALIANS KILLED IN KUWAIT", "BRENT NEAR $97",
             "ADNOC CURBS TANKERS"]

SPOTLIGHT = [
    ("JUSTICE  -  THE HAGUE",
     "DUTERTE FACES ICC TRIAL ON MONDAY",
     "First former Asian head of state on trial at the ICC. Faces 85 murders "
     "and 2 attempted murders; 500 victims represented."),
    ("NUCLEAR  -  ZAPORIZHZHIA",
     "ZAPORIZHZHIA DARK FOR 28TH TIME",
     "Ninth ceasefire sought to repair the power line. Diesel fuel covers "
     "10+ days; heating shut off in the cold."),
    ("DIPLOMACY  -  WASHINGTON",
     "TRUMP: PUTIN WELCOME AT G20 IN FLORIDA",
     "Summit set for 14-15 December in Florida. Trump says he told Putin "
     "to pull back his aggression in Europe."),
]

GRID = [
    ("EUROPE", "EU SPLIT OVER $49BN UKRAINE LOAN",
     "Leaders split as a bloc-backed loan is weighed."),
    ("UKRAINE WAR", "ZELENSKY WARNS OF NEW MASS STRIKE",
     "Kyiv braces as grid attacks run round the clock."),
    ("NEW ZEALAND", "NZ RULING COALITION LOSES MAJORITY",
     "Luxon one seat short; needs the Opportunity Party."),
    ("BRITAIN", "UK NET MIGRATION AT NEAR 30-YEAR LOW",
     "Lowest in almost 30 years outside the pandemic."),
    ("U.S. WEATHER", "STORM HITS THANKSGIVING: 400 FLIGHTS AXED",
     "724,000 without power; 2,000 more flights delayed."),
    ("INDIA", "DELHI POLICE FREE 164 IN CYBER SLAVERY RAID",
     "92 Indonesians and 72 Malaysians among the freed."),
    ("BUSINESS", "ALTRIA EYES $30BN IMPERIAL TAKEOVER",
     "Imperial says no approach received yet."),
    ("BRITAIN", "UK CAR OUTPUT UP 4.8% IN OCTOBER",
     "Cars up 6.2%; third monthly rise in a row."),
    ("AFRICA", "LEAKED FILES: 349 RUSSIANS DEAD IN MALI",
     "Guardian analysis of leaked Rosstat records."),
    ("ARGENTINA", "ARGENTINA BANS CENTRAL BANK MONEY PRINTING",
     "Milei government ends printing to fund the state."),
    ("FLORIDA", "TRUMP SENDS AID AS FLORIDA FLOODS WORSEN",
     "Declaration signed Thursday to speed up relief."),
    ("WASHINGTON", "TRUMP USES THANKSGIVING TO ATTACK FOES",
     "Truth Social post hits liberals and immigrants."),
    ("TECH", "TRUMP BACKS HUANG'S NVIDIA RETURN",
     "Says return is good for US and global tech."),
    ("CALIFORNIA", "KING TIDES FLOOD CALIFORNIA COAST",
     "El Nino and king tides flood the coast."),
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
    "INDIA-NZ TEST: DEBUTANT STRIKES IN CHRISTCHURCH",
    "WORLD CHESS TITLE: GAME 3 DRAWN",
    "UN: GLOBAL MARITIME TRADE SET FOR ZERO GROWTH",
    "TRUMP DEMANDS PROBE OF 'FAKE' GDP DATA",
    "HASINA'S EX-AIDE ARRESTED IN BANGLADESH",
    "EX-SPAIN BANK CHIEF NAMED NEXT ECB HEAD",
    "F1 QATAR: PRACTICE OPENS TITLE WEEKEND",
    "TRUMP ADMIN DROPS 248 'WEAPONISED USAID' FILES",
    "SENATORS GRILL HEGSETH OVER IRAN WAR",
]

TOTAL = 1 + len(SPOTLIGHT) + len(GRID) + len(ALSO)   # 34


def check_fits(draw):
    """Fail loudly if any single-line string would overflow its column."""
    col = (TEXT_W - 2 * GUTTER) // 3
    fact_font = serif(12)
    for kicker, head, fact in GRID:
        w = draw.textlength(fact, font=fact_font)
        assert w <= col, "grid fact too wide: %r (%d > %d)" % (fact, w, col)
    foot_font = condensed_semi(13)
    for item in ALSO:
        w = draw.textlength(item, font=foot_font)
        assert w <= col, "footer item too wide: %r (%d > %d)" % (item, w, col)


# ------------------------------------------------------------------ drawing

def draw_masthead(d):
    face = blackletter(60)
    tw = d.textlength(TITLE, font=face)
    d.text(((PAGE_W - tw) / 2, 12), TITLE, font=face, fill=INK)
    tiny = sans(11)
    d.text((MARGIN, 22), "WORLD NEWS IN FULL", font=tiny, fill=MUTED)
    right = "ONE DAY, ONE PAGE"
    d.text((PAGE_W - MARGIN - d.textlength(right, font=tiny), 22), right,
           font=tiny, fill=MUTED)
    rule(d, 86, 3)
    rule(d, 91, 1)

    date_face = serif_bold(21)
    tw = d.textlength(DATE, font=date_face)
    d.text(((PAGE_W - tw) / 2, 98), DATE, font=date_face, fill=INK)
    d.text((MARGIN, 104), "THE DAY'S NEWS", font=tiny, fill=MUTED)
    right = "%d STORIES" % TOTAL
    d.text((PAGE_W - MARGIN - d.textlength(right, font=tiny), 104), right,
           font=tiny, fill=MUTED)
    rule(d, 126, 1)
    return 134


def draw_hero(d, y):
    d.text((MARGIN, y), HERO_KICKER, font=condensed_semi(15), fill=ACCENT)
    y += 20
    y = put_lines(d, MARGIN, y, HERO_HEAD, condensed_bold(54), TEXT_W, INK,
                  spacing=56)
    y += 4
    y = put_lines(d, MARGIN, y, HERO_DECK, serif(19), TEXT_W, INK, spacing=22)
    y += 8
    tag_font = condensed_semi(13)
    cx = MARGIN
    for tag in HERO_TAGS:
        cw = d.textlength(tag, font=tag_font) + 20
        d.rounded_rectangle([cx, y, cx + cw, y + 20], radius=4,
                            outline=INK, width=1)
        d.text((cx + 10, y + 3), tag, font=tag_font, fill=INK)
        cx += cw + 10
    y += 28
    rule(d, y, 1)
    return y + 8


def draw_spotlight(d, y):
    col = (TEXT_W - 2 * GUTTER) // 3
    top = y
    for i, (kicker, head, fact) in enumerate(SPOTLIGHT):
        x = MARGIN + i * (col + GUTTER)
        d.text((x, top), kicker, font=condensed_semi(13), fill=ACCENT)
        hy = put_lines(d, x, top + 18, head, condensed_bold(26), col, INK,
                       spacing=28)
        put_lines(d, x, hy + 4, fact, serif(14), col, MUTED, spacing=17)
        if i < 2:
            d.line([(x + col + 7, top), (x + col + 7, top + 146)],
                   fill=FAINT, width=1)
    y = top + 150
    rule(d, y, 1)
    return y + 8


def draw_grid(d, y):
    col = (TEXT_W - 2 * GUTTER) // 3
    cell_h, gap = 66, 6
    top = y
    for idx, (kicker, head, fact) in enumerate(GRID):
        r, c = divmod(idx, 3)
        x = MARGIN + c * (col + GUTTER)
        cy = top + r * (cell_h + gap)
        d.text((x, cy), kicker, font=condensed_semi(11), fill=ACCENT)
        hy = put_lines(d, x, cy + 13, head, condensed_bold(18), col, INK,
                       spacing=20)
        d.text((x, hy + 3), fact, font=serif(12), fill=MUTED)
    y = top + 5 * cell_h + 4 * gap
    y += 8
    rule(d, y, 1)
    return y + 8


def draw_also(d, y):
    d.text((MARGIN, y), "ALSO TODAY", font=condensed_semi(13), fill=NAVY)
    y += 18
    col = (TEXT_W - 2 * GUTTER) // 3
    face = condensed_semi(13)
    for idx, item in enumerate(ALSO):
        r, c = divmod(idx, 3)
        x = MARGIN + c * (col + GUTTER)
        fy = y + r * 15
        d.rectangle([x, fy + 4, x + 5, fy + 9], fill=ACCENT)
        d.text((x + 10, fy), item, font=face, fill=INK)
    y += 5 * 15 + 6
    rule(d, y, 1)
    y += 6
    tiny = sans(10)
    d.text((MARGIN, y), "FRIDAY 27 NOVEMBER 2026  -  THE WORLD TODAY",
           font=tiny, fill=MUTED)
    right = "ALL STORIES REPORTED ON 27 NOVEMBER 2026"
    d.text((PAGE_W - MARGIN - d.textlength(right, font=tiny), y), right,
           font=tiny, fill=MUTED)
    return y + 12


def render():
    img = Image.new("RGB", (PAGE_W, PAGE_H), NEWSPRINT)
    d = ImageDraw.Draw(img)
    check_fits(d)
    y = draw_masthead(d)
    y = draw_hero(d, y)
    y = draw_spotlight(d, y)
    y = draw_grid(d, y)
    y = draw_also(d, y)
    assert y <= PAGE_H - 4, "page overflow: final y=%d" % y
    print("final y:", y)
    img.save(OUT, "JPEG", quality=90)
    return OUT


def main():
    path = render()
    data = open(path, "rb").read()
    im = Image.open(path)
    print("file:", path)
    print("bytes:", len(data), "(limit 1048576)")
    print("size:", im.size, "(limit 1024x1024)")
    print("sha256:", hashlib.sha256(data).hexdigest())
    assert len(data) <= 1048576, "over 1 MiB"
    assert im.size[0] <= 1024 and im.size[1] <= 1024, "over 1024x1024"
    print("OK")


if __name__ == "__main__":
    main()
