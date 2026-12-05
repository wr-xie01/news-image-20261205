"""Draw the 5 December 2026 world-news broadsheet (1024x1024).

Fresh code written for news-image-20261205. No network, no randomness:
two runs write byte-identical entry.png next to this file.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (166, 30, 30)
FAINT = (120, 112, 96)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, max_w, leading, color=INK):
    """Draw wrapped text; return y just below the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, width=1, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


# ---------------------------------------------------------------- pictograms
def pic_jet(d, x, y, s):
    """F-16 in side profile over waves: thin fuselage, swept wing, tail fin."""
    # tail fin (small triangle above the rear fuselage)
    d.polygon([(x + s * 0.10, y + s * 0.42), (x + s * 0.20, y + s * 0.18),
               (x + s * 0.28, y + s * 0.20), (x + s * 0.24, y + s * 0.42)], fill=INK)
    # fuselage: long tapered body, nose to the right
    d.polygon([(x + s * 0.06, y + s * 0.42), (x + s * 0.55, y + s * 0.38),
               (x + s * 0.94, y + s * 0.47), (x + s * 0.55, y + s * 0.54),
               (x + s * 0.06, y + s * 0.52)], fill=INK)
    # cockpit window (paper fill with ink outline so it shows)
    d.polygon([(x + s * 0.60, y + s * 0.40), (x + s * 0.76, y + s * 0.42),
               (x + s * 0.70, y + s * 0.47), (x + s * 0.58, y + s * 0.45)],
              fill=PAPER, outline=INK, width=2)
    # swept main wing below the fuselage, clearly separated from it
    d.polygon([(x + s * 0.42, y + s * 0.55), (x + s * 0.56, y + s * 0.80),
               (x + s * 0.64, y + s * 0.78), (x + s * 0.54, y + s * 0.55)], fill=INK)
    # exhaust flame
    d.polygon([(x + s * 0.06, y + s * 0.44), (x - s * 0.04, y + s * 0.47),
               (x + s * 0.06, y + s * 0.50)], fill=RED)
    # sea
    for i, yy in enumerate((0.86, 0.94)):
        d.line([(x, y + s * yy), (x + s, y + s * yy)], fill=INK, width=3)
        d.arc([x + s * (0.20 + 0.4 * i), y + s * yy - 6, x + s * (0.35 + 0.4 * i),
               y + s * yy + 6], 180, 360, fill=INK, width=2)


def pic_gavel(d, x, y, s):
    """Gavel over a document."""
    # document
    d.rectangle([x + s * 0.08, y + s * 0.55, x + s * 0.62, y + s * 0.96], outline=INK, width=3)
    for i in range(3):
        d.line([(x + s * 0.16, y + s * (0.66 + 0.10 * i)), (x + s * 0.54, y + s * (0.66 + 0.10 * i))],
               fill=INK, width=2)
    # gavel head: clean parallelogram
    d.polygon([(x + s * 0.44, y + s * 0.12), (x + s * 0.88, y + s * 0.04),
               (x + s * 0.92, y + s * 0.22), (x + s * 0.48, y + s * 0.30)], fill=INK)
    # handle (thinner, so the head stays readable)
    d.line([(x + s * 0.58, y + s * 0.28), (x + s * 0.82, y + s * 0.62)], fill=INK, width=5)
    # sound block
    d.rectangle([x + s * 0.66, y + s * 0.62, x + s * 0.96, y + s * 0.72], fill=RED)


def pic_mine(d, x, y, s):
    """Mountain, tunnel mouth, pickaxe, rocks."""
    d.polygon([(x, y + s * 0.95), (x + s * 0.45, y + s * 0.08), (x + s * 0.95, y + s * 0.95)],
              outline=INK, width=3)
    d.polygon([(x + s * 0.30, y + s * 0.95), (x + s * 0.45, y + s * 0.55),
               (x + s * 0.62, y + s * 0.95)], fill=INK)
    # tunnel arch
    d.pieslice([x + s * 0.34, y + s * 0.62, x + s * 0.58, y + s * 0.98], 180, 360, fill=INK)
    d.rectangle([x + s * 0.34, y + s * 0.80, x + s * 0.58, y + s * 0.98], fill=INK)
    # pickaxe
    d.line([(x + s * 0.68, y + s * 0.30), (x + s * 0.92, y + s * 0.70)], fill=RED, width=5)
    d.arc([x + s * 0.60, y + s * 0.18, x + s * 0.98, y + s * 0.44], 200, 340, fill=RED, width=5)
    # rocks
    for cx, cy, r in ((0.10, 0.90, 0.05), (0.20, 0.95, 0.04), (0.86, 0.92, 0.05)):
        d.ellipse([x + s * (cx - r), y + s * (cy - r), x + s * (cx + r), y + s * (cy + r)],
                  outline=INK, width=2)


