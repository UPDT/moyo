# Draws the four pictures of "The rules in one minute" with the app's own wood and agate stones.
#   python3 tools/rules_pictures.py [path to moyo-app]   -> media/rule-1.webp ... rule-4.webp
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

APP = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "Documents/moyo-app")
ASSETS = APP / "Moyo/Resources/Assets.xcassets"
OUT = Path(__file__).resolve().parent.parent / "media"
S, N = 720, 5                       # picture size, a 5×5 board like the first lessons
CELL = S / (N + 0.6); M = CELL * 0.8
INK = (43, 20, 5)
WOOD = Image.open(ASSETS / "BoardWood.imageset/wood.jpg").convert("RGB")
BLACK = Image.open(ASSETS / "StoneBlack.imageset/black.png").convert("RGBA")
WHITE = Image.open(ASSETS / "StoneWhite.imageset/white.png").convert("RGBA")
ACCENT = (200, 110, 30)

def xy(c, r): return M + c * CELL, M + r * CELL

def board():
    im = WOOD.crop((300, 300, 1300, 1300)).resize((S, S), Image.LANCZOS).convert("RGBA")
    d = ImageDraw.Draw(im)
    w = max(2, int(CELL * 0.035))
    for k in range(N):
        x0, y0 = xy(k, 0); x1, y1 = xy(k, N - 1)
        d.line((x0, y0, x1, y1), fill=INK, width=w)
        x0, y0 = xy(0, k); x1, y1 = xy(N - 1, k)
        d.line((x0, y0, x1, y1), fill=INK, width=w)
    return im

def stone(im, c, r, black, alpha=255, label=None):
    s = int(CELL * 0.96)
    st = (BLACK if black else WHITE).resize((s, s), Image.LANCZOS)
    x, y = xy(c, r)
    sh = Image.new("L", im.size, 0)
    ImageDraw.Draw(sh).ellipse((x - s / 2 + s * .05, y - s / 2 + s * .1, x + s / 2 + s * .05, y + s / 2 + s * .1), fill=int(110 * alpha / 255))
    im.paste((40, 22, 6, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(s / 12)))
    if alpha < 255:
        a = st.getchannel("A").point(lambda v: v * alpha // 255); st.putalpha(a)
    im.alpha_composite(st, (int(x - s / 2), int(y - s / 2)))
    if label:
        d = ImageDraw.Draw(im)
        from PIL import ImageFont
        try: f = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", int(s * .42))
        except OSError: f = ImageFont.load_default()
        d.text((x, y), label, font=f, fill=(255, 255, 255) if black else (20, 20, 20), anchor="mm")

def dot(im, c, r, color=ACCENT, size=.28):
    x, y = xy(c, r); s = CELL * size
    ImageDraw.Draw(im).ellipse((x - s / 2, y - s / 2, x + s / 2, y + s / 2), fill=color)

def ring(im, c, r):
    x, y = xy(c, r); s = CELL * .5
    ImageDraw.Draw(im).ellipse((x - s / 2, y - s / 2, x + s / 2, y + s / 2), outline=ACCENT, width=int(CELL * .07))

def square(im, c, r, black):
    x, y = xy(c, r); s = CELL * .3
    ImageDraw.Draw(im).rectangle((x - s / 2, y - s / 2, x + s / 2, y + s / 2), fill=(25, 25, 28) if black else (245, 243, 238), outline=INK, width=2)

def save(im, n):
    mask = Image.new("L", im.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, S - 1, S - 1), int(S * .05), fill=255)
    out = Image.new("RGBA", im.size, (0, 0, 0, 0)); out.paste(im, (0, 0), mask)
    out.save(OUT / f"rule-{n}.webp", quality=86); print(OUT / f"rule-{n}.webp")

# 1. Take turns: black first, numbered moves.
im = board(); stone(im, 1, 1, True, label="1"); stone(im, 3, 2, False, label="2"); stone(im, 2, 3, True, label="3"); save(im, 1)
# 2. Liberties: one stone and its four breathing points.
im = board(); stone(im, 2, 2, True)
for c, r in ((2, 1), (1, 2), (3, 2), (2, 3)): dot(im, c, r)
save(im, 2)
# 3. Capture: black takes the white stone's last liberty; the white stone comes off.
im = board()
for c, r in ((2, 1), (1, 2), (3, 2)): stone(im, c, r, True)
stone(im, 2, 3, True); ring(im, 2, 3); stone(im, 2, 2, False, alpha=90); save(im, 3)
# 4. Territory: two walls; the empty points behind each are its territory.
im = board()
black = [(1, 0), (1, 1), (1, 2), (1, 3), (1, 4)]; white = [(3, 0), (3, 1), (2, 2), (3, 3), (3, 4)]
for p in black: stone(im, *p, True)
for p in white: stone(im, *p, False)
for r in range(5): square(im, 0, r, True)
for c, r in ((4, 0), (4, 1), (4, 2), (3, 2), (4, 3), (4, 4)): square(im, c, r, False)
save(im, 4)
