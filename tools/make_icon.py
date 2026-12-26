#!/usr/bin/env python3
"""Programmsymbol der LED-Maschine: eine Leuchttafel mit der Schrift "LED".

Erzeugt LEDMasch/lmicon.goh (64x40, 48x30, 32x20, 15x15 - 4 Bit mit Maske),
icon/led-64x40.pcx zum Nachbearbeiten im Icon-Editor und icon/vorschau.png.
Aufruf: python3 tools/make_icon.py        (braucht numpy und Pillow)
Copyright 2026 Johannes Moeller, Syhra - Apache License 2.0"""
from pathlib import Path
import numpy as np
from PIL import Image

EGA = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),(170,170,170),
       (85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),(255,85,255),(255,255,85),(255,255,255)]
BLACK, LGREY, DGREY, WHITE, LCYAN, YEL, LRED = 0, 7, 8, 15, 11, 14, 12

# Buchstaben als LEDs; jede Zeile der Tafel ist eine Zeichenkette
LED = ["#...###.##.",
       "#...#...#.#",
       "#...##..#.#",
       "#...#...#.#",
       "###.###.##."]
MINI = ["#..", "#..", "#..", "###"]

def panel(w, h, p, text, colors):
    """Tafel w x h mit LEDs im Abstand p, Text mittig, zwei Fuesse"""
    a = np.full((h, w), -1)
    foot = max(1, h // 10)
    b = h - foot
    a[:b, :] = BLACK; a[1:b-1, 1:w-1] = LGREY
    a[1, 1:w-1] = WHITE; a[1:b-1, 1] = WHITE            # Lichtkante
    m = 3 if w > 40 else 2
    a[m:b-m, m:w-m] = BLACK
    for x in (w // 5, w - w // 5 - max(2, w // 16)):
        a[b:, x:x + max(2, w // 16)] = BLACK
    cols, rows = (w - 2*m - 1) // p, (b - 2*m - 1) // p
    ox, oy = m + (w - 2*m - cols*p + 1) // 2, m + (b - 2*m - rows*p + 1) // 2
    tx, ty = (cols - len(text[0])) // 2, (rows - len(text)) // 2
    d = p - 1
    for r in range(rows):
        for c in range(cols):
            on = 0 <= r-ty < len(text) and 0 <= c-tx < len(text[0]) and text[r-ty][c-tx] == '#'
            col = colors[min(2, (c-tx) // 4)] if on else None
            y, x = oy + r*p, ox + c*p
            if on: a[y:y+d, x:x+d] = col
            elif d > 1: a[y + d//2, x + d//2] = DGREY
    return a

def raw(p):
    """unkomprimiertes 4-Bit-Bitmap mit Maske, je Zeile Maske und Punkte"""
    out = []; h, w = p.shape
    for r in p:
        out += [int(''.join('1' if v >= 0 else '0' for v in r[x:x+8]).ljust(8, '0'), 2) for x in range(0, w, 8)]
        v = [max(int(q), 0) for q in r] + [0]*(w & 1); out += [v[i] << 4 | v[i+1] for i in range(0, len(v), 2)]
    return out

root = Path(__file__).resolve().parent.parent
C3 = (LCYAN, YEL, LRED)
pics = [('LMLargeIconMoniker', 'large', 'icon', panel(64, 40, 4, LED, C3)),
        ('LMSmallIconMoniker', 'standard', 'icon', panel(48, 30, 3, LED, C3)),
        ('LMTinyIconMoniker', 'tiny', 'icon', panel(32, 20, 2, LED, C3)),
        ('LMMiniIconMoniker', 'tiny', 'tool', panel(15, 15, 2, MINI, C3))]
out = ['/* Erzeugt von tools/make_icon.py - Symbol der LED-Maschine */\n\n']
for name, size, style, p in pics:
    h, w = p.shape; d = raw(p)
    out.append('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n    color = color4;\n'
               '    cachedSize = %d, %d;\n    gstring {\n\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
               '%s,\n\tGSEndString()\n    }\n}\n\n' % (name, size, style, w, h, len(d)+6, w, h,
               ',\n'.join('\t\t'+', '.join('0x%02x' % v for v in d[i:i+16]) for i in range(0, len(d), 16))))
(root/'LEDMasch/lmicon.goh').write_text(''.join(out), newline='\n')
big = pics[0][3]
im = Image.fromarray(np.where(big < 0, 15, big).astype(np.uint8), 'P'); im.putpalette(sum(map(list, EGA), []) + [0]*720)
im.save(root/'icon/led-64x40.pcx')
sheet = Image.new('RGB', (760, 176), (170, 170, 170)); x = 8
for _, _, _, p in pics:
    a = np.array(EGA, np.uint8)[np.maximum(p, 0)]; a[p < 0] = 170
    i = Image.fromarray(a).resize((p.shape[1]*4, p.shape[0]*4), 0); sheet.paste(i, (x, 8)); x += i.width + 20
sheet.crop((0, 0, x, 176)).save(root/'icon/vorschau.png')
