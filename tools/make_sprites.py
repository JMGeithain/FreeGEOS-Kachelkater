#!/usr/bin/env python3
"""Zeichnet die Bilder von Kachelkater (Kacheln, Kater, Flammen, Stube) und
schreibt Kachel/kksprite.goh sowie die Liste der Bloecke in kachel.gp.

Alle Bilder benutzen eine eigene Palette aus 16 Reihen zu 16 Helligkeiten:
Farbe = 16 * Reihe + Helligkeit. Die Kacheln TILE0 .. TILE7 sind grau
gezeichnet; das Programm setzt ihre Farbreihe ein (MakeTiles in kkmal.goh).

Aufruf: python3 tools/make_sprites.py    (braucht numpy, pillow, cairocffi)
Copyright 2026 Johannes Moeller, Syhra - Apache License 2.0"""
from pathlib import Path
from PIL import Image
from zeichnen import *

SCALES = (8, 11, 14, 17)

# ------------------------------------------------------------- Die Palette
RAMPS = [('000000','7f7f7f','ffffff'),    # 0 grau
         ('5c452c','d8bf94','fffae8'),    # 1 Creme: Ofen, Bildkacheln
         ('400810','cc3038','ffb0a8'),    # 2 rot       \
         ('4c1c04','e4761c','ffd49c'),    # 3 orange     |
         ('503604','e8b41c','fff4a8'),    # 4 gelb       |
         ('0a3212','489c32','c8f090'),    # 5 gruen      | die Kacheln
         ('0a1c50','3470c8','b4dcff'),    # 6 blau       |
         ('2c0e48','8e4cb6','eac8fc'),    # 7 violett    |
         ('04302e','22988e','b0f0e2'),    # 8 tuerkis   /
         ('180e0a','64463a','b49a86'),    # 9 dunkles Braun, Umriss
         ('101218','525866','ccd2dc'),    # 10 Eisen
         ('3c200e','a86c3c','ecc48c'),    # 11 Dielen, Regal
         ('080c28','2c4288','b0c8f0'),    # 12 Nachthimmel
         ('34483e','84a48c','e0eedc'),    # 13 Tapete
         ('7a3440','f0988c','ffe4d4'),    # 14 rosa
         ('6c2e0a','ea9038','ffdca4')]    # 15 Katerfell
def ramps():
    p = []
    for r in RAMPS:
        a, b, c = (np.array(hexc(h))*255 for h in r)
        for i in range(16): t = i/15; p.append(a+(b-a)*t*2 if t < .5 else b+(c-b)*(t*2-1))
    return np.round(np.array(p)).astype(int)
PAL = ramps()
def topal(rgb):
    v = rgb.reshape(-1, 3); wt = np.array([.8, 1.1, .7]); u, inv = np.unique(np.round(v).astype(int), axis=0, return_inverse=True)
    d = (((u[:, None]-PAL[None])*wt)**2).sum(2); return d.argmin(1)[inv.reshape(-1)].reshape(rgb.shape[:2])
def gray(v): return (v/15,)*3
W1 = (1, 1, 1); DK = hexc('1c1418')

# --------------------------------------------------------------- Die Kacheln
def ornament(g, k, col, w=0):
    """Muster k um (15, 15); jede Farbe hat ihr eigenes"""
    def f(pts): g.blob(pts, col, None)
    if k == 0:                                       # Herz
        f([(15,21.6),(9.4,15.6),(9.6,11),(12.4,9.8),(15,12.2),(17.6,9.8),(20.4,11),(20.6,15.6)])
    elif k == 1:                                     # Blatt
        for a in (0, 120, 240):
            t = math.radians(a); g.ell(15+4.2*math.sin(t), 15.4-4.2*math.cos(t), 2.3, 4.3, col, None, rot=a)
    elif k == 2:                                     # Stern
        p = []
        for i in range(10): t = math.pi*i/5; r = 7.4 if not i & 1 else 3.3; p.append((15+r*math.sin(t), 15.5-r*math.cos(t)))
        g.poly(p, col, None)
    elif k == 3:                                     # Klee
        for a in range(4): t = math.pi/4+math.pi/2*a; g.ell(15+3.5*math.cos(t), 15+3.5*math.sin(t), 3.1, 3.1, col, None)
    elif k == 4:                                     # Bluete
        for a in range(6): t = math.tau*a/6; g.ell(15+4.8*math.cos(t), 15+4.8*math.sin(t), 2.3, 2.3, col, None)
        g.ell(15, 15, 2, 2, col, None)
    elif k == 5:                                     # Raute
        for r, q in ((7.6, True), (4.6, False), (2.2, True)):
            g.poly([(15,15-r),(15+r,15),(15,15+r),(15-r,15)], col if q else gray(8.2), None)
    elif k == 6:                                     # Ringe
        for r, q in ((7, True), (4.9, False), (2.7, True)): g.ell(15, 15, r, r, col if q else gray(8.2), None)
