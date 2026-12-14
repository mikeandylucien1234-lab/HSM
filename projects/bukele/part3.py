"""Partie 3 (vo1 174.8 -> fin + vo2 0 -> 46.9) : gangs, 106 homicides, ascension de Bukele."""
import sys, math, numpy as np, cv2
from common import *
from PIL import Image, ImageDraw

V1 = 174.8
def g(a): return a - V1
E.DUR = 243.66 - V1
E.FADEIN = False
E.IMG = dict(nb=A + "bukele_portrait.jpg", quart=A + "bukele_quartier.webp", maire=A + "bukele_maire.jpg")
E.build_bg = lambda: build_bg(True)
S = Scene()

SV = LL(-88.9, 13.7)
NB, NOTE_K, NOTE_C = (2650, 3600), (1850, 3450), (950, 3400)
BUS, FAM = (1850, 2930), (1000, 2930)
TL_Y, TL_X0, TL_X1 = 3520, 3250, 4850
QU, MA, PRO = (3750, 2980), (4520, 2960), (4250, 3870)

E.K = [(0, 1850, 3450, 1.25, 1), (.6, BUS[0], BUS[1], 1.1, 0), (g(G("Une famille")-.5), BUS[0], BUS[1], 1.18, 0),
       (g(G("Une famille")), FAM[0], FAM[1], 1.1, 0), (g(G("Dans certaines")-.3), FAM[0], FAM[1], 1.2, 0),
       (g(189.0), SV[0], SV[1], 1.0, 0), (g(201.6), SV[0], SV[1], 1.1, 0),
       (g(202.0), SV[0], SV[1] - 40, 1.35, 0), (g(208.8), SV[0], SV[1] - 40, 1.5, 0),
       (g(209.6), NB[0], NB[1], .9, 0), (g(214.3), NB[0], NB[1] - 30, 1.0, 0),
       (g(214.9), 3450, 3450, .85, 0), (g(225.9), 3950, 3400, .92, 0),
       (g(226.4), MA[0], MA[1], 1.05, -1), (g(237.7), MA[0], MA[1], 1.22, -1),
       (g(238.2), PRO[0], PRO[1], 1.1, 1), (E.DUR, PRO[0], PRO[1], 1.22, 1)]

def tl(year): return (TL_X0 + (year - 1978) / (2021 - 1978) * (TL_X1 - TL_X0), TL_Y)
S.FILLS = [("El Salvador", g(201.8), g(209.0))]
S.UNDER = [((TL_X0, TL_Y), (TL_X1, TL_Y), g(214.6), 1.2)]
S.TAGS = [((BUS[0] + 250, BUS[1] - 120), "MENACES", g(G("Un chauffeur",word="menacé")), (40, -80)),
          ((FAM[0] - 200, FAM[1] - 120), "LA PEUR AU QUOTIDIEN", g(G("Une famille",word="peur")), (-200, -90)),
          (SV, "TRAVAILLER", g(G("Les habitants voulaient",word="travailler")), (40, -150)),
          (SV, "ÉTUDIER", g(G("étudier")), (40, -90)),
          (SV, "SE DÉPLACER SANS PEUR", g(G("étudier",word="déplacer")), (40, -30)),
          (SV, "UNE POPULATION ÉPUISÉE", g(G("La population")), (40, 60)),
          ((NB[0], NB[1] - 330), "NAYIB BUKELE", g(G("Nayib Bukele.")), (-150, -80)),
          (tl(1981), "1981 · NAISSANCE", g(G("Né le",word="1981")), (-60, -110)),
          (tl(2012), "2012 · MAIRE DE NUEVO CUSCATLÁN", g(G("Il devient",word="Nuevo")), (-420, 70)),
          (tl(2015), "2015 · MAIRE DE SAN SALVADOR", g(G("puis maire",word="San")), (-430, -110)),
          ((MA[0] - 200, MA[1] - 150), "UNE IMAGE DIFFÉRENTE", g(G("il construit",word="image")), (-300, -90)),
          ((MA[0] + 100, MA[1] + 100), "JEUNE", g(G("Jeune")), (100, -40)),
          ((MA[0] + 100, MA[1] + 150), "TRÈS PRÉSENT SUR LES RÉSEAUX SOCIAUX", g(G("très présent",word="réseaux")), (-200, 70)),
          ((MA[0] - 250, MA[1] + 50), "UNE COMMUNICATION DIRECTE", g(G("direct dans")), (-420, 0))]
