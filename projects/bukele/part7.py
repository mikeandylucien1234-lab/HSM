"""Partie 7 (global 494.3 -> 583.4) : le revers - droits humains et reforme constitutionnelle."""
import sys, math, numpy as np, cv2
from common import *
from PIL import Image, ImageDraw

G0, G1 = 488.46, 577.56
def g(a): return a - G0
E.DUR = G1 - G0; E.FADEIN = False
E.IMG = dict(nb=A + "bukele_reelection_2024.jpg", asm=A + "assemblee_salvador.jpg", hrw=A + "hrw_etat_urgence.jpg", dia=A + "diario_de_hoy.jpg")
E.build_bg = lambda: build_bg(True)
S = Scene(); NOTE_WD = 820
NB, HRW, LST, DIA, NB2, REF = (4000, 3300), (1300, 1900), (2350, 2050), (3700, 1900), (1200, 3300), (2300, 3350)

t_att = G("Mais attention"); t_aut = G("il faut aussi comprendre l'autre"); t_der = G("Car derrière")
t_org = G("Des organisations de défense"); t_hrw = G("notamment Human Rights"); t_doc = G("ont documenté")
t_arb = G("Elles évoquent"); t_det = G("des détentions sans"); t_mal = G("des mauvais traitements"); t_dis = G("des disparitions forcées")
t_dec = G("des disparitions forcées", word="décès")
t_pre = G("Des personnes auraient"); t_fami = G("Des familles affirment"); t_inn = G("Et certaines organisations dénoncent")
t_pb = G("Le problème est donc"); t_dist = G("comment distinguer"); t_acc = G("accusée à tort")
t_secu = G("La sécurité ne peut pas"); t_exa = G("Il faut aussi que les accusations"); t_prv = G("que les preuves soient")
t_pol = G("Et le problème ne concerne"); t_plan = G("Sur le plan politique"); t_juil = G("En juillet 2025")
t_ree = G("une réforme constitutionnelle", word="réélection"); t_cri = G("Cette décision a provoqué")

E.K = [(0, NB[0], NB[1], 1.08, 0), (g(t_der) - .4, NB[0], NB[1], 1.12, 0),
       (g(t_der) + .3, HRW[0] + 300, HRW[1], .62, 0), (g(t_org) + .2, HRW[0], HRW[1], .95, -1),
       (g(t_arb) - .3, HRW[0] + 60, HRW[1], 1.1, -1), (g(t_arb) + .2, LST[0], LST[1], 1.0, 1), (g(t_pre) - .3, LST[0], LST[1], 1.12, 1),
       (g(t_pre) + .3, DIA[0], DIA[1], .85, -1), (g(t_pb) - .3, DIA[0], DIA[1] - 60, 1.0, -1),
       (g(t_pol), NB2[0], NB2[1], .95, 0), (g(t_juil) - .3, NB2[0], NB2[1], 1.05, 0),
       (g(t_juil) + .3, REF[0], REF[1], 1.0, 1), (E.DUR, REF[0], REF[1], 1.12, 1)]
S.TAGS = [((HRW[0] + 300, HRW[1] - 250), "HUMAN RIGHTS WATCH · AMNESTY INTERNATIONAL", g(t_hrw), (-200, -110)),
          ((HRW[0] - 300, HRW[1] + 200), "DE GRAVES ABUS DOCUMENTÉS", g(t_doc) + .3, (-250, 90)),
          ((DIA[0] - 300, DIA[1] - 400), "ARRÊTÉS SANS PREUVES SOLIDES ?", g(t_pre) + .4, (-200, -100)),
          ((DIA[0] + 300, DIA[1] - 100), "DES FAMILLES SANS NOUVELLES", g(t_fami) + .3, (60, -60)),
          ((DIA[0] - 200, DIA[1] + 250), "DES INNOCENTS PRIS DANS LES OPÉRATIONS ?", g(t_inn) + .5, (-300, 100)),
          ((NB2[0], NB2[1] - 330), "DE NOMBREUSES INQUIÉTUDES POLITIQUES", g(t_plan) + .4, (-200, -90)),
          ((REF[0] + 300, REF[1] - 200), "JUILLET 2025", g(t_juil) + .2, (60, -100)),
          ((REF[0] - 300, REF[1] + 150), "CRAINTE D'UNE CONCENTRATION DU POUVOIR", g(t_cri) + .5, (-200, 120))]
