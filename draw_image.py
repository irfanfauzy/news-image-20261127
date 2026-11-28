#!/usr/bin/env python3
"""Draw the news-image-20261127 front page (1024x1024, PIL only).

A newspaper front page for Friday 27 November 2026: masthead, one wide
lead story, a row of three stories, and a bottom row of two stories.
All six stories were verified against Reuters / BBC / CNN reporting on
27 November 2026 (see SOURCES.md). Deterministic: fixed fonts, fixed
layout, no randomness, no timestamps, no network.
"""
from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
BG = (246, 242, 233)        # newsprint
INK = (20, 20, 20)
ACCENT = (170, 30, 30)      # masthead red
MUTED = (105, 100, 90)
CARD = (255, 255, 255)
NAVY = (30, 70, 130)
FLAME = (210, 105, 25)
GOLD = (195, 140, 30)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def serif_bold(n):
    return ImageFont.truetype(FONT_DIR + "DejaVuSerif-Bold.ttf", n)


def serif(n):
    return ImageFont.truetype(FONT_DIR + "DejaVuSerif.ttf", n)


def sans_bold(n):
    return ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", n)


def sans(n):
    return ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", n)


def flow(draw, text, font, max_w):
    """Greedy word wrap; returns the lines that fit max_w pixels."""
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


# --- small pictograms, one per story -------------------------------------

def pic_flame(draw, x, y, s):
    draw.polygon([(x + s * .5, y), (x + s * .88, y + s * .5),
                  (x + s * .95, y + s * .78), (x + s * .68, y + s),
                  (x + s * .32, y + s), (x + s * .05, y + s * .78),
                  (x + s * .12, y + s * .5)], fill=FLAME)
    draw.polygon([(x + s * .5, y + s * .48), (x + s * .66, y + s * .72),
                  (x + s * .54, y + s * .88), (x + s * .4, y + s * .86),
                  (x + s * .34, y + s * .72)], fill=GOLD)


def pic_columns(draw, x, y, s):
    # EU summit: a table with pillars (parliament / summit table).
    draw.rectangle([x, y + s * .16, x + s, y + s * .28], fill=NAVY)
    for i in range(3):
        cx = x + s * (.18 + i * .32)
        draw.rectangle([cx, y + s * .34, cx + s * .12, y + s * .82],
                       fill=NAVY)
    draw.rectangle([x, y + s * .82, x + s, y + s * .94], fill=NAVY)


def pic_lock(draw, x, y, s):
    # cyber breach: a padlock, cracked open.
    draw.rounded_rectangle([x + s * .14, y + s * .42, x + s * .86, y + s * .95],
                           radius=6, outline=INK, width=3, fill=CARD)
    draw.arc([x + s * .24, y + s * .08, x + s * .76, y + s * .55],
             180, 330, fill=INK, width=4)
    draw.line([(x + s * .72, y + s * .12), (x + s * .86, y + s * .02)],
              fill=ACCENT, width=4)
    draw.ellipse([x + s * .44, y + s * .6, x + s * .56, y + s * .72],
                 fill=INK)
    draw.line([(x + s * .5, y + s * .7), (x + s * .5, y + s * .84)],
              fill=INK, width=3)


def pic_storm(draw, x, y, s):
    # storm cloud with rain and a lightning bolt.
    draw.ellipse([x + s * .08, y + s * .28, x + s * .5, y + s * .6],
                 fill=MUTED)
    draw.ellipse([x + s * .4, y + s * .18, x + s * .82, y + s * .55],
                 fill=MUTED)
    draw.ellipse([x + s * .28, y + s * .36, x + s * .72, y + s * .66],
                 fill=(130, 125, 115))
    draw.polygon([(x + s * .52, y + s * .58), (x + s * .38, y + s * .86),
                  (x + s * .5, y + s * .86), (x + s * .42, y + s),
                  (x + s * .62, y + s * .7), (x + s * .5, y + s * .7)],
                 fill=GOLD)
    for i, rx in enumerate((.18, .42, .66)):
        draw.line([(x + s * rx, y + s * .78), (x + s * rx, y + s * .92)],
                  fill=NAVY, width=3)


def pic_boat(draw, x, y, s):
    # migrant boat on waves.
    draw.polygon([(x + s * .05, y + s * .5), (x + s * .95, y + s * .5),
                  (x + s * .8, y + s * .78), (x + s * .2, y + s * .78)],
                 fill=NAVY)
    draw.line([(x + s * .5, y + s * .08), (x + s * .5, y + s * .5)],
              fill=INK, width=3)
    draw.polygon([(x + s * .5, y + s * .08), (x + s * .78, y + s * .22),
                  (x + s * .5, y + s * .34)], fill=ACCENT)
    for wy in (.88, .96):
        draw.arc([x, y + s * wy - 4, x + s, y + s * wy + 8], 0, 180,
                 fill=NAVY, width=2)


def pic_anchor(draw, x, y, s):
    # warship turning back: an anchor.
    draw.ellipse([x + s * .36, y + s * .06, x + s * .64, y + s * .3],
                 outline=INK, width=3)
    draw.line([(x + s * .5, y + s * .18), (x + s * .5, y + s * .92)],
              fill=INK, width=4)
    draw.line([(x + s * .3, y + s * .34), (x + s * .7, y + s * .34)],
              fill=INK, width=4)
    draw.arc([x + s * .1, y + s * .55, x + s * .9, y + s * .98], 0, 180,
             fill=INK, width=4)
    draw.polygon([(x + s * .06, y + s * .62), (x + s * .2, y + s * .56),
                  (x + s * .18, y + s * .74)], fill=INK)
    draw.polygon([(x + s * .94, y + s * .62), (x + s * .8, y + s * .56),
                  (x + s * .82, y + s * .74)], fill=INK)


