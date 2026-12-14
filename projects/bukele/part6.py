"""Partie 6 (global 403.0 -> 494.3) : les resultats."""
import sys, math, numpy as np, cv2
from common import *
from PIL import Image, ImageDraw

G0, G1 = 397.16, 488.46
def g(a): return a - G0
E.DUR = G1 - G0; E.FADEIN = False
E.IMG = dict(qu=A + "san_salvador_rue.jpg", nb=A + "bukele_reelection_2024.jpg")
E.build_bg = lambda: build_bg(True)
S = Scene(); NOTE_WD = 760
PRI, QU, ECO, NB = (2700, 2250), (1400, 3200), (2700, 3450), (4000, 3300)

t_q = G("Mais alors,", after=394.16); t_chif = G("C'est ici que les chiffres"); t_off = G("Selon les statistiques officielles")
YRS = [("2015", 106, G("En 2015", after=404.16)), ("2019", 30, G("En 2019", after=404.16)), ("2022", 7.8, G("En 2022", after=404.16)),
       ("2023", 2.4, G("En 2023", after=404.16)), ("2024", 1.9, G("En 2024", after=404.16)), ("2025", 1.3, G("soit un taux officiel"))]
t_82 = G("les autorités ont annoncé", word="82"); t_chute = G("C'est une chute"); t_vie = G("Dans la vie quotidienne")
t_hab = G("Des habitants qui évitaient"); t_com = G("Des commerçants peuvent"); t_fam = G("Des familles ont retrouvé")
t_eco = G("Et cette transformation"); t_act = G("les activités commerciales"); t_tr = G("Les transports"); t_ent = G("Les entreprises peuvent")
t_tou = G("Le tourisme"); t_img = G("Le Salvador,", after=474.16); t_sou = G("Ces résultats expliquent")

E.K = [(0, PRI[0], PRI[1], .7, 0), (g(t_vie) - .4, PRI[0], PRI[1], .78, 0),
       (g(t_vie) + .2, QU[0], QU[1], .95, -1), (g(t_eco) - .3, QU[0] + 40, QU[1], 1.15, -1),
       (g(t_eco) + .3, ECO[0], ECO[1], 1.05, 1), (g(t_sou) - .3, ECO[0], ECO[1], 1.18, 1),
       (g(t_sou) + .3, NB[0], NB[1], .95, 0), (E.DUR, NB[0], NB[1], 1.08, 0)]
S.TAGS = [((QU[0] - 250, QU[1] - 200), "SELON DE NOMBREUX SALVADORIENS", g(t_vie) + .8, (-300, -110)),
          ((QU[0] - 150, QU[1] + 150), "DES DÉPLACEMENTS PLUS LIBRES", g(t_hab) + .5, (-400, 90)),
          ((QU[0] + 250, QU[1] - 100), "COMMERÇANTS : MOINS DE PRESSION", g(t_com), (60, -90)),
          ((QU[0] + 250, QU[1] + 100), "FAMILLES : PLUS DE TRANQUILLITÉ", g(t_fam), (60, 60)),
          ((ECO[0] + 300, ECO[1] - 150), "UNE NOUVELLE IMAGE INTERNATIONALE", g(t_img), (60, -110)),
          ((NB[0], NB[1] - 330), "UN SOUTIEN POPULAIRE IMPORTANT", g(t_sou) + .6, (-380, -90))]
def under_items(c, h, items):
    top, left = c[1] - h / 2, c[0] - NOTE_WD / 2 + 36
    return [((left, top + 121.6 + 44.2 * k + 32), (left + len(x) * 15.7, top + 121.6 + 44.2 * k + 32), t0, .4) for k, (x, t0) in enumerate(items)]
ECO_ITEMS = [("> LE COMMERCE REPREND", g(t_act)), ("> DES TRANSPORTS PLUS ACCESSIBLES", g(t_tr)),
             ("> DES ENTREPRISES S'INSTALLENT", g(t_ent)), ("> LE TOURISME EN PROFITE", g(t_tou))]
S.UNDER = under_items(ECO, 380, ECO_ITEMS)
S.SRC = [(0, ""), (g(t_off), "Source : statistiques officielles du gouvernement salvadorien"),
         (g(t_vie) + .2, "Photo : marché du centre de San Salvador"), (g(t_eco) + .3, ""), (g(t_sou) + .3, "Photo : rassemblement devant le Palais national, San Salvador, 2024")]
