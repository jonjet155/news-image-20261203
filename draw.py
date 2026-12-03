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

# ---------------------------------------------------------------- 5x7 font
# Each glyph: 7 rows of 5 bits. Lowercase uses x-height rows 2..6.
FONT = {}
def _g(ch, rows):
    FONT[ch] = rows

_g('A', ["01110","10001","10001","11111","10001","10001","10001"])
_g('B', ["11110","10001","10001","11110","10001","10001","11110"])
_g('C', ["01110","10001","10000","10000","10000","10001","01110"])
_g('D', ["11110","10001","10001","10001","10001","10001","11110"])
_g('E', ["11111","10000","10000","11110","10000","10000","11111"])
_g('F', ["11111","10000","10000","11110","10000","10000","10000"])
_g('G', ["01110","10001","10000","10111","10001","10001","01111"])
_g('H', ["10001","10001","10001","11111","10001","10001","10001"])
_g('I', ["01110","00100","00100","00100","00100","00100","01110"])
_g('J', ["00111","00010","00010","00010","00010","10010","01100"])
_g('K', ["10001","10010","10100","11000","10100","10010","10001"])
_g('L', ["10000","10000","10000","10000","10000","10000","11111"])
_g('M', ["10001","11011","10101","10101","10001","10001","10001"])
_g('N', ["10001","11001","10101","10011","10001","10001","10001"])
_g('O', ["01110","10001","10001","10001","10001","10001","01110"])
_g('P', ["11110","10001","10001","11110","10000","10000","10000"])
_g('Q', ["01110","10001","10001","10001","10101","10010","01101"])
_g('R', ["11110","10001","10001","11110","10100","10010","10001"])
_g('S', ["01111","10000","10000","01110","00001","00001","11110"])
_g('T', ["11111","00100","00100","00100","00100","00100","00100"])
_g('U', ["10001","10001","10001","10001","10001","10001","01110"])
_g('V', ["10001","10001","10001","10001","10001","01010","00100"])
_g('W', ["10001","10001","10001","10101","10101","10101","01010"])
_g('X', ["10001","10001","01010","00100","01010","10001","10001"])
_g('Y', ["10001","10001","01010","00100","00100","00100","00100"])
_g('Z', ["11111","00001","00010","00100","01000","10000","11111"])
_g('0', ["01110","10001","10011","10101","11001","10001","01110"])
_g('1', ["00100","01100","00100","00100","00100","00100","01110"])
_g('2', ["01110","10001","00001","00110","01000","10000","11111"])
_g('3', ["11111","00010","00100","00010","00001","10001","01110"])
_g('4', ["00010","00110","01010","10010","11111","00010","00010"])
_g('5', ["11111","10000","11110","00001","00001","10001","01110"])
_g('6', ["00110","01000","10000","11110","10001","10001","01110"])
_g('7', ["11111","00001","00010","00100","01000","01000","01000"])
_g('8', ["01110","10001","10001","01110","10001","10001","01110"])
_g('9', ["01110","10001","10001","01111","00001","00010","01100"])
_g('a', ["00000","00000","01110","00001","01111","10001","01111"])
_g('b', ["10000","10000","10110","11001","10001","10001","11110"])
_g('c', ["00000","00000","01110","10000","10000","10001","01110"])
_g('d', ["00001","00001","01101","10011","10001","10001","01111"])
_g('e', ["00000","00000","01110","10001","11111","10000","01110"])
_g('f', ["00110","01001","01000","11110","01000","01000","01000"])
_g('g', ["00000","01111","10001","10001","01111","00001","01110"])
_g('h', ["10000","10000","10110","11001","10001","10001","10001"])
_g('i', ["00100","00000","01100","00100","00100","00100","01110"])
_g('j', ["00010","00000","00110","00010","00010","00010","00100"])
_g('k', ["10000","10000","10010","10100","11000","10100","10010"])
_g('l', ["01100","00100","00100","00100","00100","00100","01110"])
_g('m', ["00000","00000","11010","10101","10101","10101","10101"])
_g('n', ["00000","00000","10110","11001","10001","10001","10001"])
_g('o', ["00000","00000","01110","10001","10001","10001","01110"])
_g('p', ["00000","00000","10110","11001","10001","11110","10000"])
_g('q', ["00000","00000","01101","10011","10001","01111","00001"])
_g('r', ["00000","00000","10110","11001","10000","10000","10000"])
_g('s', ["00000","00000","01111","10000","01110","00001","11110"])
_g('t', ["01000","01000","11100","01000","01000","01000","00110"])
_g('u', ["00000","00000","10001","10001","10001","10011","01101"])
_g('v', ["00000","00000","10001","10001","10001","01010","00100"])
_g('w', ["00000","00000","10001","10101","10101","10101","01010"])
_g('x', ["00000","00000","10001","01010","00100","01010","10001"])
_g('y', ["00000","00000","10001","10001","01111","00001","01110"])
_g('z', ["00000","00000","11111","00010","00100","01000","11111"])
_g(' ', ["00000","00000","00000","00000","00000","00000","00000"])
_g('.', ["00000","00000","00000","00000","00000","01100","01100"])
_g(',', ["00000","00000","00000","00000","01100","00100","01000"])
_g(':', ["00000","01100","01100","00000","01100","01100","00000"])
_g(';', ["00000","01100","01100","00000","01100","00100","01000"])
_g('!', ["00100","00100","00100","00100","00100","00000","00100"])
_g('?', ["01110","10001","00001","00110","00100","00000","00100"])
_g("'", ["00100","00100","01000","00000","00000","00000","00000"])
_g('"', ["01010","01010","00000","00000","00000","00000","00000"])
_g('-', ["00000","00000","00000","01110","00000","00000","00000"])
_g('(', ["00010","00100","01000","01000","01000","00100","00010"])
_g(')', ["01000","00100","00010","00010","00010","00100","01000"])
_g('/', ["00001","00010","00010","00100","01000","01000","10000"])
_g('%', ["11001","11010","00010","00100","01000","01011","10011"])
_g('$', ["00100","01111","10100","01110","00101","11110","00100"])
_g('&', ["01100","10010","10100","01000","10101","10010","01101"])
_g('+', ["00000","00100","00100","11111","00100","00100","00000"])
_g('=', ["00000","00000","11111","00000","11111","00000","00000"])
_g('*', ["00000","10101","01110","11111","01110","10101","00000"])
_g('#', ["01010","01010","11111","01010","11111","01010","01010"])
_g('@', ["01110","10001","10111","10101","10110","10000","01110"])
_g('_', ["00000","00000","00000","00000","00000","00000","11111"])
_g('<', ["00010","00100","01000","10000","01000","00100","00010"])
_g('>', ["01000","00100","00010","00001","00010","00100","01000"])
_g('[', ["01110","01000","01000","01000","01000","01000","01110"])
_g(']', ["01110","00010","00010","00010","00010","00010","01110"])
_g('°', ["00100","01010","00100","00000","00000","00000","00000"])
_g('·', ["00000","00000","00000","01100","01100","00000","00000"])
_g('•', ["00000","00100","01110","01110","01110","00100","00000"])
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
        """Draw text at (x,y); top-left of glyph row 0. Returns width."""
        cx = x
        for ch in s:
            ch = ALIASES.get(ch, ch)
            rows = FONT.get(ch)
            if rows is None:
                cx += 6 * scale
                continue
            for r, row in enumerate(rows):
                for col, bit in enumerate(row):
                    if bit == '1':
                        self.fill_rect(cx + col * scale, y + r * scale,
                                       scale, scale, c)
                        if bold:
                            self.fill_rect(cx + col * scale + 1,
                                           y + r * scale, scale, scale, c)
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
    cv.fill_rect(x, y + h - 18, w, 18, GREEN)
    # skyline
    for bx, bw, bh, col in [(8, 34, 52, NAVY), (48, 26, 66, DARKBLUE),
                            (80, 40, 46, NAVY), (126, 30, 70, DARKBLUE),
                            (162, 36, 50, NAVY), (204, 28, 62, DARKBLUE),
                            (238, 34, 48, NAVY), (278, 30, 60, DARKBLUE)]:
        cv.fill_rect(x + bx, y + h - 18 - bh, bw, bh, col)
        cv.rect(x + bx, y + h - 18 - bh, bw, bh, INK, 1)
    # windows
    for bx, bw, bh in [(8, 34, 52), (48, 26, 66), (126, 30, 70), (204, 28, 62)]:
        for wy in range(y + h - 18 - bh + 6, y + h - 24, 10):
            for wx in range(x + bx + 5, x + bx + bw - 5, 9):
                cv.fill_rect(wx, wy, 4, 5, GOLD)
    # smoke plume over the hit building
    cv.circle(x + 141, y + 16, 9, LIGHTGREY)
    cv.circle(x + 150, y + 10, 7, LIGHTGREY)
    cv.circle(x + 133, y + 22, 7, (150, 150, 145))
    cv.circle(x + 141, y + 16, 9, INK, fill=False)
    # Ukrainian flag on a pole
    cv.vline(x + 250, y + 8, 34, INK, 2)
    cv.fill_rect(x + 252, y + 8, 26, 7, SKY)
    cv.fill_rect(x + 252, y + 15, 26, 7, GOLD)

