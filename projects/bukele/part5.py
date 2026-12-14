"""Partie 5 (global 340.7 -> 403.0) : le CECOT."""
import sys, math, numpy as np, cv2
from common import *
from PIL import Image, ImageDraw

G0, G1 = 334.86, 397.16
def g(a): return a - G0
E.DUR = G1 - G0; E.FADEIN = False
E.IMG = dict(cec=A + "cecot_aerien.jpg", cou=A + "cecot_couloir.jpg", det=A + "cecot_detenus.jpg")
E.build_bg = lambda: build_bg(True)
S = Scene(); NOTE_WD = 760
CEC, COU, DET, PRI = (2700, 3500), (4000, 3300), (1300, 3250), (2700, 2250)
SAT = [(1700, 1950), (3700, 1950), (1750, 2600), (3650, 2600)]
SAT_TXT = ["ORDRES", "EXTORSION", "RECRUTEMENT", "INFLUENCE DEHORS"]

t_imm = G("Le complexe est immense"); t_cond = G("Les conditions de détention"); t_ctl = G("Les détenus sont soumis")
t_img = G("Les images de cette prison"); t_rang = G("Des rangées"); t_cel = G("des cellules"); t_gar = G("des gardiens")
t_car = G("Car il faut comprendre"); t_pris = G("les prisons salvadoriennes"); t_chef = G("Certains chefs"); t_trans = G("transmettre des ordres")
t_cut = G("Le CECOT représente"); t_pro = G("Pour les partisans"); t_con = G("Pour ses détracteurs"); t_dr = G("dans laquelle les droits")

E.K = [(0, CEC[0] - 60, CEC[1], .95, -1), (g(t_cond) - .2, CEC[0], CEC[1], .72, -1),
       (g(t_cond) + .4, COU[0], COU[1], .95, 1), (g(t_img) - .3, COU[0], COU[1], 1.15, 1),
       (g(t_img) + .3, DET[0], DET[1], .9, -1), (g(t_car) - .3, DET[0] + 40, DET[1], 1.12, -1),
       (g(t_car) + .3, PRI[0], PRI[1], .62, 0), (g(t_pro) - .3, PRI[0], PRI[1], .7, 0),
       (g(t_pro), PRI[0], PRI[1], .66, 0), (E.DUR, PRI[0], PRI[1], .7, 0)]
S.TAGS = [((CEC[0] + 300, CEC[1] + 250), "UN COMPLEXE IMMENSE", g(t_imm) + .2, (60, 80)),
          ((COU[0] - 300, COU[1] - 250), "CONDITIONS EXTRÊMEMENT STRICTES", g(t_cond) + .5, (-200, -100)),
          ((COU[0], COU[1] + 50), "CONTRÔLE PERMANENT", g(t_ctl) + .8, (-300, 80)),
          ((COU[0] + 300, COU[1] + 200), "AUCUNE COMMUNICATION ENTRE LES GANGS", g(G("Les détenus sont soumis", word="communication")), (-500, 120)),
          ((DET[0] - 300, DET[1] - 250), "DES IMAGES QUI ONT FAIT LE TOUR DU MONDE", g(t_img) + .4, (-200, -100)),
          ((DET[0] - 100, DET[1]), "RANGÉES DE DÉTENUS", g(t_rang), (-350, 60)),
          ((DET[0] + 350, DET[1] - 200), "CELLULES SURPEUPLÉES", g(t_cel), (40, -80)),
          ((DET[0] + 250, DET[1] - 330), "GARDIENS LOURDEMENT ÉQUIPÉS", g(t_gar), (40, -160)),
          ((PRI[0], PRI[1] - 200), "UN CENTRE DE COMMANDEMENT", g(G("les prisons salvadoriennes", word="commandement")), (-260, -140))]
