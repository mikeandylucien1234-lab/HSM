"""Partie 9 (global 682.6 -> 745.46) : Haiti (suite) et debut du Sahel - fin de la voix off fournie."""
import sys, math, numpy as np, cv2
from common import *
from PIL import Image, ImageDraw

G0, G1 = 676.76, 739.62
def g(a): return a - G0
E.DUR = G1 - G0; E.FADEIN = False
E.IMG = dict(pap=A + "port_au_prince.jpg", sah=A + "sahel.jpg")
E.build_bg = lambda: build_bg(True)
S = Scene(); NOTE_WD = 820
PAP, NEED, INSP = (2350, 2350), (1300, 2350), (1300, 2850)
SAHC = LL(-1.5, 15.0); SAH = (3500, 2400)

t_q1 = G("Car comment arrêter"); t_q2 = G("Comment protéger"); t_q3 = G("Et comment éviter")
t_need = G("Haïti aurait donc"); t_jus = G("d'une justice"); t_fro = G("de frontières"); t_ins = G("d'institutions solides")
t_fin = G("d'institutions solides", word="financement"); t_mod = G("Le modèle Bukele pourrait"); t_coo = G("notamment la coordination")
t_rep = G("notamment la coordination", word="reprise"); t_cop = G("Mais copier simplement")
t_afr = G("Passons maintenant"); t_ml = G("Au Mali et au Burkina Faso,", after=714.16); t_dif = G("la situation sécuritaire est différente")
t_ins2 = G("Ces deux pays du Sahel"); t_ter = G("à des conflits territoriaux"); t_str = G("Certaines organisations armées")
t_pre = G("d'une présence territoriale"); t_rev = G("d'une présence territoriale", word="revendications")

E.K = [(0, PAP[0], PAP[1], 1.05, -1), (g(t_need) - .5, PAP[0], PAP[1], 1.05, -1),
       (g(t_need) + .2, NEED[0], NEED[1], 1.0, 1), (g(t_mod) - .3, NEED[0], NEED[1] + 40, 1.08, 1),
       (g(t_mod) + .3, INSP[0], INSP[1], 1.0, -1), (g(t_cop) - .3, INSP[0], INSP[1], 1.1, -1),
       (g(t_afr) + .3, SAHC[0], SAHC[1], 1.3, 0), (g(t_dif) - .2, SAHC[0], SAHC[1], 1.45, 0),
       (g(t_dif) + .4, SAH[0], SAH[1], .9, 1), (E.DUR, SAH[0], SAH[1], 1.05, 1)]
S.FILLS = [("Mali", g(t_ml), E.DUR + 5), ("Burkina Faso", g(t_ml) + .4, E.DUR + 5)]
S.TAGS = [(SAHC, "MALI · BURKINA FASO", g(t_ml) + .2, (40, -90)),
          ((SAH[0] - 300, SAH[1] - 250), "UNE SITUATION DIFFÉRENTE DU SALVADOR", g(t_dif) + .5, (-250, -110)),
          ((SAH[0] + 300, SAH[1] - 150), "GROUPES ARMÉS INSURGÉS", g(t_ins2) + 1.0, (60, -90)),
          ((SAH[0] + 200, SAH[1] + 100), "CONFLITS TERRITORIAUX", g(t_ter) + .3, (60, 40)),
          ((SAH[0] - 300, SAH[1] + 100), "STRUCTURES MILITAIRES", g(t_str) + 1.2, (-380, -20)),
          ((SAH[0] - 200, SAH[1] + 250), "PRÉSENCE TERRITORIALE", g(t_pre) + .2, (-380, 80)),
          ((SAH[0] + 150, SAH[1] + 260), "REVENDICATIONS IDÉOLOGIQUES", g(t_rev), (60, 110))]
def under_items(c, h, items, dy=32):
    top, left = c[1] - h / 2, c[0] - NOTE_WD / 2 + 36
    return [((left, top + 121.6 + 44.2 * k + dy), (left + len(x) * 15.7, top + 121.6 + 44.2 * k + dy), t0, .4) for k, (x, t0) in enumerate(items)]