def under_items(c, h, items, dy=32):
    top, left = c[1] - h / 2, c[0] - NOTE_WD / 2 + 36
    return [((left, top + 121.6 + 44.2 * k + dy), (left + len(x) * 15.7, top + 121.6 + 44.2 * k + dy), t0, .4) for k, (x, t0) in enumerate(items)]
LST_ITEMS = [("> ARRESTATIONS ARBITRAIRES", g(t_arb) + .5), ("> DÉTENTIONS SANS GARANTIES", g(t_det)), ("> MAUVAIS TRAITEMENTS", g(t_mal)),
             ("> DISPARITIONS FORCÉES", g(t_dis)), ("> DÉCÈS EN DÉTENTION", g(t_dec))]
REF_ITEMS = [("> LIMITE DES MANDATS PRÉSIDENTIELS", g(t_ree) - .4)]
S.UNDER = under_items(LST, 420, LST_ITEMS) + under_items(REF, 300, REF_ITEMS, dy=16)
S.SRC = [(0, "Photo : rassemblement devant le Palais national, San Salvador, 2024"), (g(t_der) + .3, "Image : Human Rights Watch, « El Salvador : état d'urgence »"),
         (g(t_arb) + .2, "Selon Human Rights Watch et Amnesty International · accusations non établies judiciairement dans tous les cas"),
         (g(t_pre) + .3, "Document : El Diario de Hoy, 22 août 2022"), (g(t_pb) - .2, ""),
         (g(t_pol), "Photo : Assemblée législative du Salvador"), (g(t_juil) + .3, "Source : réforme constitutionnelle de l'Assemblée législative, juillet 2025")]
E.draw_overlays = make_overlays(S)

def person(d, cx, cy, al, col):
    d.ellipse([cx - 60, cy - 220, cx + 60, cy - 100], fill=col + (al,))
    d.rounded_rectangle([cx - 110, cy - 90, cx + 110, cy + 200], radius=60, fill=col + (al,))

