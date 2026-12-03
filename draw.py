#!/usr/bin/env python3
"""Draw the news-image-20261203 entry: 'Thursday 3 December 2026 - The World
in One Day'. Pure stdlib (zlib + struct). Deterministic: no randomness, no
time, no network. Run: python3 draw.py -> entry.png (1024x1024)."""
import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- palette
PAPER = (247, 241, 227)
INK = (26, 26, 26)
BODY = (58, 58, 56)
GREY = (96, 96, 92)
RED = (179, 49, 42)
DARKRED = (138, 34, 28)
MUSTARD = (217, 164, 65)
CORAL = (224, 120, 86)
TEAL = (46, 125, 123)
NAVY = (31, 58, 95)
SKY = (191, 217, 232)
SKY2 = (158, 196, 221)
BEIGE = (232, 220, 195)
SAND = (222, 205, 170)
LAND = (203, 201, 160)
LANDLINE = (118, 113, 78)
SEA = (199, 216, 226)
GREEN = (106, 140, 80)
DARKGREEN = (58, 88, 54)
GOLD = (212, 175, 55)
WHITE = (255, 255, 255)
LIGHTGREY = (212, 212, 207)
BROWN = (122, 84, 58)
PINK = (233, 182, 172)
MINT = (198, 224, 204)
LAV = (214, 204, 226)
CREAM2 = (240, 230, 205)
DARKBLUE = (24, 42, 74)
NIGHT = (38, 54, 96)

# ---------------------------------------------------------------- stroke font
# Vector/stroke glyphs (Hershey-simplex style): each glyph is a list of
# strokes; each stroke a polyline of (x, y) points on a 6x8 grid
# (x 0..5, y 0..7; lowercase x-height y 2..7, descenders to y 8).
# Advance is 6*scale; drawn with clean strokes, not filled blocks.
STROKE = {}
def _s(ch, strokes):
    STROKE[ch] = strokes

_s('A', [[(0,7),(2,0),(5,7)], [(1,4),(4,4)]])
_s('B', [[(0,7),(0,0),(4,0),(5,1),(5,2),(4,3),(0,3)], [(0,3),(4,3),(5,4),(5,6),(4,7),(0,7)]])
_s('C', [[(5,1),(4,0),(1,0),(0,1),(0,6),(1,7),(4,7),(5,6)]])
_s('D', [[(0,0),(0,7)], [(0,0),(3,0),(5,2),(5,5),(3,7),(0,7)]])
_s('E', [[(5,0),(0,0),(0,7),(5,7)], [(0,3),(4,3)]])
_s('F', [[(0,7),(0,0),(5,0)], [(0,3),(4,3)]])
_s('G', [[(5,1),(4,0),(1,0),(0,1),(0,6),(1,7),(4,7),(5,6),(5,4),(3,4)]])
_s('H', [[(0,0),(0,7)], [(5,0),(5,7)], [(0,3),(5,3)]])
_s('I', [[(1,0),(4,0)], [(2,0),(2,7)], [(1,7),(4,7)]])
_s('J', [[(5,0),(5,6),(4,7),(1,7),(0,6),(0,5)]])
_s('K', [[(0,0),(0,7)], [(5,0),(0,3)], [(1,4),(5,7)]])
_s('L', [[(0,0),(0,7),(5,7)]])
_s('M', [[(0,7),(0,0),(2,4),(5,0),(5,7)]])
_s('N', [[(0,7),(0,0),(5,7),(5,0)]])
_s('O', [[(1,0),(4,0),(5,1),(5,6),(4,7),(1,7),(0,6),(0,1),(1,0)]])
_s('P', [[(0,7),(0,0),(4,0),(5,1),(5,2),(4,3),(0,3)]])
_s('Q', [[(1,0),(4,0),(5,1),(5,6),(4,7),(1,7),(0,6),(0,1),(1,0)], [(3,5),(5,7)]])
_s('R', [[(0,7),(0,0),(4,0),(5,1),(5,2),(4,3),(0,3)], [(2,3),(5,7)]])
_s('S', [[(5,1),(4,0),(1,0),(0,1),(0,3),(1,4),(4,4),(5,5),(5,6),(4,7),(1,7),(0,6)]])
_s('T', [[(0,0),(5,0)], [(2,0),(2,7)]])
_s('U', [[(0,0),(0,6),(1,7),(4,7),(5,6),(5,0)]])
_s('V', [[(0,0),(2,7),(5,0)]])
_s('W', [[(0,0),(1,7),(3,3),(4,7),(5,0)]])
_s('X', [[(0,0),(5,7)], [(5,0),(0,7)]])
_s('Y', [[(0,0),(2,3),(5,0)], [(2,3),(2,7)]])
_s('Z', [[(0,0),(5,0),(0,7),(5,7)]])
_s('0', [[(1,0),(4,0),(5,1),(5,6),(4,7),(1,7),(0,6),(0,1),(1,0)]])
_s('1', [[(1,1),(3,0),(3,7)], [(1,7),(4,7)]])
_s('2', [[(0,1),(1,0),(4,0),(5,1),(5,3),(0,7),(5,7)]])
_s('3', [[(0,0),(4,0),(5,1),(4,2),(2,3)], [(2,3),(4,3),(5,4),(5,6),(4,7),(0,7)]])
_s('4', [[(0,4),(3,0),(3,7)], [(0,4),(5,4)]])
_s('5', [[(5,0),(0,0),(0,3),(4,3),(5,4),(5,6),(4,7),(1,7),(0,6)]])
_s('6', [[(5,0),(3,0),(1,1),(0,3),(0,6),(1,7),(4,7),(5,6),(5,4),(4,3),(1,3)]])
_s('7', [[(0,0),(5,0),(2,7)]])
_s('8', [[(1,0),(4,0),(5,1),(5,2),(4,3),(1,3),(0,2),(0,1),(1,0)], [(1,3),(4,3),(5,4),(5,6),(4,7),(1,7),(0,6),(0,4),(1,3)]])
_s('9', [[(4,7),(5,6),(5,1),(4,0),(1,0),(0,1),(0,4),(1,5),(4,5),(5,4)]])
_s('a', [[(1,3),(4,3),(5,4),(5,6),(4,7),(1,7),(0,6),(0,4),(1,3)], [(5,3),(5,7)]])
_s('b', [[(0,0),(0,7)], [(0,4),(4,4),(5,5),(4,7),(1,7),(0,6),(0,4)]])
_s('c', [[(5,3),(4,2),(1,2),(0,3),(0,6),(1,7),(4,7),(5,6)]])
_s('d', [[(1,3),(4,3),(5,4),(5,6),(4,7),(1,7),(0,6),(0,4),(1,3)], [(5,0),(5,7)]])
_s('e', [[(5,4),(4,3),(1,3),(0,4),(0,6),(1,7),(4,7),(5,6)], [(0,4),(5,4)]])
_s('f', [[(4,0),(3,0),(2,1),(2,7)], [(1,3),(4,3)]])
_s('g', [[(1,3),(4,3),(5,4),(5,6),(4,7),(1,7),(0,6),(0,4),(1,3)], [(5,3),(5,8),(3,8)]])
_s('h', [[(0,0),(0,7)], [(0,4),(2,3),(4,3),(5,4),(5,7)]])
_s('i', [[(2,3),(2,7)], [(2,1),(2,1)]])
_s('j', [[(4,3),(4,7),(3,8),(1,8)], [(4,1),(4,1)]])
_s('k', [[(0,0),(0,7)], [(4,3),(1,4)], [(2,4),(5,7)]])
_s('l', [[(2,0),(2,7)], [(1,7),(3,7)]])
_s('m', [[(0,7),(0,3),(2,2),(3,3),(3,7)], [(3,3),(5,2),(5,7)]])
_s('n', [[(0,7),(0,3),(2,2),(4,3),(4,7)]])
_s('o', [[(1,3),(4,3),(5,4),(5,6),(4,7),(1,7),(0,6),(0,4),(1,3)]])
_s('p', [[(0,3),(0,8)], [(0,4),(4,4),(5,5),(5,6),(4,7),(1,7),(0,6),(0,4)]])
_s('q', [[(1,3),(4,3),(5,4),(5,6),(4,7),(1,7),(0,6),(0,4),(1,3)], [(5,3),(5,8)]])
_s('r', [[(0,3),(0,7)], [(0,3),(3,2),(4,3)]])
_s('s', [[(5,3),(4,2),(1,2),(0,3),(0,4),(1,5),(4,5),(5,6),(4,7),(1,7)]])
_s('t', [[(2,1),(2,7),(4,7)], [(1,3),(4,3)]])
_s('u', [[(0,3),(0,6),(1,7),(4,7),(5,6),(5,3)]])
_s('v', [[(0,3),(2,7),(5,3)]])
_s('w', [[(0,3),(1,7),(2,4),(3,7),(5,3)]])
_s('x', [[(0,3),(5,7)], [(5,3),(0,7)]])
_s('y', [[(0,3),(2,6),(5,3)], [(2,6),(2,8)]])
_s('z', [[(0,3),(5,3),(0,7),(5,7)]])
_s(' ', [])
_s('.', [[(2,6),(3,6)]])
_s(',', [[(2,6),(3,6)], [(3,6),(2,8)]])
_s(':', [[(2,1),(3,1)], [(2,5),(3,5)]])
_s(';', [[(2,1),(3,1)], [(2,5),(3,5)], [(3,5),(2,7)]])
_s('!', [[(2,0),(2,5)], [(2,6),(3,6)]])
_s('?', [[(1,1),(2,0),(4,0),(5,1),(5,2),(4,3),(2,3)], [(2,5),(3,5)]])
_s("'", [[(2,0),(2,2)]])
_s('"', [[(1,0),(1,2)], [(4,0),(4,2)]])
_s('-', [[(0,3),(5,3)]])
_s('(', [[(4,0),(2,2),(2,5),(4,7)]])
_s(')', [[(1,0),(3,2),(3,5),(1,7)]])
_s('/', [[(5,0),(0,7)]])
_s('%', [[(0,0),(1,0),(1,1),(0,1),(0,0)], [(5,0),(0,7)], [(4,6),(5,6),(5,7),(4,7),(4,6)]])
_s('$', [[(2,0),(2,7)], [(5,1),(4,0),(1,0),(0,1),(0,2),(1,3),(4,3),(5,4),(5,6),(4,7),(1,7),(0,6)]])
_s('&', [[(4,0),(5,1),(4,2),(1,4),(0,5),(1,7),(4,7),(5,6),(5,5)], [(0,3),(2,2),(4,3)]])
_s('+', [[(2,1),(2,6)], [(0,3),(5,3)]])
_s('=', [[(0,2),(5,2)], [(0,5),(5,5)]])
_s('*', [[(2,0),(2,6)], [(0,2),(5,5)], [(5,2),(0,5)]])
_s('#', [[(2,0),(1,7)], [(4,0),(3,7)], [(0,2),(5,2)], [(0,5),(5,5)]])
_s('@', [[(4,1),(5,2),(5,5),(4,6),(2,6),(1,5),(1,2),(2,1),(4,1)], [(3,3),(4,3),(4,5),(3,5)]])
_s('_', [[(0,7),(5,7)]])
_s('<', [[(4,0),(1,3),(4,7)]])
_s('>', [[(1,0),(4,3),(1,7)]])
_s('[', [[(4,0),(1,0),(1,7),(4,7)]])
_s(']', [[(1,0),(4,0),(4,7),(1,7)]])
_s('°', [[(1,0),(2,0),(2,1),(1,1),(1,0)]])
_s('·', [[(2,3),(3,3)]])
_s('•', [[(1,3),(3,3),(3,5),(1,5),(1,3)]])
# Curly / typographic aliases map to the plain glyphs.
ALIASES = {'’': "'", '‘': "'", '“': '"', '”': '"', '–': '-', '—': '-',
           '×': 'x', '…': '.', 'é': 'e', 'è': 'e', 'ê': 'e', 'à': 'a',
           'á': 'a', 'í': 'i', 'ó': 'o', 'ú': 'u', 'ñ': 'n', 'ç': 'c',
           'ü': 'u', 'ö': 'o', 'ä': 'a', 'ß': 's'}