E.draw_overlays = make_overlays(S)

def chart(d, t, al):
    x0, y0, wbar, gap, hmax = 330, 860, 150, 75, 520
    d.line([(x0 - 30, y0), (x0 + 6 * (wbar + gap), y0)], fill=(200, 200, 190, al), width=3)
    for k, (yr, v, ty) in enumerate(YRS):
        if t < g(ty): continue
        u = E.ease((t - g(ty)) / .6); h = max(4, hmax * v / 106 * u)
        x = x0 + k * (wbar + gap)
        d.rectangle([x, y0 - h, x + wbar, y0], fill=RED + (al,) if k == 0 else (205, 70, 60, al))
        lab = (str(v).replace(".", ",")); f = E.font(E.SERIF, 64)
        d.text((x + wbar / 2 - f.getbbox(lab)[2] / 2, y0 - h - 80), lab, font=f, fill=(242, 238, 228, al))
        fy = E.font(E.MONO, 32); d.text((x + wbar / 2 - fy.getbbox(yr)[2] / 2, y0 + 16), yr, font=fy, fill=(220, 216, 206, al))

def screen_overlays(img, t):
    out = img.astype(np.float32)
    if t < g(t_vie) + .1:
        a = E.ss(t / .4) * (1 - E.ss((t - g(t_vie) + .3) / .4))
        out *= 1 - .9 * a; pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        if t < g(t_chif):
            typed(d, 420, "CETTE STRATÉGIE A-T-ELLE", E.font(E.MONO, 56), t, g(t_q) + .5, 24, (235, 232, 222, al))
            typed(d, 510, "RÉELLEMENT FONCTIONNÉ ?", E.font(E.MONO, 56), t, g(t_q) + 1.6, 24, (235, 232, 222, al))
        else:
            b = int(al * E.ss((t - g(t_chif)) / .4))
            typed(d, 120, "TAUX D'HOMICIDES POUR 100 000 HABITANTS", E.font(E.MONO, 40), t, g(t_chif) + .2, 40, (235, 232, 222, b))
            if t > g(t_off): typed(d, 180, "CHIFFRES OFFICIELS DU GOUVERNEMENT SALVADORIEN", E.font(E.MONO, 26), t, g(t_off), 40, RED + (b,))
            chart(d, t, b)
            if t > g(t_82):
                f = E.font(E.MONO, 28); s = "2025 : 82 HOMICIDES SUR L'ANNÉE (ANNONCE DE JANV. 2026)"
                d.text((W - 60 - f.getbbox(s)[2], 250), s, font=f, fill=(220, 216, 206, b))
            if t > g(t_chute):
                u = E.ease((t - g(t_chute)) / .8)
                p0, p1 = (480, 330), (480 + (1450 - 480) * u, 330 + (760 - 330) * u)
                d.line([p0, p1], fill=RED + (b,), width=8)
                if u >= 1:
                    d.polygon([(1450, 760), (1415, 735), (1440, 715)], fill=RED + (b,))
                    fs = E.font(E.SERIF, 110); d.text((1050, 380), "−98 %", font=fs, fill=RED + (b,))
        bug_and_source(d, t, S); return to_cv(pil)
    pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); bug_and_source(d, t, S); return to_cv(pil)
E.screen_overlays = screen_overlays

def build():
    E.add(E.make_paper([("PRISONS SALVADORIENNES", 30), ("", 18), ("AVANT LE CECOT", 40)], 760, 240), *PRI, 0, -1)
    E.add(E.make_card(E.IMG["qu"], 760), *QU, -2, g(t_vie))
    E.add(E.make_paper([("CONSÉQUENCES ÉCONOMIQUES", 30), ("", 18)] + [(x, 26) for x, _ in ECO_ITEMS], NOTE_WD, 380), *ECO, 1.5, g(t_eco) + .2)
    E.add(E.make_card(E.IMG["nb"], 900), *NB, -2, g(t_sou))
    return E.make_stamp("X")
E.build = build

if __name__ == "__main__":
    run(globals())