def kachel(z, k):
    """30 x 30, deckend; Grau = Helligkeit in der Farbreihe"""
    g = C(30, 30, 0, 0, z)
    g.c.set_source_rgb(*gray(1.6)); g.c.paint()
    r = 3.2
    def rund(i, r, col):
        g.c.new_path(); a, b = i, 30-i
        g.c.arc(b-r, a+r, r, -math.pi/2, 0); g.c.arc(b-r, b-r, r, 0, math.pi/2); g.c.arc(a+r, b-r, r, math.pi/2, math.pi); g.c.arc(a+r, a+r, r, math.pi, 1.5*math.pi); g.c.close_path()
        g.c.set_source_rgb(*col); g.c.fill()
    rund(.7, 3.2, gray(4.4))                         # unten und rechts dunkel
    g.c.save(); g.c.translate(-.55, -.55); rund(1.25, 3, gray(12.6)); g.c.restore()
    rund(3, 2.4, gray(6.4)); rund(3.3, 2.4, gray(8.2))
    if k < 7:
        g.c.save(); g.c.translate(.6, .8); ornament(g, k, gray(5.4)); g.c.restore()
        ornament(g, k, gray(11.2))
    else: rund(3.3, 2.4, gray(11.6))
    # Glanz der Glasur
    g.poly([(5.2,9.4),(5.2,6.8),(6.9,5.2),(10.6,5.2)], None, gray(14.6), 1.5, False); g.ell(13.2, 5.3, .9, .8, gray(14.4), None)
    return g
def motiv(z, k):
    """Bild auf der hellen Kachel, Bezugspunkt Mitte"""
    g = C(24, 24, 12, 12, z); c = 12
    if k == 0:                                       # Fisch
        g.blob([(16,12),(21.5,7.4),(20.6,12),(21.5,16.8)], hexc('3470c8'), OUT, 1.1)
        g.blob([(2,12.4),(6,7.6),(12,6.8),(17.5,12),(12,17.4),(6,16.8)], hexc('5a98e0'), OUT, 1.1)
        g.blob([(4,14),(9,15.6),(14,14.4),(10,16.6),(6,16)], hexc('b4dcff'), None)
        g.blob([(9,7),(11,4),(14,8)], hexc('3470c8'), OUT, .9)
        g.ell(6.2, 11, 1.7, 1.8, W1, None); g.ell(5.9, 11.1, .95, 1.1, DK, None)
        for x in (10.4, 13): g.blob([(x,9.6),(x+1.2,12),(x,14.4)], None, hexc('1e4a94'), .9, False)
    elif k == 1:                                     # Wollknaeuel
        g.blob([(15,18),(19,20.6),(22,18.4)], None, OUT, 2.6, False); g.blob([(15,18),(19,20.6),(22,18.4)], None, hexc('cc3038'), 1.4, False)
        g.ell(11.4, 11.6, 8.8, 8.8, hexc('d84048'), OUT, 1.1)
        for d in (-4, -.6, 2.8): g.blob([(4.4,11.6+d),(10.6,8.6+d),(17.6,10.8+d)], None, hexc('ff9c94'), 1.1, False)
        for d in (-2.6, .8): g.blob([(8+d,18.6),(12.4+d,13.8),(17+d,15.6)], None, hexc('8c1820'), 1.1, False)
    elif k == 2:                                     # Maus
        g.blob([(18,17),(22,15),(20.6,10.6),(22.4,8)], None, hexc('f0988c'), 1.5, False)
        for x, y in ((8.2,6.8),(13.4,6.4)): g.ell(x, y, 3, 3, hexc('a8a8a8'), OUT, 1); g.ell(x, y+.3, 1.6, 1.7, hexc('f0988c'), None)
        g.blob([(1.8,14.6),(6.6,8.8),(13,8.4),(19,13.4),(18.6,18.4),(6,18.6)], hexc('bcbcbc'), OUT, 1.1)
        g.ell(7, 12.8, 1.1, 1.3, DK, None); g.ell(2.2, 14.8, 1.3, 1.1, hexc('f0988c'), None)
        g.blob([(9,17),(13,17.4),(17,16.4)], None, hexc('eeeeee'), 1.6, False)
    else:                                            # Gloeckchen
        g.blob([(12,3.6),(9.6,2),(12,.8),(14.4,2)], None, hexc('503604'), 1.3)
        g.blob([(12,3.4),(16.4,6.6),(17.6,13),(20,17),(12,18.8),(4,17),(6.4,13),(7.6,6.6)], hexc('f0c030'), OUT, 1.1)
        g.blob([(9,7),(8,13),(7,15.6)], None, hexc('fff4a8'), 1.6, False)
        g.ell(12, 19.6, 2.3, 2.1, hexc('b07c10'), OUT, 1)
    return g