S.LINES = [((PRI[0] + (1 if s[0] > PRI[0] else -1) * 380, PRI[1] + (1 if s[1] > PRI[1] else -1) * 120), (s[0] + (-1 if s[0] > PRI[0] else 1) * 330, s[1]), g(t_chef) + .6 * k, .6) for k, s in enumerate(SAT)]
# cuts: a red X on the middle of each string when the CECOT "cuts the communications"
def mid(k):
    s = SAT[k]; a = (PRI[0] + (1 if s[0] > PRI[0] else -1) * 380, PRI[1] + (1 if s[1] > PRI[1] else -1) * 120)
    b = (s[0] + (-1 if s[0] > PRI[0] else 1) * 330, s[1]); return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
S.UNDER = []
for k in range(4):
    c = mid(k); t0 = g(G("Le CECOT représente", word="couper")) + .35 * k
    S.UNDER += [((c[0] - 45, c[1] - 45), (c[0] + 45, c[1] + 45), t0, .15), ((c[0] + 45, c[1] - 45), (c[0] - 45, c[1] + 45), t0 + .12, .15)]
S.SRC = [(0, "Photo : CECOT, vue aérienne"), (g(t_cond) + .3, "Photo : CECOT, couloir intérieur"),
         (g(t_img) + .2, "Photo : détenus au CECOT"), (g(t_car) + .2, "")]
E.draw_overlays = make_overlays(S)

def screen_overlays(img, t):
    out = img.astype(np.float32)
    if t > g(t_pro) - .2:
        a = E.ss((t - g(t_pro) + .2) / .4)
        out *= 1 - .82 * a; pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        d.line([(W / 2, 220), (W / 2, 860)], fill=(120, 120, 110, al), width=2)
        fh, fb = E.font(E.MONO, 34), E.font(E.SERIF, 56)
        d.text((150, 260), "POUR SES PARTISANS", font=fh, fill=(200, 200, 190, al))
        for k, s in enumerate(("Le symbole d'un État", "qui reprend enfin", "le contrôle.")):
            if t > g(G("c'est le symbole d'un État")) + .5 * k: d.text((150, 360 + 80 * k), s, font=fb, fill=(240, 236, 225, al))
        if t > g(t_con) - .1:
            b = int(255 * E.ss((t - g(t_con) + .1) / .3))
            d.text((W / 2 + 90, 260), "POUR SES DÉTRACTEURS", font=fh, fill=(200, 200, 190, b))
            for k, s in enumerate(("Une politique pénitentiaire", "extrêmement dure,", "où les droits des détenus", "risquent de disparaître.")):
                tk = g(G("c'est aussi le symbole")) + .7 * k if k < 2 else g(t_dr) + .8 * (k - 2)
                if t > tk: d.text((W / 2 + 90, 360 + 80 * k), s, font=fb, fill=RED + (b,) if k == 1 else (240, 236, 225, b))
        bug_and_source(d, t, S); return to_cv(pil)
    pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA")
    if t < 2.6:   # 40 000 counter carried over from part 4
        a = 1 - E.ss((t - 2.0) / .5)
        d.rectangle([60, 120, 740, 330], fill=(12, 12, 12, int(220 * a)))
        d.text((90, 130), "40 000", font=E.font(E.SERIF, 120), fill=RED + (int(255 * a),))
        d.text((90, 280), "DÉTENUS · CAPACITÉ ANNONCÉE", font=E.font(E.MONO, 26), fill=(230, 228, 220, int(255 * a)))
    bug_and_source(d, t, S); return to_cv(pil)
E.screen_overlays = screen_overlays

def build():
    E.add(E.make_card(E.IMG["cec"], 1100), *CEC, -2, -1)
    E.add(E.make_card(E.IMG["cou"], 1000), *COU, 2, g(t_cond))
    E.add(E.make_card(E.IMG["det"], 1050), *DET, -1.5, g(t_img))
    E.add(E.make_paper([("PRISONS SALVADORIENNES", 30), ("", 18), ("AVANT LE CECOT", 40)], 760, 240), *PRI, 0, g(t_car) + .2)
    for k, (s, txt) in enumerate(zip(SAT, SAT_TXT)):
        E.add(E.make_paper([(txt, 30)], 520, 110), *s, (-2, 2, 1.5, -1.5)[k], g(t_chef) + .6 * k + .5)
    return E.make_stamp("X")
E.build = build

if __name__ == "__main__":
    run(globals())