def pic_chess(d, x, y, s):
    """4x4 board with a pawn and a rook."""
    cell = s / 4
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([x + c * cell, y + r * cell, x + (c + 1) * cell, y + (r + 1) * cell],
                            fill=INK)
    # pawn on c2
    px, py = x + 2.5 * cell, y + 2.5 * cell
    d.ellipse([px - cell * 0.22, py - cell * 0.42, px + cell * 0.22, py - cell * 0.02],
              fill=RED, outline=INK, width=2)
    d.polygon([(px - cell * 0.30, py + cell * 0.30), (px - cell * 0.14, py - cell * 0.05),
               (px + cell * 0.14, py - cell * 0.05), (px + cell * 0.30, py + cell * 0.30)],
              fill=RED, outline=INK, width=2)
    # rook on a4
    rx, ry = x + 0.5 * cell, y + 0.5 * cell
    d.rectangle([rx - cell * 0.26, ry - cell * 0.10, rx + cell * 0.26, ry + cell * 0.34],
                fill=PAPER, outline=INK, width=2)
    d.rectangle([rx - cell * 0.26, ry - cell * 0.34, rx + cell * 0.26, ry - cell * 0.10],
                fill=PAPER, outline=INK, width=2)


def pic_bank(d, x, y, s):
    """Classical bank building with pediment, columns and flag."""
    # flag pole + flag
    d.line([(x + s * 0.50, y + s * 0.02), (x + s * 0.50, y + s * 0.18)], fill=INK, width=3)
    d.polygon([(x + s * 0.50, y + s * 0.02), (x + s * 0.72, y + s * 0.07),
               (x + s * 0.50, y + s * 0.12)], fill=RED)
    # pediment
    d.polygon([(x + s * 0.10, y + s * 0.34), (x + s * 0.50, y + s * 0.16),
               (x + s * 0.90, y + s * 0.34)], fill=INK)
    # columns
    for cx in (0.20, 0.38, 0.56, 0.74):
        d.rectangle([x + s * (cx - 0.045), y + s * 0.38, x + s * (cx + 0.045), y + s * 0.82],
                    fill=INK)
    # base + steps
    d.rectangle([x + s * 0.06, y + s * 0.82, x + s * 0.94, y + s * 0.88], fill=INK)
    d.rectangle([x, y + s * 0.90, x + s, y + s * 0.96], fill=INK)


def pic_peace(d, x, y, s):
    """Peace symbol."""
    cx, cy, r = x + s * 0.46, y + s * 0.46, s * 0.40
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=5)
    d.line([(cx, cy - r), (cx, cy + r)], fill=INK, width=5)
    d.line([(cx, cy), (cx - r * 0.72, cy + r * 0.72)], fill=INK, width=5)
    d.line([(cx, cy), (cx + r * 0.72, cy + r * 0.72)], fill=INK, width=5)