# -------------------------------------------------- Ziffern (eigene Formen)
SEG = {'0':[[(4,2.6),(8,2.6),(10,6),(10,12),(8,15.4),(4,15.4),(2,12),(2,6)]], '1':[[(3,6),(6.6,2.8),(6.6,15.4)]],
       '2':[[(2.4,5.4),(5,2.6),(8.6,3.2),(9.6,6.4),(2.4,15.2),(10,15.2)]], '3':[[(2.6,3.6),(6.4,2.6),(9.4,5),(8.8,7.8),(5.6,8.8),(9.2,10),(9.8,13),(6.6,15.4),(2.4,14.2)]],
       '4':[[(8,15.4),(8,2.8),(2,11.6),(10.4,11.6)]], '5':[[(9.4,2.8),(3.4,2.8),(2.8,8.2),(7,7.4),(10,10.4),(9,14),(5.6,15.4),(2.2,14)]],
       '6':[[(8.8,3),(4.6,4.6),(2.2,10),(3.2,14.4),(7,15.4),(10,12.4),(8.4,9),(4.6,8.8),(2.6,11.4)]], '7':[[(2.2,2.8),(10,2.8),(5.2,15.4)]],
       '8':[[(6,8.6),(2.8,6.4),(3.4,3.4),(6,2.6),(8.6,3.4),(9.2,6.4),(6,8.6),(2.4,11.4),(3.2,14.6),(6,15.4),(8.8,14.6),(9.6,11.4),(6,8.6)]],
       '9':[[(3.2,15),(7.4,13.4),(9.8,8),(8.8,3.6),(5,2.6),(2,5.6),(3.6,9),(7.4,9.2),(9.4,6.6)]], '+':[[(6,5.4),(6,13.4)],[(2,9.4),(10,9.4)]]}
def ziffer(z, ch):
    g = C(12, 18, 0, 0, z)
    for col, w in ((OUT, 4), (hexc('fff4a8'), 2.1)):
        for p in SEG[ch]: g.poly(p, None, col, w, False)
    return g
def krone(z):
    g = C(26, 20, 13, 10, z)
    g.poly([(3,17),(2,5),(8,10),(13,2.4),(18,10),(24,5),(23,17)], hexc('f0c030'), OUT, 1.2); g.poly([(4,14.4),(22,14.4),(22,16.2),(4,16.2)], hexc('b07c10'), None)
    for x, y in ((2.6,5),(13,3),(23.4,5)): g.ell(x, y, 1.8, 1.8, hexc('e85058'), OUT, .8)
    return g

# ------------------------------------------------------------------ Der Kater
FUR, FURD, FURL, BELLY, PINK = hexc('ea9038'), hexc('b45c18'), hexc('ffc070'), hexc('fff0dc'), hexc('f0988c')
def ohren(g, cx, y):
    for s in (-1, 1):
        g.blob([(cx+s*9,y+4),(cx+s*17,y-13),(cx+s*21,y-14),(cx+s*28,y+3),(cx+s*27,y+13),(cx+s*13,y+8)], FUR)
        g.blob([(cx+s*15,y+2),(cx+s*19,y-8),(cx+s*24,y+4)], PINK, None)
def streifen(g, pts, w=2.8): g.blob(pts, None, FURD, w, False)
def kopf(g, cx, y):
    """y = Oberkante der Stirn"""
    ohren(g, cx, y+4)
    g.blob([(cx,y),(cx+19,y+5),(cx+31,y+22),(cx+27,y+38),(cx+13,y+46),(cx-13,y+46),(cx-27,y+38),(cx-31,y+22),(cx-19,y+5)], FUR)
    for d in (-7, 0, 7): streifen(g, [(cx+d,y+3+abs(d)*.2),(cx+d*.8,y+12-abs(d)*.3)])
    for s in (-1, 1):
        streifen(g, [(cx+s*30,y+21),(cx+s*24,y+22)], 2.4); streifen(g, [(cx+s*30,y+29),(cx+s*25,y+29)], 2.4)
        g.ell(cx+s*7, y+36.5, 9.5, 7.6, BELLY, None)
    for s in (-1, 1):
        g.ell(cx+s*21, y+33, 3.8, 2.6, hexc('ffb494'), None)
        for d in (0, 1): g.poly([(cx+s*14,y+35+d*3),(cx+s*35,y+32+d*6.4)], None, hexc('fffae8'), 1, False)
    g.blob([(cx-3.6,y+30.4),(cx+3.6,y+30.4),(cx,y+34.4)], hexc('d86870'), OUT, .8)
