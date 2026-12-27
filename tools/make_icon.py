#!/usr/bin/env python3
"""Programmsymbol von Kachelkater: der Kater neben drei bunten Kacheln.

Erzeugt Kachel/kkicon.goh (64x40, 48x30, 32x20, 15x15 - 4 Bit mit Maske),
icon/kachel-64x40.pcx zum Nachbearbeiten im Icon-Editor und icon/vorschau.png.
Aufruf: python3 tools/make_icon.py
Copyright 2026 Johannes Moeller, Syhra - Apache License 2.0"""
from pathlib import Path
from PIL import Image
import numpy as np
from zeichnen import C, EGA

E = [tuple(v/255 for v in c) for c in EGA]
BLACK, RED, LRED, BROWN, LGREY, YEL, WHITE, GREEN, LGREEN, BLUE, LBLUE = (E[i] for i in (0, 4, 12, 6, 7, 14, 15, 2, 10, 1, 9))

def tile(g, x, y, s, col, lt):
    g.poly([(x,y),(x+s,y),(x+s,y+s),(x,y+s)], col, BLACK, 1); g.poly([(x+2,y+s-3),(x+2,y+2),(x+s-3,y+2)], None, lt, 1.5, False)
def head(g, x, y, s):
    """Katerkopf, s = halbe Breite"""
    p = lambda *q: [(x+a*s, y+b*s) for a, b in q]
    for d in (-1, 1): g.poly(p((d*.95,-.1),(d*.9,-1.25),(d*.25,-.75)), BROWN, BLACK, 1); g.poly(p((d*.8,-.5),(d*.78,-.95),(d*.5,-.7)), LRED, None)
    g.ell(x, y, s*1.08, s*.88, YEL, BLACK, 1)
    for d in (-.3, 0, .3): g.poly(p((d,-.8),(d*.9,-.45)), None, BROWN, 1.6, False)
    g.ell(x, y+.42*s, .55*s, .36*s, WHITE, None)
    for d in (-1, 1): g.ell(x+d*.48*s, y-.08*s, .2*s, .27*s, BLACK, None)
    g.poly(p((-.17,.18),(.17,.18),(0,.36)), LRED, None)
    if s > 9: g.poly(p((-.3,.5),(-.12,.6),(0,.42),(.12,.6),(.3,.5)), None, BLACK, .9, False)
def icon(w, h):
    if w == 15: g = C(15, 15, 0, 0, 8); head(g, 7.5, 8.6, 6)
    else:
        g = C(64, 40, 0, 0, h/5)
        tile(g, 2, 3, 12.5, RED, LRED); tile(g, 2, 15.5, 12.5, GREEN, LGREEN); tile(g, 14.5, 15.5, 12.5, BLUE, LBLUE)
        g.poly([(1,30),(63,30),(63,36),(1,36)], BROWN, BLACK, 1); g.poly([(2.4,31.4),(61.6,31.4)], None, YEL, 1.2, False)
        head(g, 44, 17.6, 14.4)
    rgb, al = g.rgba(); d = ((rgb[..., None, :]-np.array(EGA, float)[None, None])**2).sum(3)
    return np.where(al >= .5, d.argmin(2), -1)

def raw(p):
    """unkomprimiertes 4-Bit-Bitmap mit Maske, je Zeile Maske und Punkte"""
    out = []; h, w = p.shape
    for r in p:
        out += [int(''.join('1' if v >= 0 else '0' for v in r[x:x+8]).ljust(8, '0'), 2) for x in range(0, w, 8)]
        v = [max(int(q), 0) for q in r]+[0]*(w & 1); out += [v[i] << 4 | v[i+1] for i in range(0, len(v), 2)]
    return out

root = Path(__file__).resolve().parent.parent
out = ['/* Erzeugt von tools/make_icon.py - Kachelkater-Symbol */\n\n']; pics = []
for name, size, style, w, h in (('KKLargeIconMoniker', 'large', 'icon', 64, 40), ('KKSmallIconMoniker', 'standard', 'icon', 48, 30),
                                ('KKTinyIconMoniker', 'tiny', 'icon', 32, 20), ('KKMiniIconMoniker', 'tiny', 'tool', 15, 15)):
    p = icon(w, h); assert p.shape == (h, w), p.shape; pics.append(p); d = raw(p)
    out.append('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n    color = color4;\n'
               '    cachedSize = %d, %d;\n    gstring {\n\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
               '%s,\n\tGSEndString()\n    }\n}\n\n' % (name, size, style, w, h, len(d)+6, w, h,
               ',\n'.join('\t\t'+', '.join('0x%02x' % v for v in d[i:i+16]) for i in range(0, len(d), 16))))
(root/'Kachel/kkicon.goh').write_text(''.join(out), newline='\n')
im = Image.fromarray(np.where(pics[0] < 0, 15, pics[0]).astype(np.uint8), 'P'); im.putpalette(sum(map(list, EGA), [])+[0]*720)
im.save(root/'icon/kachel-64x40.pcx')
sheet = Image.new('RGB', (840, 176), (170, 170, 170)); x = 8
for p in pics:
    a = np.array(EGA, np.uint8)[np.maximum(p, 0)]; a[p < 0] = 170
    i = Image.fromarray(a).resize((p.shape[1]*4, p.shape[0]*4), 0); sheet.paste(i, (x, 8)); x += i.width+20
sheet.crop((0, 0, x, 176)).save(root/'icon/vorschau.png')