PICS = {"flame": pic_flame, "columns": pic_columns, "lock": pic_lock,
        "storm": pic_storm, "boat": pic_boat, "anchor": pic_anchor}

STORIES = [
    dict(tag="MIDDLE EAST  ·  JAZAN, SAUDI ARABIA", pic="flame",
         head="Houthi strike on Saudi refinery kills worker; oil nears $97",
         body="A projectile hit Saudi Aramco's Jazan refinery on Thursday, "
              "killing a Nepali worker and halting some operations. It is "
              "the third Saudi refinery attacked in five days, after Rabigh "
              "and Ras Tanura, and Brent crude climbed on supply fears."),
    dict(tag="EUROPE  ·  BRUSSELS", pic="columns",
         head="EU summit ends with no deal on budget or Ukraine loan",
         body="EU leaders failed to bridge their splits after marathon "
              "talks, reaching no agreement on the 2028-2034 budget or a "
              "45-billion-euro loan for Ukraine. They will try again in "
              "December."),
    dict(tag="UNITED STATES  ·  CYBER", pic="lock",
         head="Hackers breach US Air Force's Cloud One platform",
         body="Hackers broke into the US Air Force's flagship cloud "
              "computing platform, three people familiar with the matter "
              "said, putting sensitive tactical, personnel and logistics "
              "data at risk."),
    dict(tag="UNITED STATES  ·  THANKSGIVING", pic="storm",
         head="Thanksgiving storm cuts power to 800,000",
         body="High winds and flooding from a severe Thanksgiving storm "
              "knocked out power to more than 800,000 customers on the US "
              "East Coast and forced the Macy's parade to be postponed."),
    dict(tag="EUROPE  ·  CANARY ISLANDS", pic="boat",
         head="Migrant arrivals in Canary Islands break daily record",
         body="Migrant arrivals in Spain's Canary Islands hit a single-day "
              "record, overwhelming rescuers. At least eight people were "
              "found dead on a boat carrying about 100 people."),
    dict(tag="MEDITERRANEAN  ·  LIBYA", pic="anchor",
         head="Russian flotilla bound for Libya turns back after warship sunk",
         body="A convoy of Russian ships carrying military vehicles bound "
              "for Libya turned around in the Mediterranean after Ukrainian "
              "sea drones sank a Russian warship in Benghazi port on 22 "
              "November."),
]


def draw_card(draw, box, story, head_n, body_n, pic_n):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=CARD, outline=INK, width=1)
    pad = 15
    tx = x0 + pad
    text_w = (x1 - x0) - 2 * pad
    y = y0 + 11
    tag_w = text_w - pic_n - 12
    for line in flow(draw, story["tag"], sans_bold(14), tag_w):
        draw.text((tx, y), line, font=sans_bold(14), fill=ACCENT)
        y += 21
    pic_x, pic_y = x1 - pad - pic_n, y0 + 11
    draw.rectangle([pic_x, pic_y, pic_x + pic_n, pic_y + pic_n],
                   outline=MUTED, width=1)
    PICS[story["pic"]](draw, pic_x + 5, pic_y + 5, pic_n - 10)
    head_w = text_w - pic_n - 12
    for line in flow(draw, story["head"], serif_bold(head_n), head_w):
        draw.text((tx, y), line, font=serif_bold(head_n), fill=INK)
        y += head_n + 5
    y = max(y + 3, y0 + 11 + pic_n + 8)
    for line in flow(draw, story["body"], sans(body_n), text_w):
        draw.text((tx, y), line, font=sans(body_n), fill=INK)
        y += body_n + 5
    return y


def main():
    img = Image.new("RGB", (SIZE, SIZE), BG)
    d = ImageDraw.Draw(img)

    # frame
    d.rectangle([12, 12, SIZE - 13, SIZE - 13], outline=INK, width=3)
    d.rectangle([18, 18, SIZE - 19, SIZE - 19], outline=INK, width=1)

    # masthead
    d.text((SIZE // 2, 44), "THE WORLD IN ONE DAY", font=serif_bold(52),
           fill=INK, anchor="mt")
    d.line([(60, 104), (SIZE - 60, 104)], fill=INK, width=2)
    d.text((SIZE // 2, 116), "FRIDAY, 27 NOVEMBER 2026", font=sans_bold(25),
           fill=ACCENT, anchor="mt")
    d.text((SIZE // 2, 150),
           "Six stories that defined the day \u2014 from Jazan to Brussels",
           font=sans(18), fill=MUTED, anchor="mt")
    d.line([(60, 182), (SIZE - 60, 182)], fill=INK, width=2)

    # lead story
    draw_card(d, (30, 194, 994, 392), STORIES[0], 29, 17, 70)

    # row of three
    row3 = [(30, 404, 334, 668), (360, 404, 664, 668), (690, 404, 994, 668)]
    for box, story in zip(row3, STORIES[1:4]):
        draw_card(d, box, story, 21, 15, 52)

    # bottom row of two
    draw_card(d, (30, 680, 502, 962), STORIES[4], 22, 16, 56)
    draw_card(d, (522, 680, 994, 962), STORIES[5], 22, 16, 56)

    # footer
    d.text((SIZE // 2, 984),
           "Sources: Reuters  ·  BBC  ·  CNN  —  full list in SOURCES.md",
           font=sans(14), fill=MUTED, anchor="mt")

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
