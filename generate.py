"""Original generator for 'The World', Friday 4 December 2026.

Draws a broadsheet-style newspaper page with Pillow from the story
list below (headlines and decks written in this session from web
research into the day's reporting, cut off early in the UTC day).
No network, no randomness, no external images: every shape and
letter is drawn here. The type sizes step down deterministically
until the page fits. Output is a deterministic 1024x1024 PNG
written next to this script as entry.png.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
GREY = (80, 76, 68)
RULE = (168, 158, 138)
RED = (158, 27, 27)
NAVY = (24, 48, 82)
TEAL = (16, 92, 88)
GOLD = (172, 122, 20)
PANEL = (238, 233, 219)
BAR = (22, 22, 22)

FONT_DIR = Path("/usr/share/fonts/truetype/liberation")


def font(name, size):
    path = FONT_DIR / name
    if path.exists():
        return ImageFont.truetype(str(path), size)
    raise FileNotFoundError(f"missing font: {path}")


MASTHEAD = font("LiberationSerif-Bold.ttf", 56)
KICKER = font("LiberationSans-Bold.ttf", 10)
DATE_FONT = font("LiberationSans-Bold.ttf", 16)
LEAD_HEAD = font("LiberationSerif-Bold.ttf", 27)
LEAD_DECK = font("LiberationSerif-Regular.ttf", 13)
LEAD_KICK = font("LiberationSans-Bold.ttf", 11)
SECT = font("LiberationSans-Bold.ttf", 10)
FOOT = font("LiberationSans-Regular.ttf", 9)

MARGIN = 30
COL_GAP = 16
N_COLS = 4
COL_W = (W - 2 * MARGIN - (N_COLS - 1) * COL_GAP) // N_COLS

# (section, headline, deck) -- filled in from the day's reporting.
# The first item is the lead story.
STORIES = [
    ("UKRAINE", "Kyiv holds day of mourning for victims of Russian attacks",
     "Friday was a day of mourning in Kyiv for 13 civilians killed in Russian attacks on 2 and 3 December. Entertainment events were banned and flags lowered on municipal buildings."),
    ("ASIA-PACIFIC", "Kim reported back in North Korea after China visit",
     "KCNA said Kim Jong Un returned home by special train early on 4 December after concluding his visit to China."),
    ("ASIA-PACIFIC", "Woolworths misled shoppers over discounts, court finds",
     "Australia's Federal Court found Woolworths misled shoppers with 'Prices Dropped' tickets on goods not sold at full price."),
    ("ASIA-PACIFIC", "Sydney swelters in first major heatwave of summer",
     "Sydney was forecast to reach 39\u00b0C on Friday, with some suburbs past 40\u00b0C; total fire bans covered Greater Sydney."),
    ("ASIA-PACIFIC", "Duterte due to take stand in impeachment trial",
     "Vice President Sara Duterte was due to testify on Friday in her Senate impeachment trial, refuting unexplained-wealth claims."),
    ("ASIA-PACIFIC", "Sorong quiet after Papua riots",
     "Sorong was deserted on Friday, offices and schools shut since Wednesday, after riots; 88 people had been arrested."),
    ("ASIA-PACIFIC", "Fire guts shanties in Delhi industrial area",
     "A fire gutted two hutments in Delhi's GTK Industrial Area and damaged a bus nearby; no casualties were reported."),
    ("ASIA-PACIFIC", "India Biennale opens across Delhi",
     "The India Biennale opened on Friday across 20 venues in Delhi, running 108 days to 21 March 2027."),
    ("ASIA-PACIFIC", "Japan and Pacific ministers meet in Suva",
     "Ministers from Japan and Pacific island nations were due to meet in Suva on Friday for the sixth ministerial interim meeting."),
    ("EUROPE", "French tugboat strike spreads to Bordeaux",
     "Tugboat operators in 16 French ports struck over a flag rule; Bordeaux, the last major holdout, was to join on Friday."),
    ("EUROPE", "Record flu hospitalisations in England",
     "An average of 3,834 flu patients were in English hospitals last week, the Guardian reported, a record for the time of year."),
    ("MIDDLE EAST", "Syria suspends Liberation Day celebrations",
     "Damascus suspended Friday's Liberation Day celebrations after four officers, including the navy chief, died on 3 December."),
    ("AMERICAS", "US solar tariffs take effect",
     "US tariffs on polysilicon and solar goods took effect on Friday, including a 15% additional tariff and minimum import prices."),
    ("AFRICA", "African startups pitch in Nairobi",
     "Ten startups from 25 countries were to pitch in Nairobi on Friday, picked from a record 509 applications."),
    ("AFRICA", "Nollywood and Netflix releases land",
     "Lola Shoneyin's Baba Segi's Wives opened in Nigerian cinemas as Netflix released Love Is Blind: South Africa."),
]


def section_color(name):
    return {
        "MIDDLE EAST": RED,
        "EUROPE": NAVY,
        "ASIA-PACIFIC": TEAL,
        "AFRICA": GOLD,
        "AMERICAS": (110, 52, 110),
        "UNITED STATES": (40, 40, 40),
        "BUSINESS, TECH & SPORT": (60, 90, 40),
        "GLOBAL": (0, 88, 88),
    }.get(name, INK)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, leading, fill=INK):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def story_h(draw, headline, deck, head_fnt, head_lead, deck_fnt, deck_lead):
    h = len(wrap(draw, headline, head_fnt, COL_W)) * head_lead
    h += len(wrap(draw, deck, deck_fnt, COL_W)) * deck_lead + 2
    return h + 6


def draw_globe(draw, cx, cy, r):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=NAVY, width=3)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=NAVY,
                 width=2)
    draw.line([cx - r, cy, cx + r, cy], fill=NAVY, width=2)
    draw.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 200, 340,
             fill=NAVY, width=2)
    draw.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 20, 160,
             fill=NAVY, width=2)
    for dx, dy in [(-r // 3, -r // 4), (r // 4, r // 5), (0, -r // 2)]:
        draw.ellipse([cx + dx - 4, cy + dy - 4, cx + dx + 4, cy + dy + 4],
                     fill=RED)


def layout_columns(draw, items, top, bottom, head_fnt, head_lead,
                   deck_fnt, deck_lead):
    """Split the body stories into contiguous column ranges, choosing the
    split points that minimise the tallest column. Returns (cols, fits).
    A section header (21px) is charged at the top of every column and at
    every section change inside a column, matching the draw phase."""
    n = len(items)
    heights = [story_h(draw, h, dk, head_fnt, head_lead, deck_fnt, deck_lead)
               for _, h, dk in items]
    # change[k] = 1 when story k starts a new section after story k-1.
    change = [0] * n
    for k in range(1, n):
        if items[k][0] != items[k - 1][0]:
            change[k] = 1
    pref_h = [0] * (n + 1)
    pref_c = [0] * (n + 1)
    for k in range(n):
        pref_h[k + 1] = pref_h[k] + heights[k]
        pref_c[k + 1] = pref_c[k] + change[k]

    def col_height(i, j):
        # Stories i..j-1 plus one header per section start in the range.
        headers = 1 + (pref_c[j] - pref_c[i + 1])
        return pref_h[j] - pref_h[i] + 21 * headers

    budget = bottom - top
    best = None
    # Brute-force the 3 split points; n is small. Minimise tallest column,
    # then total slack, so the choice is deterministic.
    for a in range(1, n - 2):
        for b in range(a + 1, n - 1):
            for c in range(b + 1, n):
                hs = (col_height(0, a), col_height(a, b),
                      col_height(b, c), col_height(c, n))
                key = (max(hs), sum(hs))
                if best is None or key < best[0]:
                    best = (key, (a, b, c), hs)
    _, (a, b, c), hs = best
    bounds = [0, a, b, c, n]
    cols = [items[bounds[i]:bounds[i + 1]] for i in range(N_COLS)]
    return cols, max(hs) <= budget


def main():
    if not STORIES:
        raise SystemExit("STORIES is empty: fill it from the day's reporting first")
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Nameplate.
    d.text((MARGIN, 18), "ONE DAY IN THE WORLD", font=KICKER, fill=GREY)
    right_kick = "ONE IMAGE  ·  ALL THE NEWS"
    d.text((W - MARGIN, 18), right_kick, font=KICKER, fill=GREY, anchor="ra")
    d.text((W // 2, 30), "The World", font=MASTHEAD, fill=INK, anchor="ma")
    d.rectangle([MARGIN, 104, W - MARGIN, 130], fill=BAR)
    d.text((W // 2, 110), "FRIDAY  4  DECEMBER  2026", font=DATE_FONT,
           fill=PAPER, anchor="ma")

    # Lead story: headline + deck left, globe panel right.
    lead_section, lead_head, lead_deck = STORIES[0]
    lead_w = W - 2 * MARGIN - 230
    d.text((MARGIN, 148), lead_section, font=LEAD_KICK, fill=RED)
    y = draw_wrapped(d, MARGIN, 164, lead_head, LEAD_HEAD, lead_w, 31)
    y = draw_wrapped(d, MARGIN, y + 5, lead_deck, LEAD_DECK, lead_w, 17)
    panel_x = W - MARGIN - 204
    d.rectangle([panel_x, 146, W - MARGIN, 146 + 100], fill=PANEL,
                outline=RULE, width=1)
    d.text((panel_x + 10, 154), "THE DAY IN ONE PAGE", font=KICKER,
           fill=GREY)
    draw_globe(d, panel_x + 102, 146 + 62, 32)
    lead_bottom = max(y, 146 + 100) + 10
    d.line([MARGIN, lead_bottom, W - MARGIN, lead_bottom], fill=INK, width=2)

    body_top = lead_bottom + 10
    foot_y = H - 26
    bottom = foot_y - 12

    # Step the body type down until the page fits. Deterministic. The
    # first step is roomy: a thin morning's page should not look cramped.
    for head_size, head_lead, deck_size, deck_lead in [
            (14, 17, 11, 14), (13, 16, 10, 13), (12, 15, 9, 12),
            (12, 14, 9, 11), (11, 13, 9, 11)]:
        head_fnt = font("LiberationSerif-Bold.ttf", head_size)
        deck_fnt = font("LiberationSans-Regular.ttf", deck_size)
        cols, fits = layout_columns(d, STORIES[1:], body_top, bottom,
                                    head_fnt, head_lead, deck_fnt, deck_lead)
        if fits:
            break

    for ci in range(N_COLS):
        x = MARGIN + ci * (COL_W + COL_GAP)
        y = body_top
        cur_section = None
        for section, headline, deck in cols[ci]:
            if section != cur_section:
                col = section_color(section)
                d.rectangle([x, y + 1, x + 7, y + 10], fill=col)
                d.text((x + 11, y), section, font=SECT, fill=INK)
                d.line([x, y + 14, x + COL_W, y + 14], fill=RULE, width=1)
                y += 21
                cur_section = section
            y = draw_wrapped(d, x, y, headline, head_fnt, COL_W, head_lead)
            y = draw_wrapped(d, x, y + 2, deck, deck_fnt, COL_W, deck_lead,
                             fill=GREY)
            y += 4

    d.line([MARGIN, foot_y - 6, W - MARGIN, foot_y - 6], fill=RULE, width=1)
    d.text((MARGIN, foot_y), "Headlines and decks written from the day's "
           "reporting. Sources in stories.md.", font=FOOT, fill=GREY)
    n = len(STORIES)
    d.text((W - MARGIN, foot_y), f"{n} stories",
           font=FOOT, fill=GREY, anchor="ra")

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, optimize=True)


if __name__ == "__main__":
    main()