def halsband(g, cx, y):
    g.blob([(cx-17,y-2),(cx,y+3),(cx+17,y-2),(cx+16,y+3),(cx,y+8.4),(cx-16,y+3)], hexc('3470c8'), OUT, 1); g.ell(cx, y+8.6, 4.2, 4.2, hexc('f0c030'), OUT, 1); g.poly([(cx-2.6,y+9),(cx+2.6,y+9)], None, OUT, 1, False)
def kater(z, jubel=False):
    """sitzt von vorn; Bezugspunkt: Mitte der Pfoten"""
    g = C(100, 116, 50, 110, z); cx = 50; y = 14
    g.blob([(cx,56),(cx+19,62),(cx+28,86),(cx+27,106),(cx+14,110),(cx-14,110),(cx-27,106),(cx-28,86),(cx-19,62)], FUR)
    for s in (-1, 1):
        streifen(g, [(cx+s*26.5,84),(cx+s*19,85)]); streifen(g, [(cx+s*28,93),(cx+s*20,93.5)])
    g.blob([(cx,62),(cx+12,69),(cx+14,88),(cx+8,101),(cx-8,101),(cx-14,88),(cx-12,69)], BELLY, None)
    for s in (-1, 1):                                # Hinterpfoten
        g.ell(cx+s*20, 106, 10.5, 6, FUR); g.ell(cx+s*22, 107.4, 7, 3.4, BELLY, None)
    if jubel:
        for s in (-1, 1):
            g.blob([(cx+s*15,64),(cx+s*28,58),(cx+s*37,42),(cx+s*43,36),(cx+s*48,41),(cx+s*44,54),(cx+s*34,70),(cx+s*21,78)], FUR)
            g.ell(cx+s*43, 41.6, 5.8, 6.4, BELLY, OUT, 1); g.ell(cx+s*43, 43, 2.6, 2.2, PINK, None)
    else:
        for s in (-1, 1):
            g.blob([(cx+s*4,74),(cx+s*13,76),(cx+s*14,96),(cx+s*13,107),(cx+s*3,107),(cx+s*3,92)], FUR); g.ell(cx+s*8, 106, 6.6, 4.8, BELLY, OUT, 1.2)
            for d in (-2, 2): g.poly([(cx+s*8+d,105.6),(cx+s*8+d,108.6)], None, OUT, .9, False)
    kopf(g, cx, y); halsband(g, cx, 61); return g
def schlaf(z):
    """zusammengerollt; Bezugspunkt: Mitte unten"""
    g = C(112, 68, 56, 64, z)
    g.blob([(10,46),(16,26),(38,14),(66,12),(92,24),(102,44),(96,60),(60,64),(22,62)], FUR)
    for x in (56, 68, 80): streifen(g, [(x,13.5+abs(x-62)*.12),(x+4,26)], 3.2)
    g.blob([(98,44),(96,56),(70,60),(48,59),(40,54),(44,50),(66,52),(84,46)], FUR); g.blob([(48,58),(40,54),(44,50.4),(52,52),(53,57)], BELLY, OUT, 1)
    cx, y = 32, 22
    for s in (-1, 1):
        g.blob([(cx+s*7,y+3),(cx+s*13,y-10),(cx+s*17,y-11),(cx+s*22,y+4),(cx+s*20,y+11)], FUR); g.blob([(cx+s*12,y+1),(cx+s*15,y-6),(cx+s*19,y+4)], PINK, None)
    g.blob([(cx,y),(cx+16,y+4),(cx+25,y+18),(cx+21,y+32),(cx+10,y+38),(cx-10,y+38),(cx-21,y+32),(cx-25,y+18),(cx-16,y+4)], FUR)
    for d in (-5, 0, 5): streifen(g, [(cx+d,y+2.4),(cx+d*.8,y+9)], 2.3)
    for s in (-1, 1):
        g.ell(cx+s*5.6, y+30, 7.4, 5.8, BELLY, None); g.blob([(cx+s*7,y+20),(cx+s*11,y+22.6),(cx+s*16,y+20)], None, DK, 1.8, False); g.ell(cx+s*17, y+27, 3, 2, hexc('ffb494'), None)
    g.blob([(cx-3,y+25.4),(cx+3,y+25.4),(cx,y+28.6)], hexc('d86870'), OUT, .7); g.blob([(cx-4,y+31.6),(cx,y+30),(cx+4,y+31.6)], None, DK, 1.1, False)
    return g
def schwanz(z, k):
    """Bezugspunkt: Ansatz unten links"""
    g = C(44, 62, 4, 56, z)
    p = ([(6,54),(20,54),(29,44),(27,30),(31,18)], [(6,54),(21,54),(31,45),(32,30),(39,20)], [(6,54),(19,54),(27,43),(23,30),(22,16)])[k]
    g.blob(p, None, OUT, 11.6, False); g.blob(p, None, FUR, 8.8, False)
    a, b = p[-2:]; g.blob([((a[0]+b[0])/2, (a[1]+b[1])/2), b], None, BELLY, 8.8, False)
    g.blob([(p[2][0]-3,p[2][1]-4),(p[2][0]+3.4,p[2][1]-3)], None, FURD, 2.8, False); return g
