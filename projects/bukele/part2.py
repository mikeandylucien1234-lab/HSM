"""Partie 2 (vo1 87.2 -> 174.8) : question, titre, Salvador avant Bukele, guerre civile, gangs."""
import sys, math, numpy as np, cv2
from common import *
from PIL import Image, ImageDraw

OFF, END = 87.2, 174.8
E.DUR = END - OFF
E.FADEIN = False
def T(x): return x - OFF          # absolute voiceover time -> local time

E.IMG = dict(nb=A + "bukele_portrait.jpg", war=A + "guerre_civile.jpg")
E.build_bg = lambda: build_bg(True)
S = Scene()

SV, HT, ML, BF, FR, LA_ = LL(-88.9, 13.7), LL(-72.3, 18.9), LL(-2, 17), LL(-1.5, 12.3), LL(2.3, 46.5), LL(-118.2, 34.0)
NB = (2650, 3600)
MS, B18 = (1000, 2350), (1850, 2400)
NOTE_W, NOTE_C, NOTE_K = (3900, 2450), (950, 3400), (1850, 3450)

E.K = [(0, 2670, 3460, .9, 1), (.8, SV[0], SV[1], .9, 0), (T(95.5), SV[0], SV[1], 1.15, 0),
       (T(96.4), 2300, 950, .42, 0), (T(104.9), 2300, 950, .46, 0),
       (T(105.6), SV[0], SV[1] - 30, 1.55, 0), (T(110.5), SV[0], SV[1] - 30, 1.8, 0),
       (T(111.0), 1420, 2380, .95, -1), (T(120.4), 1420, 2380, 1.08, -1),
       (T(131.0), NOTE_W[0], NOTE_W[1], 1.05, 1), (T(143.9), NOTE_W[0], NOTE_W[1] + 20, 1.18, 1),
       (T(144.6), 820, 1030, .78, 0), (T(152.6), 820, 1030, .86, 0),
       (T(153.2), 1420, 2380, .95, 1), (T(160.6), 1420, 2380, 1.05, 1),
       (T(161.2), NOTE_C[0], NOTE_C[1], 1.05, -1), (T(169.0), NOTE_C[0], NOTE_C[1], 1.15, -1),
       (T(169.5), NOTE_K[0], NOTE_K[1], 1.1, 1), (E.DUR, NOTE_K[0], NOTE_K[1], 1.25, 1)]

S.FILLS = [("El Salvador", .9, T(111)), ("Haiti", T(96.6), T(100.6)), ("Mali", T(97.4), T(100.6)),
           ("Burkina Faso", T(97.4), T(100.6)), ("France", T(98.4), T(100.6)),
           ("El Salvador", T(144.4), T(152.8)), ("United States of America", T(144.8), T(147.5))]
S.TAGS = [(SV, "EL SALVADOR · AMÉRIQUE CENTRALE", 1.2, (40, 60)),
          (HT, "HAÏTI", T(96.8), (40, -70)),
          (ML, "MALI · BURKINA FASO", T(97.6), (40, -70)),
          (FR, "FRANCE", T(98.6), (40, -70)),
          (SV, "LE SALVADOR AVANT 2019", T(105.6), (40, -90)),
          (SV, "UN PAYS MARQUÉ PAR LA VIOLENCE", T(107.6), (40, 60)),
          ((MS[0], MS[1] + 120), "MARA SALVATRUCHA", T(117.0), (-260, 150)),
          (LA_, "ÉTATS-UNIS · LOS ANGELES", T(146.0), (40, -70)),
          (SV, "RENVOYÉS AU SALVADOR", T(149.0), (40, 60)),
          (((MS[0] + B18[0]) / 2, 2150), "UNE INFLUENCE QUI S'ÉTEND", T(153.4), (-200, -120)),
          ((B18[0], B18[1] + 150), "PAS SEULEMENT LA DROGUE", T(157.4), (-100, 140)),
          ((NOTE_K[0] + 250, NOTE_K[1] - 120), "EXTORSION", T(170.0), (60, -90))]
S.LINES = [(SV, HT, T(96.2), .6), (SV, ML, T(97.1), .7), (SV, FR, T(98.1), .7)]
S.ROUTES = [([LA_, LL(-112, 26), LL(-102, 19), LL(-94, 15), SV], T(145.2), 2.0)]
S.ELLS = [(MS, 270, 175, T(115.2), .45), (B18, 270, 175, T(119.0), .45)]