def scene_kim(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (214, 232, 222))
    cv.fill_rect(x, y + h - 22, w, 22, SAND)
    # station building with curved roof
    cv.fill_rect(x + 200, y + 18, 110, 52, (196, 84, 70))
    cv.fill_rect(x + 196, y + 12, 118, 10, DARKRED)
    cv.fill_rect(x + 200, y + 70, 110, 6, INK)
    for wx in range(x + 208, x + 300, 18):
        cv.fill_rect(wx, y + 30, 10, 26, (255, 236, 180))
    # green train
    cv.fill_rect(x + 12, y + 44, 168, 30, DARKGREEN)
    cv.rect(x + 12, y + 44, 168, 30, INK, 2)
    for wx in range(x + 20, x + 172, 20):
        cv.fill_rect(wx, y + 50, 12, 12, (220, 240, 200))
    cv.fill_rect(x + 12, y + 74, 168, 5, INK)
    cv.circle(x + 40, y + 82, 7, INK)
    cv.circle(x + 150, y + 82, 7, INK)
    cv.fill_rect(x, y + 88, w, 4, INK)
    # red flag
    cv.vline(x + 316, y + 6, 40, INK, 2)
    cv.fill_rect(x + 300, y + 6, 16, 10, RED)

def scene_trump(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, SKY)
    cv.fill_rect(x, y + h - 16, w, 16, GREEN)
    # capitol dome
    cv.fill_rect(x + 120, y + 44, 88, 34, WHITE)
    cv.rect(x + 120, y + 44, 88, 34, INK, 2)
    cv.ellipse(x + 164, y + 44, 34, 20, WHITE)
    cv.ellipse(x + 164, y + 44, 34, 20, INK)
    cv.ellipse(x + 164, y + 46, 30, 16, WHITE)
    cv.fill_rect(x + 162, y + 18, 4, 10, INK)
    cv.circle(x + 164, y + 16, 3, GOLD)
    for cx in range(x + 130, x + 200, 14):
        cv.vline(cx, y + 52, 20, INK, 2)
    # gold coin with $
    cv.circle(x + 292, y + 66, 26, GOLD)
    cv.circle(x + 292, y + 66, 26, INK, fill=False)
    cv.circle(x + 292, y + 66, 20, (232, 196, 90))
    cv.text(x + 283, y + 54, "$", INK, 3, bold=True)
    # small flags
    for fx in (x + 30, x + 60):
        cv.vline(fx, y + 52, 26, INK, 2)
        cv.fill_rect(fx + 2, y + 52, 18, 6, RED)
        cv.fill_rect(fx + 2, y + 58, 18, 6, WHITE)
        cv.fill_rect(fx + 2, y + 64, 18, 6, NAVY)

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

