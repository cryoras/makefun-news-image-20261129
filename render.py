#!/usr/bin/env python3
"""Original PIL artwork. No network, random numbers, or clock reads."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
PAPER = (250, 247, 238)
INK = (26, 26, 26)
RED = (178, 34, 34)
NAVY = (24, 48, 84)
GOLD = (184, 152, 87)
RULE = (173, 166, 149)
TINT = (237, 232, 218)
SCALE = 2


def font(size, face="Serif-Bold"):
    return ImageFont.truetype(str(ROOT / "assets" / "fonts" /
                                f"Liberation{face}.ttf"), size * SCALE)


class Page:
    def __init__(self):
        self.image = Image.new("RGB", (1024 * SCALE, 1024 * SCALE), PAPER)
        self.draw = ImageDraw.Draw(self.image)
        self.text_boxes = []

    def rect(self, box, fill, outline=None, width=1):
        self.draw.rectangle(tuple(round(v * SCALE) for v in box), fill=fill,
                            outline=outline, width=round(width * SCALE))

    def line(self, points, fill=INK, width=1):
        self.draw.line([(round(x * SCALE), round(y * SCALE)) for x, y in points],
                       fill=fill, width=round(width * SCALE))

    def poly(self, points, fill=INK):
        self.draw.polygon([(round(x * SCALE), round(y * SCALE)) for x, y in points], fill=fill)

    def ellipse(self, box, fill=None, outline=INK, width=1):
        self.draw.ellipse(tuple(round(v * SCALE) for v in box), fill=fill,
                          outline=outline, width=round(width * SCALE))

    def text(self, xy, text, size, face="Serif-Bold", fill=INK, anchor="lt"):
        x, y = xy
        f = font(size, face)
        box = self.draw.textbbox((x * SCALE, y * SCALE), text, font=f, anchor=anchor)
        if box[0] < 0 or box[1] < 0 or box[2] > 1024 * SCALE or box[3] > 1024 * SCALE:
            raise ValueError(f"Text leaves canvas: {text}")
        self.text_boxes.append((tuple(v / SCALE for v in box), text))
        self.draw.text((round(x * SCALE), round(y * SCALE)), text, font=f,
                       fill=fill, anchor=anchor)

    def wrapped(self, xy, text, width, size, leading, face="Serif-Regular", fill=INK):
        x, y = xy
        f = font(size, face)
        for paragraph in text.split("\n"):
            current = ""
            for word in paragraph.split():
                trial = f"{current} {word}".strip()
                if self.draw.textlength(trial, font=f) > width * SCALE and current:
                    self.text((x, y), current, size, face, fill)
                    y += leading
                    current = word
                else:
                    current = trial
            if current:
                if self.draw.textlength(current, font=f) > width * SCALE:
                    raise ValueError(f"Word too wide: {current}")
                self.text((x, y), current, size, face, fill)
                y += leading
        return y


def diagram(p):
    """Editorial schematic; does not assert a location for an unverified ship."""
    p.rect((665, 191, 988, 466), TINT)
    p.poly([(665, 191), (988, 191), (988, 274), (922, 272), (885, 294),
            (850, 286), (822, 310), (789, 296), (751, 283), (715, 263), (665, 258)], NAVY)
    p.poly([(665, 351), (711, 352), (742, 337), (771, 342), (797, 326),
            (816, 336), (804, 355), (837, 383), (878, 391), (912, 419),
            (988, 430), (988, 466), (665, 466)], NAVY)
    # Engraved hatching, clipped to two safe rectangles inside the land.
    for x in range(670, 958, 15):
        p.line([(x, 193), (x + 27, 221)], (91, 110, 132), 0.6)
        p.line([(x, 437), (x + 27, 464)], (91, 110, 132), 0.6)
    p.text((824, 229), "IRAN", 29, "Sans-Bold", PAPER, "mt")
    p.text((862, 402), "OMAN", 24, "Sans-Bold", PAPER, "mt")
    # Broken route only denotes a shipping passage, not a tracked vessel.
    for x, y in [(686, 307), (710, 313), (734, 319), (758, 322),
                 (782, 315), (806, 314), (830, 322), (854, 333), (878, 344), (902, 354), (926, 365)]:
        p.line([(x, y), (x + 12, y + 3)], RED, 2)
    p.ellipse((779, 294, 823, 338), outline=RED, width=3)
    p.line([(801, 294), (850, 281)], RED, 1)
    p.text((970, 302), "HORMUZ", 22, "Sans-Bold", NAVY, "rt")
    # PAPER keeps the Gulf label legible against the navy water polygon.
    p.text((682, 365), "GULF", 20, "Sans-Bold", PAPER)
    p.text((827, 451), "SCHEMATIC / NOT A SHIP TRACK", 12, "Sans-Bold", PAPER, "mt")


def medal(p, x, y):
    p.poly([(x - 26, y), (x - 3, y), (x + 11, y + 41), (x - 5, y + 49)], RED)
    p.poly([(x + 3, y), (x + 26, y), (x + 5, y + 49), (x - 11, y + 41)], NAVY)
    p.ellipse((x - 22, y + 36, x + 22, y + 80), GOLD, GOLD, 2)
    p.line([(x - 13, y + 58), (x + 13, y + 58)], PAPER, 4)
    p.line([(x, y + 45), (x, y + 71)], PAPER, 4)


def ballot(p, x, y):
    """Small ballot-box mark for the Spanish election story."""
    p.rect((x, y + 18, x + 70, y + 70), TINT, NAVY, 3)
    p.rect((x + 17, y, x + 53, y + 24), PAPER, NAVY, 3)
    p.line([(x + 35, y + 4), (x + 35, y + 31)], RED, 4)
    p.line([(x + 18, y + 47), (x + 30, y + 59), (x + 53, y + 35)], RED, 4)


def burst(p, x, y):
    """Abstract impact mark; it is an editorial symbol, not a casualty map."""
    p.ellipse((x - 15, y - 15, x + 15, y + 15), RED, RED)
    for dx, dy in [(-36, 0), (36, 0), (0, -36), (0, 36), (-25, -25), (25, 25)]:
        p.line([(x, y), (x + dx, y + dy)], NAVY, 4)


def runner(p, x, y):
    p.ellipse((x, y, x + 16, y + 16), RED, RED)
    p.line([(x + 6, y + 24), (x - 5, y + 46), (x + 14, y + 58), (x + 3, y + 79)], INK, 6)
    p.line([(x - 4, y + 43), (x - 22, y + 62), (x - 38, y + 61)], INK, 6)
    p.line([(x + 3, y + 28), (x + 22, y + 39), (x + 32, y + 27)], INK, 5)
    p.line([(x + 1, y + 29), (x - 15, y + 23), (x - 24, y + 34)], INK, 5)


def render(path):
    p = Page()
    p.rect((0, 0, 1024, 132), INK)
    p.text((512, 18), "THE WORLD IN ONE DAY", 62, fill=PAPER, anchor="mt")
    p.text((512, 91), "SUNDAY 29 NOVEMBER 2026", 34, "Sans-Bold", GOLD, "mt")
    p.text((36, 149), "COMPLETE EDITION", 18, "Sans-Bold", RED)
    p.text((988, 149), "SEVEN REPORTS • SIX REGIONS", 18, "Sans-Bold", NAVY, "rt")
    p.line([(36, 177), (988, 177)], INK, 3)

    p.text((36, 195), "GLOBAL ENERGY / OPEC+", 20, "Sans-Bold", RED)
    y = p.wrapped((36, 229), "OPEC+ leaves\n2027 plan open", 605, 59, 61, "Serif-Bold")
    y = p.wrapped((36, y + 13), "Seven core members warn attacks and disrupted sea routes raise volatility; no 2027 quotas are published.", 594, 28, 32)
    p.text((36, 448), "ENERGY SECURITY WARNING • NO NEW 2027 QUOTAS", 16, "Sans-Bold", RED)
    diagram(p)
    p.line([(36, 483), (988, 483)], INK, 3)

    p.text((36, 503), "SPAIN / ELECTION", 20, "Sans-Bold", RED)
    y = p.wrapped((36, 537), "Spain swings\nright", 450, 44, 45, "Serif-Bold")
    y = p.wrapped((36, y + 9), "PP + Vox clear a majority; Sánchez concedes after Sunday's vote.", 406, 27, 31)
    ballot(p, 424, 629)
    if y > 746:
        raise ValueError("England panel overflow")
    p.line([(512, 505), (512, 734)], RULE)
    p.text((539, 503), "UKRAINE / WAR", 20, "Sans-Bold", RED)
    y = p.wrapped((539, 537), "Russian strikes\nkill at least five", 449, 44, 45, "Serif-Bold")
    y = p.wrapped((539, y + 9), "Deadly attacks hit Vinnytsia, Odesa and Zaporizhzhia.", 365, 27, 31)
    burst(p, 934, 671)
    if y > 746:
        raise ValueError("Sydney panel overflow")
    p.line([(36, 753), (988, 753)], INK, 2)

    columns = [24, 268, 512, 756]
    p.line([(256, 774), (256, 961)], RULE)
    p.line([(500, 774), (500, 961)], RULE)
    p.line([(744, 774), (744, 961)], RULE)
    briefs = [
        ("DRC / HEALTH", "Ebola toll\npasses 6,000", "Official count crosses 6,000 as health workers face attacks."),
        ("PAKISTAN / SAUDI", "Pakistan to\nreinforce Saudi", "Army announces an undisclosed deployment under its defence pact."),
        ("TWICKENHAM / RUGBY", "France wins\nfirst Nations final", "Last-play try seals 40–34 over South Africa."),
        ("AUSTRALIA / BONDI", "Bondi hero\nhonoured", "Ahmed Al-Ahmed receives Australia's Cross of Valour."),
    ]
    for x, (kicker, headline, deck) in zip(columns, briefs):
        p.text((x, 775), kicker, 14, "Sans-Bold", NAVY)
        y = p.wrapped((x, 805), headline, 220, 27, 29, "Serif-Bold")
        y = p.wrapped((x, y + 8), deck, 220, 20, 23)
        if y > 976:
            raise ValueError(f"Brief overflow: {headline}: {y}")

    p.rect((0, 982, 1024, 1024), INK)
    p.text((512, 989), "SOURCES: OPEC • AP • REUTERS • EFE • UKRINFORM • KYIV INDEPENDENT", 13, "Sans-Bold", PAPER, "mt")
    p.text((512, 1007), "AFP • ABC AUSTRALIA     |     FULL SOURCE NOTES IN REPOSITORY", 12, "Sans-Bold", PAPER, "mt")
    p.image = p.image.resize((1024, 1024), Image.Resampling.LANCZOS)
    p.image.save(path, "PNG", optimize=True)
    print(f"Rendered {path}: {len(p.text_boxes)} text lines; all inside canvas")


if __name__ == "__main__":
    render(ROOT / "entry.png")
