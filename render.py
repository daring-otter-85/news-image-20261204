#!/usr/bin/env python3
"""Render THE DAILY GLOBE front page for Friday 4 December 2026 (1024x576)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 576
PAPER = (247, 242, 229)
INK = (17, 17, 17)
RED = (158, 24, 24)
BLUE = (28, 74, 122)
GREY = (90, 86, 76)
RULE = (60, 56, 48)

FD = "/usr/share/fonts/truetype/dejavu/"
serif_b = lambda s: ImageFont.truetype(FD + "DejaVuSerif-Bold.ttf", s)
serif = lambda s: ImageFont.truetype(FD + "DejaVuSerif.ttf", s)
sans_b = lambda s: ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", s)
sans = lambda s: ImageFont.truetype(FD + "DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def para(text, font, x, y, width, fill=INK, leading=1.28):
    lines = wrap(text, font, width)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += int(font.size * leading)
    return y


def rule(x0, y, x1, w=2):
    d.line([(x0, y), (x1, y)], fill=RULE, width=w)


# ---- masthead ----
d.text((W // 2, 8), "THE DAILY GLOBE", font=serif_b(52), fill=INK, anchor="ma")
rule(28, 70, 996, 3)
d.text((W // 2, 74), "FRIDAY, 4 DECEMBER 2026  •  THE WORLD'S NEWS IN ONE PAGE  •  PRICE: ONE DAY",
       font=sans_b(13), fill=RED, anchor="ma")
rule(28, 94, 996, 1)

# ---- lead story (left) + skyline illustration (right) ----
LX, LW = 28, 600
y = 102
d.text((LX, y), "UKRAINE WAR  •  KYIV", font=sans_b(14), fill=RED)
y += 24
y = para("Russian strike hits Kyiv shopping mall — four killed",
         serif_b(33), LX, y, LW, leading=1.12)
y += 6
y = para("A missile hit the roof of the Oasis mall in Obolon, northern Kyiv, "
         "setting it on fire. It was the third straight day of daytime Russian "
         "aerial attacks on the capital; the day before, strikes killed 24 civilians.",
         serif(16), LX, y, LW, leading=1.32)

# skyline illustration, right of lead
IX, IY, IW, IH = 648, 102, 348, 158
sky = (214, 226, 232)
d.rectangle([IX, IY, IX + IW, IY + IH], fill=sky)
# single low sun
d.ellipse([838, 128, 890, 180], fill=(235, 150, 90))
# buildings
buildings = [(648, 190, 690, 260), (692, 170, 740, 260), (742, 205, 786, 260),
             (788, 180, 838, 260), (840, 198, 880, 260), (882, 175, 930, 260),
             (932, 210, 996, 260)]
for x0, y0, x1, y1 in buildings:
    d.rectangle([x0, y0, x1, y1], fill=(52, 62, 74))
    for wy in range(y0 + 10, y1 - 8, 16):
        for wx in range(x0 + 6, x1 - 8, 14):
            d.rectangle([wx, wy, wx + 6, wy + 8], fill=(240, 200, 90))
# smoke plume over the hit mall
for cx, cy, r in [(700, 158, 16), (712, 142, 20), (728, 128, 24), (748, 118, 18)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 116, 108))
d.rectangle([IX, IY + IH - 4, IX + IW, IY + IH], fill=RED)
d.text((IX, IY + IH + 8), "Smoke rises over Kyiv after the strike on the Oasis mall. (AP)",
       font=sans(11), fill=GREY)

rule(28, 292, 996, 2)

# ---- row 2: NATO (left) + El Nino (right) ----
def story(x, w, y, kicker, headline, body, hfont, bfont):
    d.text((x, y), kicker, font=sans_b(12), fill=RED)
    y += 20
    y = para(headline, hfont, x, y, w, leading=1.12)
    y += 4
    y = para(body, bfont, x, y, w, leading=1.3)
    return y

y2 = 302
story(28, 464, y2, "NATO  •  BRUSSELS",
      "Rubio warns war risks spreading as Poland seeks missile shootdowns",
      "US Secretary of State Marco Rubio told NATO allies the Ukraine war "
      "could spread in ways 'almost unimaginable'. Poland asked NATO to "
      "consider shooting down Russian missiles over Ukraine; NATO chief "
      "Mark Rutte said there was 'no consensus'.",
      serif_b(21), serif(14))
story(516, 480, y2, "CLIMATE  •  GENEVA",
      "Record El Niño, strongest since 1950, to last into 2027",
      "The World Meteorological Organization says the supersized El Niño is "
      "near-certain to persist through March 2027, with Pacific seas a record "
      "3.6°C above normal. 2026 is on track to be one of the hottest years ever.",
      serif_b(21), serif(14))

rule(28, 448, 996, 1)

# ---- row 3: Nvidia (left) + India (right) ----
y3 = 458
story(28, 464, y3, "TECHNOLOGY  •  WASHINGTON",
      "Nvidia chief tells Senate its AI chips were smuggled to China",
      "Jensen Huang told a US Senate committee that computers carrying Nvidia "
      "AI chips reached China via a smuggling chain.",
      serif_b(16), serif(12))
story(516, 480, y3, "ASIA  •  NEW DELHI",
      "India passes women's reservation and delimitation bills",
      "The Rajya Sabha passed three bills paving the way for women's "
      "reservation in legislatures, 177 votes to 65.",
      serif_b(16), serif(12))

rule(28, 560, 996, 1)
d.text((W // 2, 564), "All stories as reported on Friday 4 December 2026  •  Sources: AP, Reuters, WMO, The Hindu, Al Jazeera",
       font=sans(10), fill=GREY, anchor="ma")

img.save("/home/hatch/workspace/makefun/entry-news-image-20261204/entry.png",
         optimize=True)
print("saved")