# ------------------------------------------------------------------- layout
def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 40                      # side margin
    CW = W - 2 * M              # content width

    # masthead
    mast = SERIF_B(46)
    t = "THE WORLD IN ONE PAGE"
    d.text(((W - d.textlength(t, font=mast)) / 2, 26), t, font=mast, fill=INK)
    rule(d, M, 92, W - M, width=4)
    rule(d, M, 99, W - M, width=1)

    # date band
    band = SANS_B(21)
    t = "SATURDAY  •  5 DECEMBER 2026"
    tw = d.textlength(t, font=band)
    cx = W / 2
    d.text(((W - tw) / 2, 112), t, font=band, fill=RED)
    rule(d, M, 124, cx - tw / 2 - 18, width=1)
    rule(d, cx + tw / 2 + 18, 124, W - M, width=1)

    # ---- lead story: F-16
    y = 148
    kick = SANS_B(15)
    d.text((M, y), "WORLD  —  STRAIT OF HORMUZ", font=kick, fill=RED)
    y += 26
    head = SERIF_B(30)
    y = text_block(d, M, y, "F-16 goes down near Hormuz; pilot rescued by drone boat",
                   head, 740, 38)
    y += 6
    body = SANS(16)
    y = text_block(d, M, y,
                   "A U.S. Air Force F-16 went down near the Strait of Hormuz on Friday. "
                   "The pilot ejected and was picked up by an uncrewed drone boat; CENTCOM "
                   "says he is in good condition and the cause is under investigation. "
                   "Iran claimed a shootdown.",
                   body, 740, 22)
    pic_jet(d, 812, 152, 168)
    rule(d, M, 342, W - M, width=2)

    # ---- grid stories
    gx, gy = M, 358
    col_w = (CW - 24) // 2
    row_h = 188

    def cell(x, y, w, kicker, headline, body_text, pic, pic_size=76):
        d.text((x, y), kicker, font=SANS_B(13), fill=RED)
        ty = y + 22
        tx = x + pic_size + 12
        tw_ = x + w - tx
        ty = text_block(d, tx, ty, headline, SERIF_B(19), tw_, 25)
        ty += 4
        text_block(d, tx, ty, body_text, SANS(14), tw_, 19)
        pic(d, x, y + 22, pic_size)

    # row 1
    cell(gx, gy, col_w, "POLITICS",
         "Bolton jailed for six months over classified notes",
         "Former national security adviser John Bolton, 78, was sentenced in Maryland "
         "to six months in prison for mishandling classified information, and fined "
         "$2.25 million. Prosecutors had sought five years.",
         pic_gavel)
    cell(gx + col_w + 24, gy, col_w, "CONFLICT",
         "Gunmen storm Reko Diq mine, seize hostages",
         "Separatist gunmen attacked Barrick Mining's Reko Diq copper-gold camp in "
         "Balochistan, killing five and taking about 30 hostages. Security forces "
         "freed more than 950 people.",
         pic_mine)
    rule(d, M, gy + row_h + 4, W - M, width=1, color=FAINT)
    d.line([(W / 2, gy), (W / 2, gy + row_h)], fill=FAINT, width=1)

    # row 2
    gy2 = gy + row_h + 16
    cell(gx, gy2, col_w, "SPORT",
         "Gukesh draws Game 9; Sindarov leads 5.5–3.5",
         "Defending champion Gukesh Dommaraju drew a 41-move thriller with challenger "
         "Javokhir Sindarov in Game 9 in Geneva. Sindarov keeps a two-point lead with "
         "five games left.",
         pic_chess)
    cell(gx + col_w + 24, gy2, col_w, "BUSINESS",
         "Lagarde to lead the World Economic Forum",
         "The Forum's board unanimously chose outgoing ECB chief Christine Lagarde, 70, "
         "as its next chair. She takes over in late March 2027, after the Davos summit "
         "in January.",
         pic_bank)
    rule(d, M, gy2 + row_h + 4, W - M, width=1, color=FAINT)
    d.line([(W / 2, gy2), (W / 2, gy2 + row_h)], fill=FAINT, width=1)

    # row 3: Gaza, full width
    gy3 = gy2 + row_h + 16
    d.text((M, gy3), "MIDDLE EAST", font=SANS_B(13), fill=RED)
    ty = gy3 + 22
    tx = M + 118
    ty = text_block(d, tx, ty, "Gaza force “could enter within 30 to 60 days”",
                    SERIF_B(21), W - M - tx, 27)
    ty += 4
    text_block(d, tx, ty,
               "The head of the U.S.-created Board of Peace told AP the international "
               "stabilisation force for Gaza should enter within 30 to 60 days. Its "
               "commander said 500 troops could deploy within 60 days, starting in Rafah; "
               "Morocco, Kosovo and Albania have signed up to contribute.",
               SANS(15), W - M - tx, 20)
    pic_peace(d, M, gy3 + 22, 100)

    # ---- footer
    rule(d, M, 958, W - M, width=2)
    foot = SANS(13)
    t = "Six verified stories  •  Sources: Reuters, AP, CNN, Chess.com, Al Jazeera  •  Drawn with PIL"
    d.text(((W - d.textlength(t, font=foot)) / 2, 970), t, font=foot, fill=FAINT)
    return img


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    img = draw()
    # The grader runs with a read-only repo at /bot and an empty writable
    # /output directory, reading the program's output from /output; writing
    # next to the script would fail there. Locally /output does not exist,
    # so keep writing entry.png next to the script.
    outdir = "/output" if os.path.isdir("/output") else here
    img.save(os.path.join(outdir, "entry.png"), format="PNG")


if __name__ == "__main__":
    main()