def screen_overlays(img, t):
    out = img.astype(np.float32)
    # transition: "l'autre cote de l'histoire"
    if g(t_att) - .1 < t < g(t_der) + .3:
        a = E.ss((t - g(t_att) + .1) / .4) * (1 - E.ss((t - g(t_der)) / .4))
        out *= 1 - .8 * a; out[..., 0] *= 1 + .15 * a      # colder
        pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        typed(d, 420, "MAIS ATTENTION…", E.font(E.MONO, 50), t, g(t_att), 24, (235, 232, 222, al))
        if t > g(t_aut):
            f = E.font(E.SERIF, 100); s = "L'AUTRE CÔTÉ"; w = f.getbbox(s)[2]; d.text(((W - w) / 2, 500), s, font=f, fill=RED + (al,))
        bug_and_source(d, t, S); return to_cv(pil)
    # two identical silhouettes: who is guilty?
    if g(t_pb) - .2 < t < g(t_pol):
        a = E.ss((t - g(t_pb) + .2) / .4) * (1 - E.ss((t - g(t_pol) + .4) / .4))
        out *= 1 - .88 * a; pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        if t < g(t_secu) - .2:
            person(d, 620, 560, al, (150, 150, 140)); person(d, 1300, 560, al, (150, 150, 140))
            f = E.font(E.SERIF, 220); d.text((900, 330), "?", font=f, fill=RED + (int(al * E.ss((t - g(t_dist)) / .4)),))
            fm = E.font(E.MONO, 30)
            if t > g(t_dist) + 1.2: d.text((620 - fm.getbbox("MEMBRE D'UN GANG")[2] / 2, 800), "MEMBRE D'UN GANG", font=fm, fill=(235, 232, 222, al))
            if t > g(t_dist) + 3.0: d.text((1300 - fm.getbbox("SIMPLE SUSPECT")[2] / 2, 800), "SIMPLE SUSPECT", font=fm, fill=(235, 232, 222, al))
            if t > g(t_acc): d.text((1300 - fm.getbbox("OU ACCUSÉ À TORT")[2] / 2, 850), "OU ACCUSÉ À TORT", font=fm, fill=RED + (al,))
            typed(d, 140, "LE PROBLÈME EST FONDAMENTAL", E.font(E.MONO, 40), t, g(t_pb), 28, (210, 206, 196, al))
        else:
            typed(d, 220, "LA SÉCURITÉ NE PEUT PAS REPOSER", E.font(E.MONO, 46), t, g(t_secu), 30, (235, 232, 222, al))
            typed(d, 290, "UNIQUEMENT SUR LE NOMBRE D'ARRESTATIONS.", E.font(E.MONO, 46), t, g(t_secu) + 1.3, 30, (235, 232, 222, al))
            fs = E.font(E.SERIF, 64)
            for k, (s, tk) in enumerate((("Des accusations examinées.", g(t_exa)), ("Des preuves vérifiées.", g(t_prv)),
                                          ("Des innocents qui peuvent se défendre.", g(G("que les preuves soient", word="innocents"))))):
                if t > tk:
                    w = fs.getbbox(s)[2]; d.text(((W - w) / 2, 440 + 110 * k), s, font=fs, fill=(242, 238, 228, al) if k < 2 else RED + (al,))
        bug_and_source(d, t, S); return to_cv(pil)
    pil = to_pil(out).convert("RGBA")
    if t > g(t_ree):     # stamp on the reform document
        u = (t - g(t_ree)) / .22; sc = 1.6 - .6 * E.backout(u, 2.2)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        f = E.font(E.SERIF, int(92 * sc)); s = "RÉÉLECTION ILLIMITÉE"; w = f.getbbox(s)[2]
        x, y = (W - w) / 2, H / 2 + 60 - 60 * sc
        d.rectangle([x - 24 * sc, y - 6 * sc, x + w + 24 * sc, y + 124 * sc], outline=RED + (230,), width=int(8 * sc))
        d.text((x, y), s, font=f, fill=RED + (230,)); pil.alpha_composite(lay.rotate(-7, center=(W / 2, H / 2)))
    pil = pil.convert("RGB"); d = ImageDraw.Draw(pil, "RGBA"); bug_and_source(d, t, S); return to_cv(pil)
E.screen_overlays = screen_overlays

def build():
    E.add(E.make_card(E.IMG["nb"], 900), *NB, -2, -1)
    E.add(E.make_card(E.IMG["hrw"], 900), *HRW, -2, g(t_org) - .3)
    E.add(E.make_paper([("SELON CES ORGANISATIONS", 30), ("", 18)] + [(x, 26) for x, _ in LST_ITEMS], NOTE_WD, 420), *LST, 1.5, g(t_arb))
    E.add(E.make_card(E.IMG["dia"], 760), *DIA, 2, g(t_pre))
    E.add(E.make_card(E.IMG["asm"], 820), *NB2, 2, g(t_pol) - .3)
    E.add(E.make_paper([("RÉFORME CONSTITUTIONNELLE", 30), ("", 18), ("> LIMITE DES MANDATS PRÉSIDENTIELS", 26), ("", 26), ("JUILLET 2025", 26)], NOTE_WD, 300), *REF, -1.5, g(t_juil))
    return E.make_stamp("X")
E.build = build

if __name__ == "__main__":
    run(globals())