def augen(z, k):
    """Bezugspunkt: Mitte zwischen den Augen"""
    g = C(48, 22, 24, 11, z); d = 13
    for s in (-1, 1):
        x = 24+s*d
        if k in 'LMRDU':
            g.ell(x, 11, 7, 7.6, hexc('b8e070'), DK, 1.3); px = x+{'L':-2.8,'R':2.8}.get(k, 0); py = 11+{'D':2.6,'U':-2.6}.get(k, 0)
            g.ell(px, py, 3.7, 5, DK, None); g.ell(px-1.3, py-2, 1.6, 1.7, W1, None)
        elif k == 'B': g.blob([(x-6,11),(x-3,13.4),(x+3,13.4),(x+6,11)], None, DK, 2.2, False)
        elif k == 'H': g.blob([(x-6,13.6),(x-3,8.6),(x+3,8.6),(x+6,13.6)], None, DK, 2.5, False)
        else:
            g.ell(x, 12, 6.2, 6.6, hexc('b8e070'), DK, 1.2); g.ell(x, 13.4, 3.6, 4.4, DK, None); g.ell(x-1.2, 11.8, 1.5, 1.5, W1, None)
            g.blob([(x+s*6.6,7),(x,3.6),(x-s*6,1.8)], None, FURD, 2.2, False)
    return g
def mund(z, k):
    g = C(20, 16, 10, 3, z)
    if k: g.blob([(5,3.4),(10,4.6),(15,3.4),(13.6,9.6),(10,12.4),(6.4,9.6)], hexc('9c3040'), DK, 1.1); g.ell(10, 9.8, 2.8, 2, hexc('ff9c94'), None)
    else: g.blob([(4.4,4.6),(7.2,7),(10,4),(12.8,7),(15.6,4.6)], None, DK, 1.4, False)
    return g

# ------------------------------------------------------------------ Die Stube
def flamme(z, k):
    """Bezugspunkt: Mitte unten"""
    h = (24, 31, 27, 36)[k]; s = (-2.6, 1.6, 3, -1)[k]; g = C(34, 42, 17, 40, z)
    for f, c in ((1, 'dc3c1c'), (.74, 'f48c20'), (.46, 'ffdc58'), (.22, 'fffae0')):
        t = h*f; w = 13*f**.8; g.blob([(17,40),(17+w,37),(17+w*.92,40-t*.42),(17+w*.36+s*.5,40-t*.68),(17+s,40-t),(17-w*.46+s*.3,40-t*.6),(17-w*.95,40-t*.36),(17-w,37)], hexc(c), None)
    return g
def scheit(z):
    g = C(86, 16, 43, 14, z)
    for x0, x1, y in ((4,56,10.4),(30,82,10.4),(16,70,5.4)):
        g.poly([(x0,y-3.6),(x1,y-3.6),(x1,y+3.6),(x0,y+3.6)], hexc('7c4c2c'), OUT, 1.1); g.poly([(x0+3,y-1.4),(x1-6,y-1.4)], None, hexc('a87044'), 1.1, False); g.ell(x1, y, 2.6, 3.8, hexc('e0b07c'), OUT, .9)
    return g
def mond(z):
    g = C(26, 26, 13, 13, z); g.ell(13, 13, 11, 11, hexc('fff4c8'), None); g.ell(9.4, 10, 2.2, 2, hexc('e8d8a0'), None); g.ell(16, 16, 3, 2.6, hexc('e8d8a0'), None); return g
def tanne(z):
    h, w = 58, 40; g = C(w, h, w/2, h-2, z); x = w/2
    g.poly([(x-2.6,h-12),(x+2.6,h-12),(x+2.6,h-2),(x-2.6,h-2)], hexc('3c2418'), None)
    for i in range(3):
        t = 2-i; y0 = 2+t*13; r = 9+t*4.6; g.poly([(x,y0),(x+r,y0+19),(x+r*.4,y0+17),(x,y0+20),(x-r*.4,y0+17),(x-r,y0+19)], hexc('1c5444'), hexc('0a2c28'), .9)
        g.blob([(x,y0),(x+r*.55,y0+11),(x+r*.2,y0+9.4),(x,y0+12),(x-r*.25,y0+9),(x-r*.6,y0+11.6)], hexc('e8f0ff'), None)
    return g