def note_lines(c, h, items):
    """underlines for the 26-pt lines of a paper made with title(30) + blank(18) + items(26)."""
    top, left = c[1] - h / 2, c[0] - NOTE_WD / 2 + 36
    out = []
    for k, (txt, t0) in enumerate(items):
        y = top + 121.6 + 44.2 * k + 32
        out.append(((left, y), (left + len(txt) * 15.7, y), t0, .4))
    return out
NOTE_WD = 760
S.UNDER = (note_lines(NOTE_W, 380, [("> UN PAYS FRAGILISÉ", T(133.2)), ("> DIFFICULTÉS ÉCONOMIQUES", T(135.5)),
                                     ("> INÉGALITÉS", T(137.2)), ("> MANQUE DE PERSPECTIVES", T(138.6))])
           + note_lines(NOTE_C, 380, [("> CONTRÔLE DES TERRITOIRES", T(161.6)), ("> EXTORSION DES COMMERÇANTS", T(162.6)),
                                       ("> MENACES SUR LES HABITANTS", T(164.8)), ("> RECRUTEMENT DES ADOLESCENTS", T(166.4))])
           + note_lines(NOTE_K, 300, [("> PAYER POUR AVOIR", T(171.0)), ("  LE DROIT DE TRAVAILLER", T(172.0))]))
S.SRC = [(0, "Photo : portrait officiel de Nayib Bukele"), (.8, "Carte : Natural Earth (domaine public)"),
         (T(100.6), ""), (T(105.4), "Carte : Natural Earth (domaine public)"), (T(110.9), ""),
         (T(120.6), "Photo : guerre civile salvadorienne, archives"), (T(131.1), ""),
         (T(144.4), "Carte : Natural Earth (domaine public)"), (T(152.9), "")]
E.draw_overlays = make_overlays(S)

# ---------- full-screen inserts ----------
_war = None
def war_frame(t):
    """vintage silent-film treatment of the civil-war photo, iris in/out, intertitle."""
    global _war
    if _war is None:
        im = cv2.imread(E.IMG["war"], cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255
        _war = im
    t0, t1, ti = T(120.6), T(131.1), T(127.4)
    rng = np.random.default_rng(int(t * 12))           # twos: 12 steps per second
    if t < ti:
        u = (t - t0) / (ti - t0); sc = 1.0 + .10 * u
        h, w = _war.shape; s = max(W / w, H / h) * sc
        M = np.array([[s, 0, W / 2 - s * w / 2 + 30 * u], [0, s, H / 2 - s * h / 2 - 10 * u]], np.float32)
        M[0, 2] += rng.normal(0, 1.5); M[1, 2] += rng.normal(0, 1.5)   # gate weave
        g = cv2.warpAffine(_war, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        g = np.clip((g - .5) * 1.15 + .5, 0, 1)
        sep_dark, sep_light = np.array([26, 38, 52], np.float32), np.array([172, 208, 226], np.float32)  # BGR
        f = sep_dark + (sep_light - sep_dark) * g[..., None]
        for _ in range(int(rng.integers(0, 3))):     # scratches
            x = int(rng.integers(100, W - 100)); f[:, x:x + 2] = f[:, x:x + 2] * .6 + 90
        for _ in range(25):                           # dust
            x, y = int(rng.integers(0, W)), int(rng.integers(0, H)); cv2.circle(f, (x, y), int(rng.integers(1, 4)), (20, 20, 20), -1)
    else:   # intertitle
        f = np.zeros((H, W, 3), np.float32) + 12
        pil = to_pil(f); d = ImageDraw.Draw(pil)
        d.rectangle([160, 140, W - 160, H - 140], outline=(220, 205, 175), width=4)
        d.rectangle([180, 160, W - 180, H - 160], outline=(220, 205, 175), width=2)
        for x, y in ((180, 160), (W - 180, 160), (180, H - 160), (W - 180, H - 160)):
            d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=RED)
        fs, fm = E.font(E.SERIF, 170), E.font(E.MONO, 44)
        s1 = "1980 – 1992"; w1 = fs.getbbox(s1)[2]; d.text(((W - w1) / 2, 360), s1, font=fs, fill=(236, 226, 205))
        s2 = "DOUZE ANS DE GUERRE CIVILE"; w2 = fm.getbbox(s2)[2]; d.text(((W - w2) / 2, 600), s2, font=fm, fill=RED)
        f = cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR).astype(np.float32)
    f *= 1 + rng.normal(0, .035)                      # flicker
    f += rng.normal(0, 13, (H, W, 1)).astype(np.float32)
    yy, xx = np.ogrid[:H, :W]; r = np.sqrt(((xx - W / 2) / (W * .55)) ** 2 + ((yy - H / 2) / (H * .55)) ** 2)
    f *= np.clip(1.25 - .75 * r, 0, 1)[..., None]
    # iris in / out
    R0 = math.hypot(W, H) / 2
    rad = R0 * min(E.ss((t - t0) / .6), 1 - E.ss((t - (t1 - .6)) / .6))
    mask = ((xx - W / 2) ** 2 + (yy - H / 2) ** 2 < rad ** 2).astype(np.float32)[..., None]
    return f * mask