NEED_ITEMS = [("> UNE POLICE RENFORCÉE", g(t_need) + 1.0), ("> UNE JUSTICE FONCTIONNELLE", g(t_jus)), ("> DES FRONTIÈRES MIEUX CONTRÔLÉES", g(t_fro)),
              ("> DES INSTITUTIONS SOLIDES", g(t_ins)), ("> COUPER LE FINANCEMENT DES GANGS", g(t_fin))]
INSP_ITEMS = [("> COORDINATION DES FORCES DE SÉCURITÉ", g(t_coo) + .5), ("> REPRISE DU CONTRÔLE TERRITORIAL", g(t_rep))]
S.UNDER = under_items(NEED, 420, NEED_ITEMS) + under_items(INSP, 260, INSP_ITEMS)
S.SRC = [(0, "Photo : Port-au-Prince, vue aérienne"), (g(t_need) + .2, ""), (g(t_afr) + .2, "Carte : Natural Earth (domaine public)"),
         (g(t_dif) + .4, "Photo : paysage du Sahel")]
E.draw_overlays = make_overlays(S)

def screen_overlays(img, t):
    out = img.astype(np.float32)
    if t < g(t_need) - .1:          # three questions
        a = E.ss(t / .4) * (1 - E.ss((t - g(t_need) + .4) / .4))
        out *= 1 - .85 * a; pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        fm = E.font(E.MONO, 38)
        Q = [("COMMENT ARRÊTER DURABLEMENT LES GROUPES ARMÉS", "SI LA POLICE NE PEUT PAS SÉCURISER LES QUARTIERS ?", g(t_q1)),
             ("COMMENT PROTÉGER LES HABITANTS", "APRÈS UNE OPÉRATION ?", g(t_q2)),
             ("COMMENT ÉVITER QUE LES MÊMES GROUPES", "RÉAPPARAISSENT QUELQUES MOIS PLUS TARD ?", g(t_q3))]
        for k, (l1, l2, tk) in enumerate(Q):
            if t > tk:
                col = (235, 232, 222, al) if k == sum(t > q[2] for q in Q) - 1 else (130, 130, 122, al)
                typed(d, 230 + 210 * k, l1, fm, t, tk, 40, col); typed(d, 285 + 210 * k, l2, fm, t, tk + 1.2, 40, col)
                d.text((150, 222 + 210 * k), "?", font=E.font(E.SERIF, 110), fill=RED + (al,))
        bug_and_source(d, t, S); return to_cv(pil)
    if g(t_cop) - .1 < t < g(t_afr) + .3:     # copying is not enough
        a = E.ss((t - g(t_cop) + .1) / .4) * (1 - E.ss((t - g(t_afr)) / .4))
        out *= 1 - .88 * a; pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        fs = E.font(E.SERIF, 70)
        for k, s in enumerate(("ARRESTATIONS MASSIVES", "+ PRISON GÉANTE")):
            w = fs.getbbox(s)[2]; d.text(((W - w) / 2, 300 + 100 * k), s, font=fs, fill=(240, 236, 225, al))
        if t > g(t_cop) + 3.2:
            u = E.ease((t - g(t_cop) - 3.2) / .4); d.line([(520, 400), (520 + 880 * u, 400)], fill=RED + (al,), width=10)
            fm = E.font(E.MONO, 56); s = "NE SUFFIRAIT PAS."; typed(d, 600, s, fm, t, g(t_cop) + 3.6, 22, RED + (al,))
        bug_and_source(d, t, S); return to_cv(pil)
    pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA")
    bug_and_source(d, t, S); return to_cv(pil)
E.screen_overlays = screen_overlays

def build():
    E.add(E.make_card(E.IMG["pap"], 1150), *PAP, 2, -1)
    E.add(E.make_paper([("CE DONT HAÏTI AURAIT BESOIN", 30), ("", 18)] + [(x, 26) for x, _ in NEED_ITEMS], NOTE_WD, 420), *NEED, -1.5, g(t_need))
    E.add(E.make_paper([("CE QUI POURRAIT INSPIRER", 30), ("", 18)] + [(x, 26) for x, _ in INSP_ITEMS], NOTE_WD, 260), *INSP, 1.5, g(t_mod))
    E.add(E.make_card(E.IMG["sah"], 1000), *SAH, -2, g(t_dif))
    return E.make_stamp("X")
E.build = build

if __name__ == "__main__":
    run(globals())