def vorhang(z, s):
    """Bezugspunkt: obere Ecke aussen"""
    g = C(30, 92, 1 if s < 0 else 29, 2, z); X = (lambda v: 1+v) if s < 0 else (lambda v: 29-v)
    g.blob([(X(0),2),(X(26),2),(X(22),26),(X(9),52),(X(12),70),(X(11),90),(X(0),90)], hexc('c03840'), hexc('5c1018'), 1.2)
    for a, b, c in ((8,5,3), (16,11,7)): g.blob([(X(a),5),(X(b+1),34),(X(c),52),(X(c+1),86)], None, hexc('8c2028'), 1.5, False)
    g.blob([(X(0),50),(X(9),51),(X(10),54.6),(X(0),55)], hexc('f0c030'), hexc('503604'), .9); return g
def kissen(z):
    g = C(116, 30, 58, 16, z)
    g.blob([(4,14),(20,5),(58,3),(96,5),(112,14),(104,25),(58,28),(12,25)], hexc('3470c8'), OUT, 1.4); g.blob([(14,13),(30,8),(58,7),(86,8),(102,13),(58,17)], hexc('6ca4ec'), None)
    for x in (4, 112): g.ell(x, 15, 3.4, 3.4, hexc('f0c030'), OUT, 1)
    return g
def loch(z):
    g = C(30, 26, 15, 25, z); g.blob([(3,25),(3,12),(9,3.4),(15,2),(21,3.4),(27,12),(27,25)], hexc('140c08'), hexc('5c452c'), 1.6); return g
def maus(z, k):
    """schaut aus dem Loch, Bezugspunkt unten Mitte"""
    g = C(26, 24, 13, 23, z); x = 13; y = (15, 11)[k]
    g.c.rectangle(0, 0, 26, 23); g.c.clip()
    for s in (-1, 1): g.ell(x+s*6.6, y-4.6, 4, 4, hexc('b4b4b4'), OUT, 1); g.ell(x+s*6.6, y-4.2, 2.2, 2.3, PINK, None)
    g.blob([(x,y-5),(x+7,y-1),(x+7.6,y+8),(x+5,y+16),(x-5,y+16),(x-7.6,y+8),(x-7,y-1)], hexc('c8c8c8'), OUT, 1.1)
    for s in (-1, 1): g.ell(x+s*3, y+1, 1.2, 1.5, DK, None); g.poly([(x+s*2,y+5.4),(x+s*8,y+4.4)], None, OUT, .5, False)
    g.ell(x, y+4.6, 1.5, 1.2, hexc('d86870'), None); return g
def bild(z):
    """Kerze auf dem Sims"""
    g = C(16, 34, 8, 33, z); g.poly([(4,14),(12,14),(12,30),(4,30)], hexc('fff0dc'), OUT, 1); g.poly([(9.6,15),(11.4,15),(11.4,29),(9.6,29)], hexc('d8bf94'), None)
    g.poly([(1,30),(15,30),(13,33),(3,33)], hexc('f0c030'), OUT, 1); g.poly([(8,14),(8,11)], None, OUT, 1.1, False)
    g.blob([(8,2),(10.8,8),(8,12),(5.2,8)], hexc('f48c20'), None); g.blob([(8,5),(9.6,9),(8,11.4),(6.4,9)], hexc('ffe878'), None); return g
def goldstern(z, on):
    g = C(34, 34, 17, 18, z); p = []
    for i in range(10): a = math.pi*i/5; r = 15 if not i & 1 else 6.6; p.append((17+r*math.sin(a), 18-r*math.cos(a)))
    g.poly(p, hexc('e8b41c') if on else hexc('b4b4b4'), OUT if on else hexc('7f7f7f'), 1.4)
    if on: g.poly([(17,6),(13.6,13.6),(6,14.4),(11,19),(12,16),(16,14)], hexc('fff4a8'), None)
    return g
def puff(z, r):
    g = C(26, 22, 13, 14, z)
    for e, c in ((0, 'd8c4a4'), (1.1, 'fff6e4')):
        for x, y, q in ((-6,2,.62),(5,3,.6),(0,-2,.8)): g.ell(13+x*r-e*.4, 13+y*r-e*.4, 9*q*r-e, 8*q*r-e, hexc(c), None)
    return g

def sprites(z):
    S = {}
    for k in range(8): S['TILE%d'%k] = kachel(z, k)
    for k in range(4): S['MOT%d'%k] = motiv(z, k)
    for k in range(10): S['DIG%d'%k] = ziffer(z, str(k))
    S['PLUS'] = ziffer(z, '+'); S['CROWN'] = krone(z)
    for k in range(4): S['FIRE%d'%k] = flamme(z, k)
    S['LOGS'] = scheit(z); S['SIT'] = kater(z); S['CHEER'] = kater(z, True); S['SLEEP'] = schlaf(z)
    for k in range(3): S['TAIL%d'%k] = schwanz(z, k)
    for k in 'LMRDUBHS': S['EYE_'+k] = augen(z, k)
    for k in range(2): S['MOUTH%d'%k] = mund(z, k)
    S['MOON'] = mond(z); S['FIR'] = tanne(z); S['CURL'] = vorhang(z, -1); S['CURR'] = vorhang(z, 1)
    S['CUSHION'] = kissen(z); S['NICHE'] = loch(z); S['MOUSE0'] = maus(z, 0); S['MOUSE1'] = maus(z, 1); S['CANDLE'] = bild(z)
    S['GOLD'] = goldstern(z, True); S['GREY'] = goldstern(z, False)
    for i, r in enumerate((3, 5, 7.4)): S['STAR%d'%i] = stern(z, r)
    for i, r in enumerate((.5, .8, 1.1)): S['PUFF%d'%i] = puff(z, r)
    return S