def screen_overlays(img, t):
    out = img.astype(np.float32)
    if T(120.6) < t < T(131.1):
        out = war_frame(t)
        pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); bug_and_source(d, t, S); return to_cv(pil)
    if T(100.7) < t < T(105.2):      # title card
        a = E.ss((t - T(100.7)) / .4) * (1 - E.ss((t - T(104.7)) / .5))
        out *= 1 - .85 * a
        pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        typed(d, 300, "GRAIN DE SABLE PRÉSENTE", E.font(E.MONO, 36), t, T(100.8), 30, (210, 210, 200, al))
        if t > T(101.7):
            f2 = E.font(E.SERIF, 120); w2 = f2.getbbox("NAYIB BUKELE")[2]
            d.text(((W - w2) / 2, 380), "NAYIB BUKELE", font=f2, fill=RED + (al,))
            f3 = E.font(E.SERIF, 54)
            for k, s in enumerate(("Le président qui a fait trembler les gangs…", "faut-il suivre son modèle ?")):
                w3 = f3.getbbox(s)[2]; d.text(((W - w3) / 2, 560 + 80 * k), s, font=f3, fill=(240, 236, 225, int(al * E.ss((t - T(102.3) - .4 * k) / .4))))
        o = to_cv(pil)
        if T(101.7) < t < T(102.2):   # glitch slices
            g = np.random.default_rng(int(t * 30))
            for k in range(7):
                y = int(g.integers(370, 700)); hh = int(g.integers(8, 30)); o[y:y + hh] = np.roll(o[y:y + hh], int(g.integers(-70, 70)), axis=1)
        pil = Image.fromarray(cv2.cvtColor(o, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(pil, "RGBA"); bug_and_source(d, t, S)
        return to_cv(pil)
    pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); bug_and_source(d, t, S)
    return to_cv(pil)
E.screen_overlays = screen_overlays

def paper(title, items, h):
    return E.make_paper([(title, 30), ("", 18)] + [(x, 26) for x in items], NOTE_WD, h)

def build():
    E.add(E.make_card(E.IMG["nb"], 560), *NB, 2, -1)
    E.add(E.make_paper([("DOSSIER N° 13", 30), ("", 18), ("MS-13", 60), ("", 10), ("« MARA SALVATRUCHA »", 26)], 600, 400), *MS, -3, T(114.8))
    E.add(E.make_paper([("DOSSIER N° 18", 30), ("", 18), ("BARRIO 18", 60), ("", 10), ("« LA 18 »", 26)], 600, 400), *B18, 2.5, T(118.7))
    E.add(paper("APRÈS LA GUERRE (1992)", ["> UN PAYS FRAGILISÉ", "> DIFFICULTÉS ÉCONOMIQUES", "> INÉGALITÉS", "> MANQUE DE PERSPECTIVES"], 380), *NOTE_W, 1.5, T(131.0))
    E.add(paper("CE QUE FONT LES GANGS", ["> CONTRÔLE DES TERRITOIRES", "> EXTORSION DES COMMERÇANTS", "> MENACES SUR LES HABITANTS", "> RECRUTEMENT DES ADOLESCENTS"], 380), *NOTE_C, -1.5, T(160.9))
    E.add(paper("UN PETIT COMMERÇANT", ["> PAYER POUR AVOIR", "  LE DROIT DE TRAVAILLER"], 300), *NOTE_K, 2, T(169.2))
    return E.make_stamp("X")
E.build = build
EXTRA_CUES = {"film": [[T(120.6), T(131.1)]]}

if __name__ == "__main__":
    run(globals())