S.REVEALS = [(g(G("puis maire",word="San")), g(226.0), [7, 8, 9])]
S.ELLS = [(tl(1981), 22, 22, g(G("Né le",word="1981")-.1), .3), (tl(2012), 22, 22, g(G("Il devient",word="Nuevo")-.1), .3), (tl(2015), 22, 22, g(G("puis maire",word="San")-.1), .3)]
NOTE_WD = 760
def under_items(c, h, items):
    top, left = c[1] - h / 2, c[0] - NOTE_WD / 2 + 36
    return [((left, top + 121.6 + 44.2 * k + 32), (left + len(x) * 15.7, top + 121.6 + 44.2 * k + 32), t0, .4) for k, (x, t0) in enumerate(items)]
S.UNDER += under_items(BUS, 300, [("> MENACÉ S'IL REFUSE", g(G("Un chauffeur",word="menacé"))), ("  DE PAYER", g(G("Un chauffeur",word="payer")))])
S.UNDER += under_items(FAM, 300, [("> VIVRE DANS LA PEUR", g(G("Une famille",word="peur"))), ("> HABITER LE « MAUVAIS » QUARTIER", g(G("Une famille",word="mauvais")))])
S.UNDER += under_items(PRO, 380, [("> COMBATTRE LA CORRUPTION", g(G("Il promet",word="corruption"))), ("> MODERNISER LE PAYS", g(G("de moderniser"))),
                                  ("> ROMPRE AVEC LES ANCIENNES", g(G("de moderniser",word="rompre"))), ("  PRATIQUES POLITIQUES", g(G("de moderniser",word="pratiques")))])
S.SRC = [(0, ""), (g(191.3), "Source : chiffres officiels, gouvernement du Salvador"), (g(201.8), "Carte : Natural Earth (domaine public)"),
         (g(209.4), "Photo : portrait officiel de Nayib Bukele"), (g(214.6), ""),
         (g(G("puis maire",word="San")-.2), "Photo : Nayib Bukele à San Salvador"), (g(226.2), "Photo : Nayib Bukele, maire de San Salvador"), (g(238.1), "")]
E.draw_overlays = make_overlays(S)