# ---------------------------------------------------------------- data
# (num, tag, headline, summary, source, veracity, scene, panel_bg)
PANELS_ROW1 = [
    (1, "1 · EASTERN EUROPE · UKRAINE — WAR",
     "Kyiv toll rises to 25 as embassies reel",
     "Overnight toll across Ukraine reaches 25; German embassy, opera house and Dutch and Austrian missions were hit in the Dec 2 strikes.",
     "BBC", "CONFIRMED", scene_kyiv),
    (2, "2 · EAST ASIA · CHINA — DIPLOMACY",
     "Kim tours Tianjin on day 2 in China",
     "Tea and a tour in Tianjin as Xi and Kim pledge closer ties. The arrival and talks were Dec 2; no departure yet.",
     "Straits Times", "REPORTED", scene_kim),
    (3, "3 · NORTH AMERICA · U.S. — POLITICS",
     "Trump urges Congress: $1.5T for the military",
     "The president presses Congress for a $1.5 trillion defence budget, a record ask for the armed forces.",
     "Reuters", "CONFIRMED", scene_trump),
]
PANELS_ROW2 = [
    (4, "4 · SOUTH ASIA · BANGLADESH",
     "Hasina return put off",
     "Ex-PM will not return on Dec 16; an aide warns her execution would be shown live.",
     "ToI", "REPORTED", scene_hasina),
    (5, "5 · U.S. · NEW YORK",
     "JFK Terminal 6 opens",
     "$4.2B terminal opens Thursday, the first new one at JFK since 2008. Terminal 7 closes.",
     "AeroTime", "CONFIRMED", scene_jfk),
    (6, "6 · SPACE · NASA",
     "Clipper swings by Earth",
     "The probe uses Earth's gravity as a slingshot to Jupiter, with radar tests on the flyby.",
     "NASA", "OFFICIAL", scene_clipper),
    (7, "7 · MIDDLE EAST · SYRIA",
     "US arms cleared for Syria",
     "First US arms green light since Assad's fall, backing the new Damascus government.",
     "Reuters", "CONFIRMED", scene_syria),
    (8, "8 · U.S. · CALIFORNIA",
     "California sues Kalshi",
     "The state says the market runs illegal sports betting. AG Bonta leads the case.",
     "LA Times", "CONFIRMED", scene_kalshi),
]
PANELS_ROW3 = [
    (9, "9 · SCIENCE · U.S.",
     "Dire-wolf pups unveiled",
     "Colossal unveils pups Baer and Ghost; its engineered canid pack now numbers five.",
     "Colossal", "REPORTED", scene_wolves),
    (10, "10 · U.S. · LAW",
     "Court clears Hasan execution",
     "Appeals court lifts the block on the firing-squad execution. It had not yet happened.",
     "AP", "CONFIRMED", scene_hasan),
    (11, "11 · EUROPE · FRANCE",
     "Poverty at 30-year high",
     "INSEE: the poverty rate in metropolitan France is the highest since 1996.",
     "INSEE", "OFFICIAL", scene_france),
    (12, "12 · S. AMERICA · BOLIVIA",
     "Tear gas in La Paz",
     "Police disperse striking drivers with tear gas on day 3 of the transport stoppage.",
     "Anadolu", "CONFIRMED", scene_bolivia),
    (13, "13 · MIDDLE EAST · YEMEN",
     "Houthi launch pad destroyed",
     "The coalition says it hit a missile site in Hajjah after an attack aimed at Jazan.",
     "Al Arabiya", "REPORTED", scene_yemen),
]
ALSO_ON = [
    "14 Nov first month over 2C — BBC",
    "15 Oil rally extends — Business Times",
    "16 Persons with Disabilities Day — UN",
    "17 World Aquatics Day 3 — World Aquatics",
    "18 Iron Man trailer drops — Marvel",
    "19 Egypt recovers antiquities — Gazette",
    "20 NZ activists block railway — RNZ",
    "21 Artificial retina in trials — Asahi",
    "22 SOHO observatory turns 31 — EarthSky",
    "23 Asian stocks set to gain — Bloomberg",
    "24 Thai petrol up 0.75 baht — Nation",
    "25 Iraq, Iran leaders talk — Al Arabiya",
    "26 Supreme Abloh box logo — Supreme",
    "27 Level 4 trucks for Japan — S. Titan",
]
DAYPARTS = [
    ("OVERNIGHT", "Kim tours Tianjin"),
    ("MORNING", "JFK Terminal 6 opens"),
    ("MIDDAY", "Europa Clipper flyby"),
    ("AFTERNOON", "Trump seeks $1.5T"),
    ("EVENING", "Court clears Hasan case"),
    ("TONIGHT", "Tear gas in La Paz"),
]
DATE_CHECK = [
    "LEFT OUT ON PURPOSE — they broke before Thursday: Buffett's death (Dec 2) · BBC Israel-Palestine review (Dec 2) ·",
    "elephants in Botswana (Dec 2) · wildlife crossing opened (Dec 2) · Michael Caine died Dec 1 · UN Lebanon report (Dec 2) ·",
    "Mauritania boat toll (Dec 2) · Bassam Hassan extradition (Dec 2) · China space-weapon confirmation (Dec 2).",
    "NOT YET: the Hasan execution itself · Kim's departure from China · Fed decides 9 Dec · India's RBI decides 4 Dec.",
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
    scene(cv, x + 1, y + 1, w - 2, img_h)
    cv.hline(x, y + img_h + 1, w, INK, 1)
    ty = y + img_h + 6
    cv.text(x + 6, ty, tag, RED, 1, bold=True)
    hl = wrap(head, (w - 12) // 12)
    assert len(hl) <= 2, "headline too long: %r -> %r" % (head, hl)
    hy = ty + 12
    for ln in hl:
        cv.text(x + 6, hy, ln, INK, 2, bold=True)
        hy += 15
    sl = wrap(summ, (w - 12) // 6)
    assert len(sl) <= 3, "summary too long: %r -> %r" % (summ, sl)
    sy = hy + 4
    for ln in sl:
        cv.text(x + 6, sy, ln, BODY, 1)
        sy += 9
    syy = y + h - 14
    cv.text(x + 6, syy, "SOURCE: " + src, GREY, 1)
    pw = len(ver) * 6 + 8
    draw_pill(cv, x + w - 6 - pw, syy - 2, ver)

# ---------------------------------------------------------------- map
def map_xy(lon, lat):
    return (16 + (lon + 170) * 484.0 / 360.0,
            750 + (75 - lat) * 132.0 / 140.0)

LAND_BLOBS = [  # (cx_lon, cy_lat, rx_deg, ry_deg)
    (-100, 50, 44, 20), (-152, 64, 16, 7), (-92, 20, 10, 7),
    (-85, 42, 18, 12), (-115, 45, 16, 12),
    (-85, 32, 20, 9), (-42, 73, 9, 4),
    (-60, -5, 16, 20), (-68, -32, 8, 12), (-55, -18, 10, 12),
    (12, 52, 22, 11), (-2, 54, 4, 4), (16, 62, 7, 5),
    (18, 8, 16, 16), (26, -18, 11, 13), (20, -5, 12, 14),
    (44, 30, 11, 7), (45, 20, 9, 8),
    (95, 50, 42, 17), (70, 55, 18, 10), (115, 55, 16, 10),
    (78, 21, 8, 11), (103, 14, 9, 8), (115, -3, 10, 4),
    (134, -25, 15, 9), (139, 37, 4, 6),
]
# (num, dot_lon, dot_lat, disc_dx, disc_dy) — disc offsets in px.
PINS = [
    (1, 30.5, 50.4, 0, 0),
    (2, 117.2, 39.1, 0, 0),
    (3, -77.0, 38.9, -20, -8),
    (4, -95.0, 62.0, -5, -2),
    (5, -73.8, 40.6, 14, -14),
    (6, -80.6, 28.4, 10, -2),
    (7, 36.3, 33.5, 8, 0),
    (8, -121.5, 38.6, -12, -10),
    (9, -96.8, 32.8, 12, 12),
    (10, -97.8, 31.1, -16, -2),
    (11, 2.35, 48.85, -12, -6),
    (12, -68.1, -16.5, 0, 0),
    (13, 43.6, 15.7, -3, 0),
]

def draw_map(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, PAPER)
    cv.rect(x, y, w, h, INK, 1)
    cv.text(x + 6, y + 6, "WHERE IT HAPPENED — PINS 1–13", RED, 1, bold=True)
    mx, my = x + 4, y + 18
    mw, mh = w - 8, h - 22
    cv.fill_rect(mx, my, mw, mh, SEA)
    # land blobs (drawn in map-local coords: map_xy is absolute)
    for clon, clat, rxd, ryd in LAND_BLOBS:
        cx, cy = map_xy(clon, clat)
        rx = rxd * 484.0 / 360.0
        ry = ryd * 132.0 / 140.0
        cv.ellipse(int(cx), int(cy), int(rx), int(ry), LAND)
    # pin discs + leader lines + dots
    for num, dlon, dlat, ddx, ddy in PINS:
        dx, dy = map_xy(dlon, dlat)
        px, py = int(dx) + ddx, int(dy) + ddy
        if ddx or ddy:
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
    cv.text(1024 - 10 - text_w("27 STORIES · 9 REGIONS · THU 3 DEC 2026", 1),
            11, "27 STORIES · 9 REGIONS · THU 3 DEC 2026", INK, 1, bold=True)
    cv.hline(10, 26, 1004, INK, 2)
    # masthead
    cv.text_c(512, 32, "Thursday 3 December 2026", INK, 6, bold=True)
    # deck
    cv.text_c(512, 80, "Kyiv toll rises to 25; Kim tours Tianjin; Trump seeks $1.5T for the military.",
              BODY, 2)
    # chips row
    chips = [("27", " STORIES"), ("9", " REGIONS"), ("28", " SOURCES · 13 FIELDS")]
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
    # row 1: 3 large panels
    for i, p in enumerate(PANELS_ROW1):
        draw_panel(cv, 10 + i * 338, 164, 328, 208, p, 104)
    # row 2: 5 small panels
    for i, p in enumerate(PANELS_ROW2):
        draw_panel(cv, 10 + i * 202, 378, 196, 168, p, 60)
    # row 3: 5 small panels
    for i, p in enumerate(PANELS_ROW3):
        draw_panel(cv, 10 + i * 202, 552, 196, 168, p, 60)
    # bottom row: map + also on
    draw_map(cv, 10, 726, 496, 162)
    ax, ay, aw, ah = 516, 726, 498, 162
    cv.fill_rect(ax, ay, aw, ah, PAPER)
    cv.rect(ax, ay, aw, ah, INK, 1)
    cv.text(ax + 6, ay + 6, "AND ALSO — STORIES 14–27", RED, 1, bold=True)
    for j, item in enumerate(ALSO_ON):
        col, row = divmod(j, 7)
        ix = ax + 6 + col * 246
        iy = ay + 22 + row * 19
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