# ------------------------------------------- Umrechnung fuer 256 und 16 Farben
EGAMIX = [[(1,0,0),(4,0,8),(6,8,8),(8,8,7),(10,7,7),(13,7,15),(15,15,15)],      # grau
          [(2,0,6),(4,6,8),(6,6,7),(8,7,14),(11,7,15),(15,15,15)],              # Creme
          [(1,0,0),(4,0,4),(8,4,4),(11,4,12),(13,12,12),(15,12,15)],            # rot
          [(2,0,6),(4,4,6),(8,12,6),(12,12,14),(15,14,15)],                     # orange
          [(2,0,6),(5,6,6),(8,6,14),(12,14,14),(15,14,15)],                     # gelb
          [(1,0,0),(4,0,2),(8,2,2),(11,2,10),(13,10,10),(15,10,15)],            # gruen
          [(1,0,0),(4,0,1),(8,1,9),(11,9,9),(13,9,11),(15,11,15)],              # blau
          [(1,0,0),(4,0,5),(8,5,5),(11,5,13),(13,13,13),(15,13,15)],            # violett
          [(1,0,0),(4,0,3),(8,3,3),(11,3,11),(13,11,11),(15,11,15)],            # tuerkis
          [(2,0,0),(5,0,6),(8,0,6),(10,8,6),(15,6,7)],                          # Braun
          [(2,0,0),(5,0,8),(8,8,8),(11,8,7),(15,7,15)],                         # Eisen
          [(2,0,6),(5,0,6),(9,6,6),(12,6,14),(15,6,14)],                        # Dielen
          [(3,0,0),(7,0,1),(10,1,1),(12,1,9),(15,9,11)],                        # Nacht
          [(3,0,8),(6,8,8),(9,8,7),(12,7,7),(15,7,15)],                         # Tapete
          [(3,4,8),(8,12,12),(12,12,15),(15,15,15)],                            # rosa
          [(3,0,6),(5,6,6),(9,6,14),(11,12,14),(15,14,15)]]                     # Fell
def tables():
    """je Farbe zwei Nummern, die sich schachbrettartig abwechseln"""
    lv = np.arange(6)*51; cube = np.array([(r, g, b) for r in lv for g in lv for b in lv], float); num = np.arange(216)+40
    gr = np.array([(17*i,)*3 for i in range(1, 15)], float); cube = np.vstack([cube, gr]); num = np.append(num, np.arange(17, 31))
    num = np.where(num == 40, 0, np.where(num == 255, 15, num)); wt = np.array([.9, 1.15, .7])
    def best(P, N, c, pen):
        i, j = np.triu_indices(len(P)); m = (P[i]+P[j])/2; q = ((P[i]-P[j])**2).sum(1)*pen; k = ((((m-c)*wt)**2).sum(1)+q).argmin(); return N[i[k]], N[j[k]]
    a = [best(cube, num, c, .035) for c in PAL]
    b = [EGAMIX[r][next(k for k in range(len(EGAMIX[r])) if i <= EGAMIX[r][k][0])][1:] for r in range(16) for i in range(16)]
    return [[p[0] for p in a], [p[1] for p in a], [p[0] for p in b], [p[1] for p in b]]