def screen_overlays(img, t):
    out = img.astype(np.float32)
    # thesis: L'ETAT -> LES GANGS (183.3 - 190.9)
    if g(183.3) < t < g(189.0):
        a = E.ss((t - g(183.3)) / .4) * (1 - E.ss((t - g(188.6)) / .5))
        out *= 1 - .75 * a; pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        typed(d, 300, "DANS CERTAINES ZONES, CE N'ÉTAIT PLUS…", E.font(E.MONO, 40), t, g(183.5), 24, (215, 215, 206, al))
        if t > g(G("ce n'était plus",word="l'État")):
            f2 = E.font(E.SERIF, 140); s2 = "L'ÉTAT"; w2 = f2.getbbox(s2)[2]; x2 = (W - w2) / 2
            d.text((x2, 380), s2, font=f2, fill=(240, 236, 225, al))
            if t > g(G("C'étaient")-.35):
                u = E.ease((t - g(G("C'étaient")-.35)) / .35); d.line([(x2 - 20, 470), (x2 - 20 + (w2 + 40) * u, 470)], fill=RED + (al,), width=10)
        if t > g(G("C'étaient")):
            f3 = E.font(E.SERIF, 150); s3 = "LES GANGS"; n3 = min(len(s3), int((t - g(G("C'étaient"))) * 16)); w3 = f3.getbbox(s3 + ".")[2]
            d.text(((W - w3) / 2, 580), s3[:n3], font=f3, fill=RED + (al,))
        bug_and_source(d, t, S); return to_cv(pil)
    # stats: 2015 -> 106 homicides / 100 000 (191.1 - 209.0)
    if g(189.0) < t < g(201.9):
        a = E.ss((t - g(189.0)) / .4) * (1 - E.ss((t - g(201.4)) / .5))
        out *= 1 - .88 * a; pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        if t > g(G("En 2015")):
            fy = E.font(E.SERIF, 90); s = "2015"; w = fy.getbbox(s)[2]
            d.text(((W - w) / 2, 150), s, font=fy, fill=(220, 215, 200, int(al * E.ss((t - g(G("En 2015"))) / .3))))
        if t > g(G("le Salvador a enregistré",word="106")):
            u = E.ease((t - g(G("le Salvador a enregistré",word="106"))) / 1.4); v = int(round(106 * u))
            fn = E.font(E.SERIF, 300); s = str(v); w = fn.getbbox("106")[2]
            d.text(((W - w) / 2 + (fn.getbbox("106")[2] - fn.getbbox(s)[2]) / 2, 260), s, font=fn, fill=RED + (al,))
        if t > g(G("le Salvador a enregistré",word="homicides")):
            typed(d, 610, "HOMICIDES POUR 100 000 HABITANTS", E.font(E.MONO, 44), t, g(G("le Salvador a enregistré",word="homicides")), 26, (235, 232, 222, al))
        if t > g(G("Le pays figurait")):
            fm = E.font(E.MONO, 30)
            typed(d, 720, "PARMI LES PAYS LES PLUS MEURTRIERS AU MONDE", fm, t, g(G("Le pays figurait")), 30, (200, 196, 186, al))
            typed(d, 770, "EN DEHORS DES ZONES DE GUERRE", fm, t, g(G("Le pays figurait",word="dehors")), 30, (200, 196, 186, al))
        bug_and_source(d, t, S); return to_cv(pil)
    pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); bug_and_source(d, t, S); return to_cv(pil)
E.screen_overlays = screen_overlays

def paper(title, items, h): return E.make_paper([(title, 30), ("", 18)] + [(x, 26) for x in items], NOTE_WD, h)
def build():
    E.add(E.make_card(E.IMG["nb"], 560), *NB, 2, -1)
    E.add(paper("UN PETIT COMMERÇANT", ["> PAYER POUR AVOIR", "  LE DROIT DE TRAVAILLER"], 300), *NOTE_K, 2, -1)
    E.add(paper("CE QUE FONT LES GANGS", ["> CONTRÔLE DES TERRITOIRES", "> EXTORSION DES COMMERÇANTS", "> MENACES SUR LES HABITANTS", "> RECRUTEMENT DES ADOLESCENTS"], 380), *NOTE_C, -1.5, -1)
    E.add(paper("UN CHAUFFEUR DE BUS", ["> MENACÉ S'IL REFUSE", "  DE PAYER"], 300), *BUS, -1.5, .3)
    E.add(paper("UNE FAMILLE", ["> VIVRE DANS LA PEUR", "> HABITER LE « MAUVAIS » QUARTIER"], 300), *FAM, 1.5, g(G("Une famille")-.3))
    E.add(E.make_card(E.IMG["quart"], 560), *QU, -3, g(G("puis maire",word="San")-.3))
    E.add(E.make_card(E.IMG["maire"], 700), *MA, 2.5, g(226.1))
    E.add(paper("SES PROMESSES", ["> COMBATTRE LA CORRUPTION", "> MODERNISER LE PAYS", "> ROMPRE AVEC LES ANCIENNES", "  PRATIQUES POLITIQUES"], 380), *PRO, -1, g(237.9))
    return E.make_stamp("X")
E.build = build

if __name__ == "__main__":
    run(globals())