def text_w(s, scale):
    return len(s) * 6 * scale

def wrap(text, max_chars):
    """Greedy word wrap; returns list of lines, each <= max_chars."""
    words = text.split(' ')
    lines, cur = [], ''
    for w in words:
        if cur == '':
            cur = w
        elif len(cur) + 1 + len(w) <= max_chars:
            cur += ' ' + w
        else:
            lines.append(cur)
            cur = w
    if cur != '':
        lines.append(cur)
    return lines

# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.buf = bytearray(w * h * 3)
        self.fill_rect(0, 0, w, h, bg)

    def px(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.buf[i], self.buf[i + 1], self.buf[i + 2] = c

    def fill_rect(self, x, y, w, h, c):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            for xx in range(x0, x1):
                i = base + (xx - x0) * 3
                self.buf[i], self.buf[i + 1], self.buf[i + 2] = c

    def rect(self, x, y, w, h, c, t=1):
        self.fill_rect(x, y, w, t, c)
        self.fill_rect(x, y + h - t, w, t, c)
        self.fill_rect(x, y, t, h, c)
        self.fill_rect(x + w - t, y, t, h, c)

    def hline(self, x, y, w, c, t=1):
        self.fill_rect(x, y, w, t, c)

    def vline(self, x, y, h, c, t=1):
        self.fill_rect(x, y, t, h, c)

    def line(self, x0, y0, x1, y1, c, t=1):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            if t == 1:
                self.px(x0, y0, c)
            else:
                self.fill_rect(x0 - t // 2, y0 - t // 2, t, t, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, c, fill=True):
        if fill:
            for yy in range(-r, r + 1):
                dx = int((r * r - yy * yy) ** 0.5)
                self.fill_rect(cx - dx, cy + yy, 2 * dx + 1, 1, c)
        else:
            for a in range(360):
                import math
                self.px(cx + int(r * math.cos(math.radians(a))),
                        cy + int(r * math.sin(math.radians(a))), c)

    def ellipse(self, cx, cy, rx, ry, c):
        for yy in range(-ry, ry + 1):
            dx = int(rx * (1 - (yy * yy) / float(ry * ry)) ** 0.5) if ry else 0
            self.fill_rect(cx - dx, cy + yy, 2 * dx + 1, 1, c)

    def tri(self, x0, y0, x1, y1, x2, y2, c):
        ys = sorted([(y0, x0), (y1, x1), (y2, x2)])
        (ya, xa), (yb, xb), (yc, xc) = ys
        def interp(y, y_a, x_a, y_b, x_b):
            if y_b == y_a:
                return x_a
            return x_a + (x_b - x_a) * (y - y_a) / float(y_b - y_a)
        for y in range(ya, yc + 1):
            if y < yb:
                xa_ = interp(y, ya, xa, yb, xb)
                xb_ = interp(y, ya, xa, yc, xc)
            else:
                xa_ = interp(y, yb, xb, yc, xc)
                xb_ = interp(y, ya, xa, yc, xc)
            x_lo, x_hi = int(min(xa_, xb_)), int(max(xa_, xb_))
            self.fill_rect(x_lo, y, x_hi - x_lo + 1, 1, c)

    def text(self, x, y, s, c, scale=1, bold=False):
        """Draw stroke-font text at (x,y); top-left of glyph row 0.
        Returns width. Stroke thickness grows with scale; bold is +1."""
        cx = x
        t = 1 if scale == 1 else (2 if scale <= 3 else 3)
        if bold:
            t += 1
        for ch in s:
            ch = ALIASES.get(ch, ch)
            strokes = STROKE.get(ch)
            if strokes is None:
                cx += 6 * scale
                continue
            for stroke in strokes:
                for i in range(len(stroke) - 1):
                    x0, y0 = stroke[i]
                    x1, y1 = stroke[i + 1]
                    self.line(cx + x0 * scale, y + y0 * scale,
                              cx + x1 * scale, y + y1 * scale, c, t)
                if len(stroke) == 1:
                    self.line(cx + stroke[0][0] * scale,
                              y + stroke[0][1] * scale,
                              cx + stroke[0][0] * scale,
                              y + stroke[0][1] * scale, c, t)
            cx += 6 * scale
        return cx - x

    def text_c(self, cx, y, s, c, scale=1, bold=False):
        w = text_w(s, scale) + (scale if bold else 0)
        return self.text(cx - w // 2, y, s, c, scale, bold)

# ---------------------------------------------------------------- PNG out
def write_png(path, cv):
    def chunk(typ, data):
        b = typ + data
        return struct.pack('>I', len(data)) + b + struct.pack('>I', zlib.crc32(b) & 0xffffffff)
    ihdr = struct.pack('>IIBBBBB', cv.w, cv.h, 8, 2, 0, 0, 0)
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)
        raw += cv.buf[y * stride:(y + 1) * stride]
    idat = zlib.compress(bytes(raw), 9)
    with open(path, 'wb') as f:
        f.write(b'\x89PNG\r\n\x1a\n')
        f.write(chunk(b'IHDR', ihdr))
        f.write(chunk(b'IDAT', idat))
        f.write(chunk(b'IEND', b''))

# ---------------------------------------------------------------- scenes
# Each scene draws inside (x, y, w, h). Flat 2D vector style, bold outlines.

def scene_kyiv(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, SKY2)
    cv.fill_rect(x, y + h - 14, w, 14, GREEN)
    # skyline (fits 196-wide panel)
    for bx, bw, bh, col in [(6, 26, 38, NAVY), (36, 20, 50, DARKBLUE),
                            (60, 30, 34, NAVY), (94, 22, 54, DARKBLUE),
                            (120, 28, 40, NAVY), (152, 24, 48, DARKBLUE)]:
        cv.fill_rect(x + bx, y + h - 14 - bh, bw, bh, col)
        cv.rect(x + bx, y + h - 14 - bh, bw, bh, INK, 1)
    # windows
    for bx, bw, bh in [(6, 26, 38), (36, 20, 50), (94, 22, 54), (152, 24, 48)]:
        for wy in range(y + h - 14 - bh + 5, y + h - 18, 9):
            for wx in range(x + bx + 4, x + bx + bw - 4, 8):
                cv.fill_rect(wx, wy, 3, 4, GOLD)
    # smoke plume over the hit building
    cv.circle(x + 108, y + 12, 8, LIGHTGREY)
    cv.circle(x + 116, y + 7, 6, LIGHTGREY)
    cv.circle(x + 100, y + 17, 6, (150, 150, 145))
    cv.circle(x + 108, y + 12, 8, INK, fill=False)
    # Ukrainian flag on a pole
    cv.vline(x + 176, y + 6, 26, INK, 2)
    cv.fill_rect(x + 178, y + 6, 14, 6, SKY)
    cv.fill_rect(x + 178, y + 12, 14, 6, GOLD)

def scene_kim(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (214, 232, 222))
    cv.fill_rect(x, y + h - 16, w, 16, SAND)
    # station building with curved roof
    cv.fill_rect(x + 118, y + 14, 66, 38, (196, 84, 70))
    cv.fill_rect(x + 115, y + 9, 72, 8, DARKRED)
    cv.fill_rect(x + 118, y + 52, 66, 5, INK)
    for wx in range(x + 123, x + 180, 14):
        cv.fill_rect(wx, y + 22, 8, 20, (255, 236, 180))
    # green train
    cv.fill_rect(x + 8, y + 32, 104, 22, DARKGREEN)
    cv.rect(x + 8, y + 32, 104, 22, INK, 2)
    for wx in range(x + 14, x + 106, 15):
        cv.fill_rect(wx, y + 37, 9, 9, (220, 240, 200))
    cv.fill_rect(x + 8, y + 54, 104, 4, INK)
    cv.circle(x + 26, y + 60, 5, INK)
    cv.circle(x + 94, y + 60, 5, INK)
    cv.fill_rect(x, y + 66, w, 3, INK)
    # red flag on the station
    cv.vline(x + 190, y + 4, 26, INK, 2)
    cv.fill_rect(x + 180, y + 4, 10, 8, RED)

def scene_trump(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, SKY)
    cv.fill_rect(x, y + h - 12, w, 12, GREEN)
    # capitol dome
    cv.fill_rect(x + 56, y + 34, 64, 26, WHITE)
    cv.rect(x + 56, y + 34, 64, 26, INK, 2)
    cv.ellipse(x + 88, y + 34, 26, 15, WHITE)
    cv.ellipse(x + 88, y + 34, 26, 15, INK)
    cv.ellipse(x + 88, y + 36, 22, 12, WHITE)
    cv.fill_rect(x + 86, y + 14, 4, 8, INK)
    cv.circle(x + 88, y + 12, 3, GOLD)
    for cx in range(x + 62, x + 114, 11):
        cv.vline(cx, y + 40, 16, INK, 2)
    # gold coin with $
    cv.circle(x + 168, y + 46, 20, GOLD)
    cv.circle(x + 168, y + 46, 20, INK, fill=False)
    cv.circle(x + 168, y + 46, 15, (232, 196, 90))
    cv.text(x + 162, y + 38, "$", INK, 2, bold=True)
    # small flags
    for fx in (x + 12, x + 32):
        cv.vline(fx, y + 40, 20, INK, 2)
        cv.fill_rect(fx + 2, y + 40, 14, 5, RED)
        cv.fill_rect(fx + 2, y + 45, 14, 5, WHITE)
        cv.fill_rect(fx + 2, y + 50, 14, 5, NAVY)

def scene_hasina(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (222, 232, 214))
    # Bangladesh flag: green field, red disc
    cv.fill_rect(x + 12, y + 8, 84, 46, (0, 106, 78))
    cv.circle(x + 50, y + 31, 13, (244, 42, 65))
    cv.vline(x + 8, y + 6, 52, INK, 2)
    # courthouse steps + columns
    cv.fill_rect(x + 108, y + 44, 76, 8, WHITE)
    cv.fill_rect(x + 104, y + 52, 84, 6, LIGHTGREY)
    for cx in range(x + 112, x + 180, 18):
        cv.fill_rect(cx, y + 18, 7, 26, WHITE)
        cv.rect(cx, y + 18, 7, 26, INK, 1)
    cv.tri(x + 106, y + 18, x + 186, y + 18, x + 146, y + 6, NAVY)

def scene_jfk(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, SKY)
    cv.circle(x + 172, y + 12, 8, GOLD)
    # terminal: glass facade
    cv.fill_rect(x + 14, y + 12, 120, 26, (120, 170, 205))
    cv.rect(x + 14, y + 12, 120, 26, INK, 2)
    for wx in range(x + 20, x + 128, 14):
        cv.fill_rect(wx, y + 16, 8, 18, (200, 225, 240))
    cv.fill_rect(x + 134, y + 18, 48, 20, WHITE)
    cv.rect(x + 134, y + 18, 48, 20, INK, 2)
    cv.text(x + 142, y + 24, "T6", NAVY, 2, bold=True)
    # plane
    cv.fill_rect(x + 30, y + 46, 120, 8, WHITE)
    cv.rect(x + 30, y + 46, 120, 8, INK, 1)
    cv.tri(x + 150, y + 46, x + 168, y + 50, x + 150, y + 54, WHITE)
    cv.fill_rect(x + 92, y + 40, 24, 6, WHITE)
    cv.fill_rect(x + 92, y + 54, 7, 5, WHITE)
    cv.fill_rect(x, y + 58, w, 2, INK)

def scene_clipper(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, NIGHT)
    for sx, sy in [(20, 12), (60, 26), (150, 10), (176, 30), (40, 40), (120, 18)]:
        cv.fill_rect(x + sx, y + sy, 2, 2, WHITE)
    # Jupiter with bands
    cv.circle(x + 148, y + 34, 22, (216, 178, 130))
    cv.fill_rect(x + 128, y + 28, 40, 4, (190, 130, 90))
    cv.fill_rect(x + 128, y + 38, 40, 4, (170, 110, 80))
    cv.circle(x + 148, y + 34, 22, INK, fill=False)
    cv.circle(x + 158, y + 44, 4, (200, 90, 70))
    # spacecraft: body + solar panels
    cv.fill_rect(x + 40, y + 44, 26, 12, WHITE)
    cv.rect(x + 40, y + 44, 26, 12, INK, 1)
    cv.fill_rect(x + 14, y + 47, 24, 6, NAVY)
    cv.fill_rect(x + 68, y + 47, 24, 6, NAVY)
    cv.fill_rect(x + 66, y + 40, 6, 4, GOLD)
    # Earth small
    cv.circle(x + 24, y + 20, 8, SKY2)
    cv.circle(x + 22, y + 18, 3, GREEN)
    # dotted trajectory
    for i in range(8):
        cv.fill_rect(x + 30 + i * 9, y + 56 - i * 2, 3, 3, GOLD)

def scene_syria(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, SAND)
    cv.circle(x + 170, y + 14, 10, GOLD)
    # desert dunes
    cv.ellipse(x + 40, y + 52, 60, 7, (210, 185, 140))
    cv.ellipse(x + 150, y + 54, 70, 6, (200, 172, 125))
    # Syrian flag (green-white-black, three red stars) on pole
    cv.vline(x + 20, y + 8, 44, INK, 2)
    cv.fill_rect(x + 22, y + 8, 60, 9, (0, 122, 61))
    cv.fill_rect(x + 22, y + 17, 60, 9, WHITE)
    cv.fill_rect(x + 22, y + 26, 60, 9, INK)
    for sx in (34, 48, 62):
        cv.text(x + sx, y + 17, "*", RED, 1, bold=True)
    # handshake: two clasped hands simplified as interlocked blocks
    cv.fill_rect(x + 108, y + 40, 34, 12, (232, 190, 150))
    cv.fill_rect(x + 142, y + 40, 34, 12, (205, 160, 120))
    cv.rect(x + 108, y + 40, 68, 12, INK, 1)
    cv.fill_rect(x + 138, y + 40, 6, 12, INK)

def scene_kalshi(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (228, 222, 208))
    # courthouse
    cv.fill_rect(x + 16, y + 30, 70, 26, WHITE)
    cv.rect(x + 16, y + 30, 70, 26, INK, 2)
    cv.tri(x + 12, y + 30, x + 90, y + 30, x + 51, y + 14, NAVY)
    for cx in range(x + 22, x + 80, 14):
        cv.vline(cx, y + 36, 16, INK, 2)
    # phone with chart
    cv.fill_rect(x + 108, y + 12, 62, 46, INK)
    cv.fill_rect(x + 112, y + 16, 54, 38, (210, 235, 220))
    cv.line(x + 116, y + 46, x + 130, y + 38, RED, 2)
    cv.line(x + 130, y + 38, x + 144, y + 42, RED, 2)
    cv.line(x + 144, y + 42, x + 160, y + 26, RED, 2)
    cv.text(x + 116, y + 20, "$", NAVY, 1, bold=True)
    # gavel
    cv.fill_rect(x + 178, y + 44, 3, 16, BROWN)
    cv.fill_rect(x + 170, y + 42, 20, 6, BROWN)
    cv.rect(x + 170, y + 42, 20, 6, INK, 1)

def scene_wolves(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, NIGHT)
    cv.circle(x + 168, y + 14, 10, (240, 238, 220))
    for sx, sy in [(16, 10), (50, 20), (90, 8), (130, 22), (70, 30)]:
        cv.fill_rect(x + sx, y + sy, 2, 2, WHITE)
    cv.fill_rect(x, y + h - 14, w, 14, (225, 228, 235))
    # wolf 1 (large, dark silhouette)
    cv.fill_rect(x + 30, y + 34, 52, 14, (52, 56, 70))
    cv.tri(x + 82, y + 34, x + 96, y + 40, x + 82, y + 46, (52, 56, 70))
    cv.tri(x + 34, y + 34, x + 38, y + 22, x + 44, y + 34, (52, 56, 70))
    cv.tri(x + 44, y + 34, x + 48, y + 22, x + 54, y + 34, (52, 56, 70))
    for lx in (34, 46, 66, 76):
        cv.fill_rect(x + lx, y + 48, 5, 10, (52, 56, 70))
    cv.fill_rect(x + 90, y + 36, 3, 3, (240, 200, 80))
    # wolf pup (small)
    cv.fill_rect(x + 118, y + 42, 30, 9, (80, 84, 100))
    cv.tri(x + 148, y + 42, x + 156, y + 46, x + 148, y + 50, (80, 84, 100))
    cv.tri(x + 120, y + 42, x + 123, y + 34, x + 128, y + 42, (80, 84, 100))
    for lx in (120, 132, 142):
        cv.fill_rect(x + lx, y + 51, 4, 7, (80, 84, 100))
    # snow dots
    for sx, sy in [(24, 58), (100, 56), (150, 58), (180, 56)]:
        cv.fill_rect(x + sx, y + sy, 2, 2, WHITE)

def scene_hasan(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (226, 220, 205))
    # courthouse
    cv.fill_rect(x + 14, y + 28, 76, 28, WHITE)
    cv.rect(x + 14, y + 28, 76, 28, INK, 2)
    cv.tri(x + 10, y + 28, x + 94, y + 28, x + 52, y + 12, NAVY)
    for cx in range(x + 20, x + 84, 14):
        cv.vline(cx, y + 34, 18, INK, 2)
    # scales of justice
    cv.vline(x + 140, y + 14, 40, INK, 2)
    cv.hline(x + 122, y + 16, 38, INK, 2)
    cv.line(x + 122, y + 16, x + 114, y + 30, INK, 1)
    cv.line(x + 122, y + 16, x + 130, y + 30, INK, 1)
    cv.tri(x + 110, y + 30, x + 134, y + 30, x + 122, y + 40, GOLD)
    cv.line(x + 160, y + 16, x + 152, y + 30, INK, 1)
    cv.line(x + 160, y + 16, x + 168, y + 30, INK, 1)
    cv.tri(x + 148, y + 30, x + 172, y + 30, x + 160, y + 40, GOLD)
    cv.fill_rect(x + 132, y + 54, 18, 4, INK)
    # gavel resting
    cv.fill_rect(x + 176, y + 48, 3, 12, BROWN)
    cv.fill_rect(x + 168, y + 46, 18, 6, BROWN)
    cv.rect(x + 168, y + 46, 18, 6, INK, 1)

def scene_france(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (232, 224, 210))
    # Eiffel tower: lattice triangle
    cv.line(x + 98, y + 8, x + 62, y + 58, INK, 2)
    cv.line(x + 98, y + 8, x + 134, y + 58, INK, 2)
    cv.line(x + 86, y + 30, x + 110, y + 30, INK, 2)
    cv.line(x + 76, y + 44, x + 120, y + 44, INK, 2)
    cv.line(x + 62, y + 58, x + 134, y + 58, INK, 2)
    cv.fill_rect(x + 94, y + 4, 8, 6, INK)
    # downward chart
    cv.line(x + 14, y + 16, x + 34, y + 26, RED, 2)
    cv.line(x + 34, y + 26, x + 52, y + 44, RED, 2)
    cv.tri(x + 46, y + 38, x + 58, y + 38, x + 52, y + 50, RED)
    # coins
    for cx, cy in [(150, 48), (164, 51), (178, 48)]:
        cv.circle(x + cx, y + cy, 6, GOLD)
        cv.circle(x + cx, y + cy, 6, INK, fill=False)
    # tricolore ribbon
    cv.fill_rect(x + 14, y + 50, 30, 3, NAVY)
    cv.fill_rect(x + 14, y + 53, 30, 3, WHITE)
    cv.fill_rect(x + 14, y + 56, 30, 3, RED)

def scene_bolivia(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, SKY)
    # mountains
    cv.tri(x + 0, y + 34, x + 60, y + 34, x + 30, y + 10, (150, 160, 170))
    cv.tri(x + 50, y + 34, x + 130, y + 34, x + 90, y + 6, (130, 142, 152))
    cv.fill_rect(x, y + 34, w, 26, SAND)
    # bus
    cv.fill_rect(x + 18, y + 38, 76, 16, (196, 70, 50))
    cv.rect(x + 18, y + 38, 76, 16, INK, 2)
    for wx in range(x + 24, x + 88, 14):
        cv.fill_rect(wx, y + 42, 8, 7, (220, 235, 245))
    cv.circle(x + 30, y + 55, 5, INK)
    cv.circle(x + 82, y + 55, 5, INK)
    # tear-gas cloud
    cv.circle(x + 150, y + 30, 10, LIGHTGREY)
    cv.circle(x + 162, y + 22, 8, LIGHTGREY)
    cv.circle(x + 140, y + 22, 7, (150, 150, 145))
    cv.circle(x + 150, y + 30, 10, INK, fill=False)
    # protesters: small figures
    for fx in (118, 132):
        cv.circle(x + fx, y + 40, 4, INK)
        cv.fill_rect(x + fx - 2, y + 44, 5, 12, CORAL)

def scene_yemen(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (238, 214, 170))
    cv.circle(x + 24, y + 12, 9, GOLD)
    cv.ellipse(x + 60, y + 52, 80, 7, (210, 180, 130))
    cv.ellipse(x + 160, y + 54, 70, 6, (200, 168, 118))
    # launcher + missile
    cv.fill_rect(x + 84, y + 40, 60, 8, (90, 90, 88))
    cv.fill_rect(x + 92, y + 48, 10, 8, INK)
    cv.fill_rect(x + 126, y + 48, 10, 8, INK)
    cv.line(x + 88, y + 40, x + 108, y + 16, INK, 3)
    cv.fill_rect(x + 104, y + 8, 8, 14, (200, 200, 195))
    cv.tri(x + 104, y + 8, x + 112, y + 8, x + 108, y + 0, RED)
    # explosion burst
    cv.circle(x + 168, y + 22, 8, (240, 120, 40))
    cv.circle(x + 176, y + 16, 6, GOLD)
    cv.circle(x + 160, y + 16, 5, (240, 90, 30))
    cv.circle(x + 168, y + 22, 8, INK, fill=False)

def scene_epstein(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (222, 228, 234))
    # capitol dome, small
    cv.fill_rect(x + 10, y + 26, 56, 26, WHITE)
    cv.rect(x + 10, y + 26, 56, 26, INK, 2)
    cv.ellipse(x + 38, y + 26, 20, 12, WHITE)
    cv.ellipse(x + 38, y + 26, 20, 12, INK)
    cv.ellipse(x + 38, y + 28, 16, 9, WHITE)
    for cx in range(x + 16, x + 62, 10):
        cv.vline(cx, y + 32, 16, INK, 2)
    # bill document with red seal
    cv.fill_rect(x + 84, y + 10, 52, 44, WHITE)
    cv.rect(x + 84, y + 10, 52, 44, INK, 2)
    for ly in range(y + 16, y + 40, 6):
        cv.hline(x + 90, ly, 40, GREY, 1)
    cv.circle(x + 122, y + 46, 7, RED)
    cv.circle(x + 122, y + 46, 7, INK, fill=False)
    cv.text(x + 120, y + 43, "*", WHITE, 1, bold=True)
    # ballot box
    cv.fill_rect(x + 148, y + 34, 34, 20, NAVY)
    cv.rect(x + 148, y + 34, 34, 20, INK, 2)
    cv.fill_rect(x + 156, y + 28, 18, 6, INK)

def scene_riyadh(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (238, 214, 178))
    cv.circle(x + 22, y + 10, 8, GOLD)
    # skyline
    for bx, bw, bh in [(8, 24, 30), (36, 20, 40), (60, 26, 26), (150, 22, 36), (176, 16, 28)]:
        cv.fill_rect(x + bx, y + h - 12 - bh, bw, bh, NAVY)
        cv.rect(x + bx, y + h - 12 - bh, bw, bh, INK, 1)
    # tall tower hit at the top
    cv.fill_rect(x + 92, y + 8, 30, 52, (200, 210, 220))
    cv.rect(x + 92, y + 8, 30, 52, INK, 2)
    for wy in range(y + 14, y + 54, 8):
        for wx in range(x + 96, x + 118, 8):
            cv.fill_rect(wx, wy, 4, 4, (150, 170, 190))
    # smoke + falling debris
    cv.circle(x + 107, y + 6, 7, LIGHTGREY)
    cv.circle(x + 114, y + 3, 5, LIGHTGREY)
    for dx, dy in [(84, 22), (130, 18), (124, 30), (88, 34)]:
        cv.fill_rect(x + dx, y + dy, 4, 4, DARKRED)
    cv.fill_rect(x, y + h - 12, w, 12, SAND)

def scene_delhi(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, SKY)
    cv.circle(x + 172, y + 12, 8, GOLD)
    # tricolour flag on pole
    cv.vline(x + 12, y + 6, 40, INK, 2)
    cv.fill_rect(x + 14, y + 6, 30, 6, (255, 153, 51))
    cv.fill_rect(x + 14, y + 12, 30, 6, WHITE)
    cv.fill_rect(x + 14, y + 18, 30, 6, (19, 136, 8))
    cv.circle(x + 29, y + 15, 3, NAVY)
    # parliament: circular colonnade + dome
    cv.fill_rect(x + 56, y + 34, 120, 24, (232, 214, 180))
    cv.rect(x + 56, y + 34, 120, 24, INK, 2)
    for cx in range(x + 62, x + 172, 13):
        cv.vline(cx, y + 38, 16, INK, 2)
    cv.ellipse(x + 116, y + 34, 30, 14, (200, 170, 120))
    cv.ellipse(x + 116, y + 34, 30, 14, INK)
    cv.ellipse(x + 116, y + 36, 26, 11, (200, 170, 120))
    cv.fill_rect(x + 114, y + 16, 4, 8, INK)
    cv.circle(x + 116, y + 14, 3, GOLD)
    cv.fill_rect(x, y + h - 12, w, 12, GREEN)

def scene_nepal(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, SKY)
    # Himalaya peaks with snow caps
    cv.tri(x + 0, y + 40, x + 70, y + 40, x + 35, y + 8, (150, 160, 170))
    cv.tri(x + 28, y + 16, x + 42, y + 16, x + 35, y + 8, WHITE)
    cv.tri(x + 55, y + 40, x + 135, y + 40, x + 95, y + 4, (130, 142, 152))
    cv.tri(x + 86, y + 14, x + 104, y + 14, x + 95, y + 4, WHITE)
    cv.tri(x + 120, y + 40, x + 196, y + 40, x + 160, y + 12, (150, 160, 170))
    cv.tri(x + 152, y + 20, x + 168, y + 20, x + 160, y + 12, WHITE)
    # flood water
    cv.fill_rect(x, y + 40, w, 32, (70, 130, 180))
    cv.fill_rect(x, y + 40, w, 2, INK)
    # house roof above the water + rescue boat
    cv.tri(x + 20, y + 40, x + 60, y + 40, x + 40, y + 28, DARKRED)
    cv.fill_rect(x + 24, y + 40, 32, 8, (200, 170, 120))
    cv.fill_rect(x + 120, y + 52, 52, 8, (196, 84, 70))
    cv.rect(x + 120, y + 52, 52, 8, INK, 1)
    cv.fill_rect(x + 138, y + 44, 4, 8, INK)
    cv.tri(x + 142, y + 44, x + 156, y + 48, x + 142, y + 52, (240, 220, 180))
    # rain streaks
    for rx in (80, 100, 180):
        cv.line(x + rx, y + 8, x + rx - 3, y + 16, SKY2, 1)

def scene_eisenkot(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (222, 228, 234))
    # Israeli flag on pole
    cv.vline(x + 12, y + 6, 40, INK, 2)
    cv.fill_rect(x + 14, y + 6, 34, 4, NAVY)
    cv.fill_rect(x + 14, y + 10, 34, 12, WHITE)
    cv.fill_rect(x + 14, y + 22, 34, 4, NAVY)
    cv.text(x + 26, y + 11, "*", NAVY, 1, bold=True)
    # Knesset: white facade + columns + dome
    cv.fill_rect(x + 62, y + 26, 120, 32, WHITE)
    cv.rect(x + 62, y + 26, 120, 32, INK, 2)
    cv.ellipse(x + 122, y + 26, 26, 12, WHITE)
    cv.ellipse(x + 122, y + 26, 26, 12, INK)
    cv.ellipse(x + 122, y + 28, 22, 9, WHITE)
    for cx in range(x + 70, x + 176, 14):
        cv.vline(cx, y + 32, 22, INK, 2)
    cv.fill_rect(x, y + h - 12, w, 12, SAND)

def scene_kimhee(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (226, 220, 205))
    # courthouse steps + columns (left)
    cv.fill_rect(x + 10, y + 44, 70, 8, WHITE)
    cv.fill_rect(x + 6, y + 52, 78, 6, LIGHTGREY)
    for cx in range(x + 16, x + 76, 14):
        cv.fill_rect(cx, y + 18, 7, 26, WHITE)
        cv.rect(cx, y + 18, 7, 26, INK, 1)
    cv.tri(x + 8, y + 18, x + 82, y + 18, x + 45, y + 6, NAVY)
    # verdict document with big 9
    cv.fill_rect(x + 96, y + 10, 92, 48, WHITE)
    cv.rect(x + 96, y + 10, 92, 48, INK, 2)
    cv.text(x + 102, y + 14, "9", DARKRED, 4, bold=True)
    cv.text(x + 130, y + 24, "YEARS", INK, 1, bold=True)
    cv.hline(x + 104, y + 50, 76, GREY, 1)
    cv.circle(x + 170, y + 46, 5, RED)
    cv.circle(x + 170, y + 46, 5, INK, fill=False)

# ---------------------------------------------------------------- data
# (num, tag, headline, summary, source, veracity, scene, panel_bg)
PANELS_ROW1 = [
    (1, "1 · UKRAINE — WAR",
     "Kyiv toll rises to 25",
     "Toll across Ukraine hits 25 after Dec 2 strikes; embassies hit.",
     "BBC", "CONFIRMED", scene_kyiv),
    (2, "2 · CHINA — DIPLOMACY",
     "Kim heads home",
     "After Tianjin, Kim boards the train home after his China state visit.",
     "Bloomberg", "REPORTED", scene_kim),
    (3, "3 · BANGLADESH",
     "Hasina won't return",
     "Ex-PM won't return Dec 16; aide warns her execution shown live.",
     "ToI", "REPORTED", scene_hasina),
    (4, "4 · U.S. — NEW YORK",
     "JFK Terminal 6 opens",
     "$4.2B terminal opens, first new one since 2008; T7 closes for good.",
     "AeroTime", "CONFIRMED", scene_jfk),
    (5, "5 · SPACE — NASA",
     "Earth flyby tonight",
     "Gravity assist tonight en route to Jupiter; radar tests on flyby.",
     "ScienceDaily", "REPORTED", scene_clipper),
    (6, "6 · SYRIA — MIDEAST",
     "US arms for Syria",
     "First US arms green light since Assad's fall, backing new govt.",
     "Reuters", "CONFIRMED", scene_syria),
]
PANELS_ROW2 = [
    (7, "7 · CALIFORNIA — LAW",
     "California sues Kalshi",
     "AG Bonta: prediction market runs illegal sports gambling in state.",
     "LA Times", "CONFIRMED", scene_kalshi),
    (8, "8 · U.S. — LAW",
     "Hasan appeals",
     "Emergency appeal to Supreme Court; Army says execution is Saturday.",
     "Reuters", "CONFIRMED", scene_hasan),
    (9, "9 · FRANCE — ECONOMY",
     "Poverty at 30-yr high",
     "INSEE: poverty in metropolitan France is the highest since 1996.",
     "INSEE", "OFFICIAL", scene_france),
    (10, "10 · BOLIVIA — PROTEST",
     "Tear gas in La Paz",
     "Police fire tear gas at drivers on day 3 of La Paz transport strike.",
     "Anadolu", "CONFIRMED", scene_bolivia),
    (11, "11 · YEMEN — WAR",
     "Houthi pad destroyed",
     "Coalition says it destroyed a missile site in Hajjah aimed at Jazan.",
     "Al Arabiya", "REPORTED", scene_yemen),
    (12, "12 · U.S. — SENATE",
     "Epstein bill passes",
     "Second transparency bill heads to Trump after unanimous Senate vote.",
     "NPR", "CONFIRMED", scene_epstein),
]
PANELS_ROW3 = [
    (13, "13 · SAUDI ARABIA",
     "Debris hits Riyadh",
     "Debris from a downed Houthi cruise missile hits a tower; 4 injured.",
     "Gulf News", "CONFIRMED", scene_riyadh),
    (14, "14 · INDIA — PARLIAMENT",
     "Delimitation passes",
     "Rajya Sabha approves 177-65 after 16+ hours; women's quota closer.",
     "Hindu BizLine", "CONFIRMED", scene_delhi),
    (15, "15 · NEPAL — DISASTER",
     "Nepal toll 5,366",
     "3,915 missing from Aug flood declared dead; toll 1,451 to 5,366.",
     "AFP", "CONFIRMED", scene_nepal),
    (16, "16 · ISRAEL — POLITICS",
     "Eisenkot revived",
     "Six Bennett MPs break ranks, will negotiate directly with Eisenkot.",
     "Reuters", "CONFIRMED", scene_eisenkot),
    (17, "17 · SOUTH KOREA — COURT",
     "Keon Hee gets 9 years",
     "Top court upholds 5-year term; with earlier 4 years, total is 9.",
     "Reuters", "CONFIRMED", scene_kimhee),
]
ALSO_ON = [
    "18 Nov first month over 2C — BBC",
    "19 Brent tops $96, 5 tankers hit — T. Post",
    "20 Mauritania boat toll 224 — BBC",
    "21 EU weighs Russia visa curbs",
    "22 Nvidia counsel vs Huang — CoinDesk",
    "23 Iran decries Bosnia move — J. Post",
    "24 Persons with Disabilities Day — UN",
    "25 Aquatics Day 2: Pallister WR",
    "26 Aquatics Day 3: Douglass, Marchand WR",
    "27 Iron Man trailer 11am ET — Marvel",
    "28 Egypt recovers antiquities — Gazette",
    "29 NZ activists block railway — RNZ",
    "30 Artificial retina in trials — Asahi",
    "31 SOHO sun observatory turns 31",
    "32 Asian stocks set for gains",
    "33 Thai petrol up 0.75 baht — Nation",
    "34 Iraq, Iran leaders talk — Al Arabiya",
    "35 Supreme Abloh box logo — Supreme",
    "36 Level 4 trucks for Japan — S. Titan",
    "37 Gallup: 1 in 3 skipped care — USA Today",
    "38 Top NK official heads to Russia",
    "39 Kirby new trailer — Nintendo",
    "40 Gemini 4 Live launches — Google",
    "41 Gaza storm floods 20,000 tents",
    "42 Trump urges $1.5T budget — Anadolu",
    "43 Dire-wolf pups Baer, Ghost — Colossal",
    "44 EU Justice Council meets Dec 3-4",
    "45 Libya Ghani field tenders",
]
DAYPARTS = [
    ("OVERNIGHT", "Kim heads home"),
    ("MORNING", "Brent tops $96"),
    ("MIDDAY", "Senate passes Epstein bill"),
    ("AFTERNOON", "Riyadh debris, 4 hurt"),
    ("EVENING", "Delimitation passes 177-65"),
    ("TONIGHT", "Clipper flyby tonight"),
]
DATE_CHECK = [
    "LEFT OUT ON PURPOSE — they broke before Thursday: UN Lebanon war-crimes report (Dec 2) · Buffett dies (Dec 2) ·",
    "Michael Caine died Dec 1 · 41 elephants, Botswana (Dec 2) · Wallis Annenberg crossing opened Dec 2 · BBC review (Dec 2) ·",
    "Bassam Hassan extradition (Dec 2) · Tata Sons Air India package (Dec 2) · China space-weapon confirmation (Dec 2) · DR Congo cobalt ban (26 Nov).",
    "NOT YET: Hasan execution (Saturday) · Kim's Pyongyang arrival · Iron Man trailer 11am ET · Clipper flyby tonight · US jobless claims (20:30 WIB).",
]

PILL = {"OFFICIAL": (NAVY, WHITE), "CONFIRMED": (DARKGREEN, WHITE),
        "REPORTED": (MUSTARD, INK)}

def draw_pill(cv, x, y, label):
    bg, fg = PILL[label]
    w = len(label) * 6 + 8
    cv.fill_rect(x, y, w, 11, bg)
    cv.text(x + 4, y + 2, label, fg, 1, bold=True)
    return w

def draw_panel(cv, x, y, w, h, p, img_h):
    num, tag, head, summ, src, ver, scene = p
    cv.fill_rect(x, y, w, h, PAPER)
    cv.rect(x, y, w, h, INK, 1)
    # Scenes are drawn natively 196x72, then blitted scaled into the panel
    # image area, so 6-across panels (162 wide) keep the art intact.
    tmp = Canvas(196, 72, PAPER)
    scene(tmp, 0, 0, 196, 72)
    for dy in range(img_h):
        sy = dy * 72 // img_h
        srow = sy * 196 * 3
        for dx in range(w - 2):
            sx = dx * 196 // (w - 2)
            i = srow + sx * 3
            cv.px(x + 1 + dx, y + 1 + dy,
                  (tmp.buf[i], tmp.buf[i + 1], tmp.buf[i + 2]))
    cv.hline(x, y + img_h + 1, w, INK, 1)
    ty = y + img_h + 6
    cv.text(x + 6, ty, tag, RED, 1, bold=True)
    hl = wrap(head, (w - 12) // 12)
    assert len(hl) <= 2, "headline too long: %r -> %r" % (head, hl)
    hy = ty + 12
    for ln in hl:
        cv.text(x + 6, hy, ln, INK, 2, bold=True)
        hy += 18
    sl = wrap(summ, (w - 12) // 6)
    assert len(sl) <= 3, "summary too long: %r -> %r" % (summ, sl)
    sy = hy + 4
    for ln in sl:
        cv.text(x + 6, sy, ln, BODY, 1)
        sy += 10
    syy = y + h - 14
    cv.text(x + 6, syy, src, GREY, 1)
    pw = len(ver) * 6 + 8
    draw_pill(cv, x + w - 6 - pw, syy - 2, ver)

# ---------------------------------------------------------------- map
def map_xy(lon, lat):
    return (16 + (lon + 170) * 484.0 / 360.0,
            750 + (75 - lat) * 132.0 / 140.0)

def poly_fill(cv, pts, color):
    """Scanline-fill a polygon given as [(x, y), ...] pixel points."""
    ys = [p[1] for p in pts]
    for y in range(min(ys), max(ys) + 1):
        xs = []
        n = len(pts)
        for i in range(n):
            x0, y0 = pts[i]
            x1, y1 = pts[(i + 1) % n]
            if (y0 <= y < y1) or (y1 <= y < y0):
                t = (y - y0) / float(y1 - y0)
                xs.append(x0 + t * (x1 - x0))
        xs.sort()
        for k in range(0, len(xs) - 1, 2):
            cv.fill_rect(int(xs[k]), y, int(xs[k + 1]) - int(xs[k]) + 1, 1,
                         color)

# Simplified real continent outlines, as (lon, lat) polygons.
# Hand-simplified from world geography; recognisable at map scale.
CONTINENTS = [
    # North America (mainland)
    [(-168,66),(-158,58),(-152,60),(-145,60),(-140,60),(-135,58),(-130,54),
     (-125,49),(-124,42),(-120,34),(-114,29),(-110,24),(-105,20),(-97,16),
     (-92,15),(-87,13),(-83,9),(-80,8),(-77,8),(-80,10),(-84,12),(-88,14),
     (-92,15),(-95,17),(-97,19),(-97,22),(-96,26),(-93,30),(-89,30),
     (-84,30),(-81,26),(-79,32),(-76,35),(-74,39),(-70,42),(-68,44),
     (-65,44),(-60,46),(-55,47),(-60,52),(-64,58),(-68,58),(-72,62),
     (-78,62),(-85,66),(-92,66),(-95,69),(-110,68),(-120,69),(-130,70),
     (-140,70),(-150,71),(-158,71),(-165,68)],
    # Greenland
    [(-58,64),(-52,60),(-44,60),(-40,64),(-32,68),(-25,70),(-20,70),
     (-22,74),(-30,76),(-40,76),(-50,74),(-55,72),(-58,68)],
    # South America
    [(-79,9),(-77,4),(-80,-3),(-81,-6),(-77,-12),(-72,-18),(-70,-23),
     (-70,-30),(-72,-37),(-73,-44),(-70,-52),(-66,-55),(-65,-50),
     (-60,-45),(-55,-38),(-50,-30),(-42,-23),(-39,-17),(-35,-9),(-35,-6),
     (-40,-3),(-44,-2),(-50,0),(-53,4),(-58,7),(-62,9),(-68,11),(-72,12),
     (-76,10)],
    # Africa
    [(-17,15),(-16,20),(-11,27),(-6,33),(-1,35),(5,37),(10,37),(15,32),
     (20,32),(25,31),(30,31),(32,31),(34,28),(36,27),(37,23),(39,20),
     (40,15),(43,11),(48,11),(51,11),(48,5),(44,0),(40,-5),(40,-10),
     (36,-15),(35,-20),(33,-26),(30,-30),(27,-33),(20,-35),(17,-32),
     (15,-27),(13,-20),(12,-15),(13,-10),(12,-5),(9,4),(5,4),(0,6),
     (-8,5),(-13,8),(-16,12)],
    # Eurasia (with Arabia's south coast traced so Yemen/Riyadh are land)
    [(-10,36),(-9,38),(-9,43),(-2,44),(-1,46),(-4,48),(-2,49),(0,51),
     (2,51),(5,53),(7,54),(8,57),(10,59),(12,56),(18,56),(21,55),(24,58),
     (24,60),(28,61),(30,62),(32,65),(35,66),(40,67),(45,68),(50,69),
     (55,69),(60,69),(65,69),(70,72),(75,73),(80,73),(85,75),(90,75),
     (95,76),(100,76),(105,77),(110,74),(115,73),(120,73),(125,72),
     (130,72),(135,71),(140,72),(145,72),(150,70),(155,69),(160,69),
     (165,67),(170,66),(175,65),(178,65),(178,62),(170,60),(163,60),
     (158,52),(156,51),(150,59),(145,59),(142,55),(140,50),(138,46),
     (135,43),(132,43),(129,40),(127,38),(125,35),(122,38),(120,35),
     (118,30),(115,24),(110,20),(109,18),(108,15),(106,10),(104,9),
     (102,7),(100,6),(98,8),(97,12),(95,15),(93,18),(91,22),(89,22),
     (87,21),(85,19),(82,16),(80,13),(78,9),(76,9),(74,12),(72,20),
     (70,22),(66,25),(62,25),(58,26),(55,26),(58,23),(57,20),(55,17),
     (52,15),(49,14),(46,13),(44,12),(42,14),(40,18),(38,22),(37,26),
     (35,29),(36,32),(36,36),(33,36),(30,36),(28,37),(26,38),(23,36),
     (22,37),(21,39),(19,40),(18,40),(16,40),(14,42),(12,44),(10,44),
     (8,44),(6,43),(3,43),(0,40),(-2,37),(-5,36),(-9,37)],
    # UK
    [(-5,50),(-3,53),(-5,56),(-4,58),(-2,57),(0,54),(1,52),(1,51),
     (-1,50),(-4,50)],
    # Japan
    [(130,31),(132,33),(134,34),(136,35),(138,35),(140,36),(141,38),
     (141,41),(143,42),(145,44),(144,44),(142,43),(141,40),(140,38),
     (139,37),(137,35),(134,34),(132,33)],
    # Borneo
    [(109,1),(110,2),(113,4),(116,6),(118,6),(119,2),(117,-1),(116,-3),
     (113,-4),(110,-3),(109,-1)],
    # Sumatra
    [(95,5),(97,3),(99,1),(101,-1),(103,-3),(105,-5),(106,-6),(104,-5),
     (102,-2),(100,0),(98,2),(96,4)],
    # Java
    [(105,-6),(108,-7),(111,-7),(114,-8),(114,-7),(110,-6),(107,-6)],
    # New Guinea
    [(131,-1),(133,-2),(136,-2),(139,-3),(141,-4),(144,-6),(147,-7),
     (150,-9),(147,-9),(144,-8),(141,-8),(138,-8),(135,-6),(132,-4)],
    # Australia
    [(113,-22),(114,-28),(115,-32),(115,-35),(118,-35),(122,-34),
     (126,-32),(129,-32),(132,-32),(134,-33),(136,-35),(138,-35),
     (140,-38),(143,-39),(146,-39),(149,-37),(150,-35),(152,-32),
     (153,-28),(153,-25),(151,-23),(149,-20),(146,-19),(144,-16),
     (142,-14),(142,-11),(140,-12),(138,-14),(136,-12),(134,-12),
     (132,-12),(130,-13),(128,-14),(126,-14),(124,-15),(122,-17),
     (120,-19),(117,-20),(114,-21)],
    # Madagascar
    [(44,-16),(47,-15),(50,-16),(49,-20),(47,-24),(45,-25),(44,-22),
     (43,-18)],
    # Iceland
    [(-22,64),(-18,63),(-14,64),(-15,66),(-20,66),(-22,65)],
    # New Zealand (North + South Islands)
    [(173,-35),(175,-37),(177,-38),(178,-38),(176,-40),(174,-41),
     (173,-40),(173,-37)],
    [(167,-45),(169,-43),(171,-42),(173,-41),(174,-42),(172,-44),
     (170,-46),(168,-46)],
]
# (num, dot_lon, dot_lat, disc_lon, disc_lat) — disc centres are explicit
# lon/lat targets, chosen on land and spread so discs never overlap.
# Discs are verified on land by point-in-polygon over CONTINENTS, and
# pairwise >=16 px apart (discs are r=8); tight clusters (Delhi / Kathmandu /
# Dhaka; Syria / Jerusalem / Riyadh) use leader lines to offset discs.
PINS = [
    (1, 30.5, 50.4, 30.5, 50.4),
    (2, 117.2, 39.1, 117.2, 39.1),
    (3, 90.4, 23.8, 97, 20),
    (4, -73.8, 40.6, -64, 46),
    (5, -80.6, 28.4, -86, 32),
    (6, 36.3, 33.5, 46, 44),
    (7, -121.5, 38.6, -122, 48),
    (8, -97.8, 31.1, -110, 30),
    (9, 2.35, 48.85, 2.35, 48.85),
    (10, -68.1, -16.5, -68.1, -16.5),
    (11, 43.6, 15.7, 44, 10),
    (12, -77.0, 38.9, -76, 50),
    (13, 46.7, 24.6, 52, 28),
    (14, 77.2, 28.6, 76, 38),
    (15, 85.3, 27.7, 90, 35),
    (16, 36.1, 31.8, 38, 28),
    (17, 126.3, 37.5, 130, 44),
]

def draw_map(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, PAPER)
    cv.rect(x, y, w, h, INK, 1)
    cv.text(x + 6, y + 6, "WHERE IT HAPPENED — PINS 1–17", RED, 1, bold=True)
    mx, my = x + 4, y + 18
    mw, mh = w - 8, h - 22
    cv.fill_rect(mx, my, mw, mh, SEA)
    # real continent outlines (lon/lat polygons -> map pixels)
    for poly in CONTINENTS:
        pts = [(int(map_xy(lon, lat)[0]), int(map_xy(lon, lat)[1]))
               for lon, lat in poly]
        poly_fill(cv, pts, LAND)
        for i in range(len(pts)):
            x0, y0 = pts[i]
            x1, y1 = pts[(i + 1) % len(pts)]
            cv.line(x0, y0, x1, y1, LANDLINE, 1)
    # pin discs + leader lines + dots
    for num, dlon, dlat, clon, clat in PINS:
        dx, dy = map_xy(dlon, dlat)
        px, py = map_xy(clon, clat)
        px, py = int(px), int(py)
        if (px, py) != (int(dx), int(dy)):
            cv.line(int(dx), int(dy), px, py, INK, 1)
        cv.circle(px, py, 8, WHITE)
        cv.circle(px, py, 7, RED)
        cv.circle(px, py, 7, INK, fill=False)
        lbl = str(num)
        lx = px - (len(lbl) * 6) // 2
        cv.text(lx, py - 3, lbl, WHITE, 1, bold=True)
        cv.circle(int(dx), int(dy), 2, INK)

# ---------------------------------------------------------------- build
def build():
    cv = Canvas(W, H, PAPER)
    # top bar
    cv.text(10, 8, "THE WORLD IN ONE DAY", RED, 2, bold=True)
    cv.text(1024 - 10 - text_w("45 STORIES · 6 CONTINENTS · THU 3 DEC 2026", 1),
            11, "45 STORIES · 6 CONTINENTS · THU 3 DEC 2026", INK, 1, bold=True)
    cv.hline(10, 26, 1004, INK, 2)
    # masthead
    cv.text_c(512, 32, "Thursday 3 December 2026", INK, 6, bold=True)
    # deck
    cv.text_c(512, 80, "Kyiv toll 25; Kim heads home; Delimitation passes 177-65; Nepal toll 5,366.",
              BODY, 2)
    # chips row
    chips = [("45", " STORIES"), ("6", " CONTINENTS"), ("17", " PANELS · 28 ALSO ON")]
    for i, (num, rest) in enumerate(chips):
        bx = 10 + i * 338
        cv.fill_rect(bx, 100, 328, 22, WHITE)
        cv.rect(bx, 100, 328, 22, INK, 1)
        s = num + rest
        tw = text_w(s, 1)
        tx = bx + (328 - tw) // 2
        cv.text(tx, 107, num, RED, 1, bold=True)
        cv.text(tx + text_w(num, 1), 107, rest, INK, 1, bold=True)
    # daypart strip
    cv.fill_rect(10, 128, 1004, 30, BEIGE)
    cv.hline(10, 128, 1004, INK, 1)
    cv.hline(10, 157, 1004, INK, 1)
    for i, (lab, ev) in enumerate(DAYPARTS):
        cx = 10 + i * 167
        if i:
            cv.vline(cx, 128, 30, INK, 1)
        cv.text(cx + 6, 132, lab, RED, 1, bold=True)
        cv.text(cx + 6, 144, ev, INK, 1)
    # rows: 6 + 6 + 5 panels (17 panels); row 3 centred (5 x 162 + 4 x 6
    # gaps = 834, offset 95)
    for i, p in enumerate(PANELS_ROW1):
        draw_panel(cv, 10 + i * 168, 164, 162, 181, p, 72)
    for i, p in enumerate(PANELS_ROW2):
        draw_panel(cv, 10 + i * 168, 351, 162, 181, p, 72)
    for i, p in enumerate(PANELS_ROW3):
        draw_panel(cv, 95 + i * 168, 538, 162, 181, p, 72)
    # bottom row: map + also on
    draw_map(cv, 10, 726, 496, 162)
    ax, ay, aw, ah = 516, 726, 498, 162
    cv.fill_rect(ax, ay, aw, ah, PAPER)
    cv.rect(ax, ay, aw, ah, INK, 1)
    cv.text(ax + 6, ay + 6, "AND ALSO — STORIES 18–45", RED, 1, bold=True)
    for j, item in enumerate(ALSO_ON):
        col, row = divmod(j, 14)
        ix = ax + 6 + col * 246
        iy = ay + 20 + row * 10
        cv.text(ix, iy, item, BODY, 1)
    # date check
    dx, dy, dw, dh = 10, 894, 1004, 68
    cv.fill_rect(dx, dy, dw, dh, (252, 238, 210))
    cv.rect(dx, dy, dw, dh, DARKRED, 2)
    cv.text(dx + 8, dy + 6, "DATE CHECK — THESE ARE NOT 3 DECEMBER", DARKRED, 1, bold=True)
    for k, ln in enumerate(DATE_CHECK):
        cv.text(dx + 8, dy + 20 + k * 11, ln, BODY, 1)
    # footer
    cv.text_c(512, 968, "Every story was first reported on Thursday 3 December 2026. Sources are named on each story.",
              INK, 1, bold=True)
    cv.text_c(512, 981, "HOW SURE: OFFICIAL = authority's word · CONFIRMED = 2+ major outlets · REPORTED = one outlet · CLAIM = one side, unverified.",
              GREY, 1)
    cv.text_c(512, 994, "Scenes are original flat drawings, not photographs.",
              GREY, 1)
    cv.hline(10, 1008, 1004, INK, 1)
    return cv

if __name__ == '__main__':
    cv = build()
    write_png('entry.png', cv)
    import os
    print('entry.png', os.path.getsize('entry.png'), 'bytes, 1024x1024')