HEAD = """/***********************************************************************
 *
 *  PROJEKT:   Kachelkater 1.0 fuer FreeGEOS
 *  DATEI:     kksprite.goh  -  Palette und alle Bilder
 *
 *  ERZEUGT von tools/make_sprites.py - nicht von Hand aendern.
 *
 *  Jeder Chunk beginnt mit der Lage seiner Zeilen (je ein Wort), dann
 *  folgen die Zeilen als Lauflaengen; Aufbau siehe DrawRuns in kkmal.goh.
 *  Die Ziffer im Namen ist die Groesse 0 .. 3 (Variable szi im Programm).
 *
 *  TexWood ist die Maserung: 128 x 64 Punkte mit den Helligkeiten 0 .. 15,
 *  ein Byte je Punkt.
 *
 ***********************************************************************/

/* Die eigene Palette: 16 Reihen (Nummern CR_... in kachel.goc) zu 16
 * Helligkeiten, je Farbe Rot, Gruen, Blau */
"""
def main():
    root = Path(__file__).resolve().parent.parent
    sets = [sprites(z) for z in SCALES]; names = list(sets[0]); arr = lambda d, n=20: ',\n'.join('    '+','.join(map(str, d[i:i+n])) for i in range(0, len(d), n))
    out = [HEAD, 'static const byte palRGB[768] = {\n'+arr([int(v) for v in PAL.reshape(-1)], 24)+'\n};\n\n']
    T = tables()
    out.append('/* Ersatzfarben: [0], [1] = 256-Farben-Palette von GEOS, [2], [3] = die 16\n * Standardfarben; beide wechseln sich schachbrettartig ab */\nstatic const byte palMap[4][256] = {\n'+',\n'.join('  {\n'+arr([int(v) for v in t], 24)+'\n  }' for t in T)+'\n};\n\n')
    out.append('/* Nummern der Bilder (Index in sprTab und sprSize) */\n'); out += ['#define SP_%-10s %d\n'%(n, i) for i, n in enumerate(names)]
    out.append('#define SP_NUM        %d\n\n'%len(names)); res = []; prev = {}; total = 0
    for i in range(4):
        blk, size, body = 0, 0, []
        def flush():
            nonlocal blk, size, body
            if not body: return
            nm = 'Spr%d%02d'%(i, blk); res.append(nm); out.append('@start %s, data;\n\n'%nm+''.join(body)+'@end %s;\n\n'%nm); blk += 1; size = 0; body = []
        for n in names:
            rgb, al = sets[i][n].rgba()
            pix = np.clip(np.round(rgb[..., 0]/17), 0, 15).astype(int) if n[:4] == 'TILE' else np.where(al >= .5, topal(rgb), -1)
            prev[i, n] = pix; d = packed(pix); total += len(d); assert max(pix.shape) < 256, n
            if size+len(d) > 8000: flush()          # GEOS mag kleine Bloecke
            body.append('@chunk byte B%d_%s[] = {\n%s\n};\n\n'%(i, n, arr(d))); size += len(d)
        flush()
    res.append('SprTexWood'); out.append('@start SprTexWood, data;\n\n@chunk byte TexWood[] = {\n%s\n};\n\n@end SprTexWood;\n\n'%arr([int(v) for v in grain().reshape(-1)], 32)); total += 8192
    out.append('/* Verweise auf die Bilder: [szi] */\nstatic const optr sprTab[4][SP_NUM] = {\n')
    for i in range(4): out.append('  {\n'+',\n'.join('    '+', '.join('@B%d_%s'%(i, n) for n in names[k:k+5]) for k in range(0, len(names), 5))+'\n  },\n')
    out.append('};\n\n/* Breite, Hoehe und Bezugspunkt, damit zum Rechnen kein Bild geladen\n * werden muss */\nstatic const byte sprSize[4][SP_NUM][4] = {\n')
    for i in range(4): out.append('  {\n'+',\n'.join('    '+', '.join('{%d,%d,%d,%d}'%(sets[i][n].w, sets[i][n].h, sets[i][n].ax, sets[i][n].ay) for n in names[k:k+5]) for k in range(0, len(names), 5))+'\n  },\n')
    out.append('};\n'); (root/'Kachel/kksprite.goh').write_text(''.join(out), newline='\n')
    gp = root/'Kachel/kachel.gp'
    if gp.exists():
        a, rest = gp.read_text().split('# >>> Bilder\n'); _, e = rest.split('# <<< Bilder\n')
        gp.write_text(a+'# >>> Bilder\n'+''.join('resource %-12s lmem read-only shared\n'%r for r in res)+'# <<< Bilder\n'+e, newline='\n')
    print(len(names), 'Bilder,', len(res), 'Bloecke,', total, 'Bytes')
    # Uebersicht
    im = np.full((3000, 1100, 3), (132, 164, 140), np.uint8); y = m = 0; P8 = PAL.astype(np.uint8)
    for mode in (0, 1):
        i = 2 if mode == 0 else 0; x = 4; y += m+6; m = 0
        for n in names:
            p = prev[i, n]; h, w = p.shape
            if n[:4] == 'TILE': p = p+16*(int(n[4])+2 if n[4] != '7' else 1)
            if x+w > 1100: x = 4; y += m+4; m = 0
            col = P8[np.maximum(p, 0)]
            if mode: ch = (np.add.outer(np.arange(h), np.arange(w)) & 1); q = np.where(ch, np.array(T[3])[np.maximum(p, 0)], np.array(T[2])[np.maximum(p, 0)]); col = np.array(EGA, np.uint8)[q]
            t = im[y:y+h, x:x+w]; t[:] = np.where(p[..., None] < 0, t, col); x += w+4; m = max(m, h)
    Image.fromarray(im[:y+m+6]).save(root/'bilder/figuren.png')
if __name__ == '__main__': main()
