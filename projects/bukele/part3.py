"""Partie 3 (vo1 174.8 -> fin + vo2 0 -> 46.9) : gangs, 106 homicides, ascension de Bukele."""
import sys, math, numpy as np, cv2
from common import *
from PIL import Image, ImageDraw

V1 = 174.8; J = 221.15 - V1          # vo2 starts at local J
def L1(a): return a - V1
def L2(b): return b + J
E.DUR = L2(46.9)
E.FADEIN = False
E.IMG = dict(nb=A + "bukele_portrait.jpg", quart=A + "bukele_quartier.webp", maire=A + "bukele_maire.jpg")
E.build_bg = lambda: build_bg(True)
S = Scene()

SV = LL(-88.9, 13.7)
NB, NOTE_K, NOTE_C = (2650, 3600), (1850, 3450), (950, 3400)
BUS, FAM = (1850, 2930), (1000, 2930)
TL_Y, TL_X0, TL_X1 = 3520, 3250, 4850
QU, MA, PRO = (3750, 2980), (4520, 2960), (4250, 3870)

E.K = [(0, 1850, 3450, 1.25, 1), (.6, BUS[0], BUS[1], 1.1, 0), (L1(178.4), BUS[0], BUS[1], 1.18, 0),
       (L1(178.9), FAM[0], FAM[1], 1.1, 0), (L1(183.2), FAM[0], FAM[1], 1.2, 0),
       (L1(190.8), SV[0], SV[1], 1.0, 0), (L1(208.8), SV[0], SV[1], 1.1, 0),
       (L1(209.6), SV[0], SV[1] - 40, 1.35, 0), (L1(216.0), SV[0], SV[1] - 40, 1.5, 0),
       (L1(216.8), NB[0], NB[1], .9, 0), (L2(2.6), NB[0], NB[1] - 30, 1.0, 0),
       (L2(3.3), 3450, 3450, .85, 0), (L2(22.4), 3950, 3400, .92, 0),
       (L2(23.1), MA[0], MA[1], 1.05, -1), (L2(38.5), MA[0], MA[1], 1.22, -1),
       (L2(39.1), PRO[0], PRO[1], 1.1, 1), (E.DUR, PRO[0], PRO[1], 1.22, 1)]

def tl(year): return (TL_X0 + (year - 1978) / (2021 - 1978) * (TL_X1 - TL_X0), TL_Y)
S.FILLS = [("El Salvador", L1(209.3), L1(216.4))]
S.UNDER = [((TL_X0, TL_Y), (TL_X1, TL_Y), L2(2.9), 1.2)]
S.TAGS = [((BUS[0] + 250, BUS[1] - 120), "MENACES", L1(176.4), (40, -80)),
          ((FAM[0] - 200, FAM[1] - 120), "LA PEUR AU QUOTIDIEN", L1(180.8), (-200, -90)),
          (SV, "TRAVAILLER", L1(209.8), (40, -150)),
          (SV, "ÉTUDIER", L1(211.0), (40, -90)),
          (SV, "SE DÉPLACER SANS PEUR", L1(212.2), (40, -30)),
          (SV, "UNE POPULATION ÉPUISÉE", L1(213.4), (40, 60)),
          ((NB[0], NB[1] - 330), "NAYIB BUKELE", L2(.6), (-150, -80)),
          (tl(1981), "1981 · NAISSANCE", L2(3.2), (-60, -110)),
          (tl(2012), "2012 · MAIRE DE NUEVO CUSCATLÁN", L2(11.0), (-420, 70)),
          (tl(2015), "2015 · MAIRE DE SAN SALVADOR", L2(15.4), (-430, -110)),
          ((MA[0] - 200, MA[1] - 150), "UNE IMAGE DIFFÉRENTE", L2(23.0), (-300, -90)),
          ((MA[0] + 100, MA[1] + 100), "JEUNE", L2(28.7), (100, -40)),
          ((MA[0] + 100, MA[1] + 150), "TRÈS PRÉSENT SUR LES RÉSEAUX SOCIAUX", L2(29.6), (-200, 70)),
          ((MA[0] - 250, MA[1] + 50), "UNE COMMUNICATION DIRECTE", L2(33.2), (-420, 0))]
S.REVEALS = [(L2(15.4), L2(22.6), [7, 8, 9])]
S.ELLS = [(tl(1981), 22, 22, L2(3.1), .3), (tl(2012), 22, 22, L2(10.9), .3), (tl(2015), 22, 22, L2(15.3), .3)]
NOTE_WD = 760
def under_items(c, h, items):
    top, left = c[1] - h / 2, c[0] - NOTE_WD / 2 + 36
    return [((left, top + 121.6 + 44.2 * k + 32), (left + len(x) * 15.7, top + 121.6 + 44.2 * k + 32), t0, .4) for k, (x, t0) in enumerate(items)]
S.UNDER += under_items(BUS, 300, [("> MENACÉ S'IL REFUSE", L1(176.0)), ("  DE PAYER", L1(176.8))])
S.UNDER += under_items(FAM, 300, [("> VIVRE DANS LA PEUR", L1(180.0)), ("> HABITER LE « MAUVAIS » QUARTIER", L1(181.4))])
S.UNDER += under_items(PRO, 380, [("> COMBATTRE LA CORRUPTION", L2(39.4)), ("> MODERNISER LE PAYS", L2(42.6)),
                                  ("> ROMPRE AVEC LES ANCIENNES", L2(44.0)), ("  PRATIQUES POLITIQUES", L2(44.9))])
S.SRC = [(0, ""), (L1(196.0), "Source : chiffres officiels, gouvernement du Salvador"), (L1(209.0), "Carte : Natural Earth (domaine public)"),
         (L1(216.6), "Photo : portrait officiel de Nayib Bukele"), (L2(3.0), ""),
         (L2(15.2), "Photo : Nayib Bukele à San Salvador"), (L2(22.9), "Photo : Nayib Bukele, maire de San Salvador"), (L2(39.0), "")]
E.draw_overlays = make_overlays(S)

def screen_overlays(img, t):
    out = img.astype(np.float32)
    # thesis: L'ETAT -> LES GANGS (183.3 - 190.9)
    if L1(183.3) < t < L1(191.1):
        a = E.ss((t - L1(183.3)) / .4) * (1 - E.ss((t - L1(190.6)) / .5))
        out *= 1 - .75 * a; pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        typed(d, 300, "DANS CERTAINES ZONES, CE N'ÉTAIT PLUS…", E.font(E.MONO, 40), t, L1(183.6), 24, (215, 215, 206, al))
        if t > L1(185.6):
            f2 = E.font(E.SERIF, 140); s2 = "L'ÉTAT"; w2 = f2.getbbox(s2)[2]; x2 = (W - w2) / 2
            d.text((x2, 380), s2, font=f2, fill=(240, 236, 225, al))
            if t > L1(187.9):
                u = E.ease((t - L1(187.9)) / .35); d.line([(x2 - 20, 470), (x2 - 20 + (w2 + 40) * u, 470)], fill=RED + (al,), width=10)
        if t > L1(189.1):
            f3 = E.font(E.SERIF, 150); s3 = "LES GANGS"; n3 = min(len(s3), int((t - L1(189.1)) * 16)); w3 = f3.getbbox(s3 + ".")[2]
            d.text(((W - w3) / 2, 580), s3[:n3], font=f3, fill=RED + (al,))
        bug_and_source(d, t, S); return to_cv(pil)
    # stats: 2015 -> 106 homicides / 100 000 (191.1 - 209.0)
    if L1(191.1) < t < L1(209.1):
        a = E.ss((t - L1(191.1)) / .4) * (1 - E.ss((t - L1(208.6)) / .5))
        out *= 1 - .88 * a; pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        if t > L1(194.2):
            fy = E.font(E.SERIF, 90); s = "2015"; w = fy.getbbox(s)[2]
            d.text(((W - w) / 2, 150), s, font=fy, fill=(220, 215, 200, int(al * E.ss((t - L1(194.2)) / .3))))
        if t > L1(197.0):
            u = E.ease((t - L1(197.0)) / 3.2); v = int(round(106 * u))
            fn = E.font(E.SERIF, 300); s = str(v); w = fn.getbbox("106")[2]
            d.text(((W - w) / 2 + (fn.getbbox("106")[2] - fn.getbbox(s)[2]) / 2, 260), s, font=fn, fill=RED + (al,))
        if t > L1(201.6):
            typed(d, 610, "HOMICIDES POUR 100 000 HABITANTS", E.font(E.MONO, 44), t, L1(201.6), 26, (235, 232, 222, al))
        if t > L1(204.2):
            fm = E.font(E.MONO, 30)
            typed(d, 720, "PARMI LES PAYS LES PLUS MEURTRIERS AU MONDE", fm, t, L1(204.2), 30, (200, 196, 186, al))
            typed(d, 770, "EN DEHORS DES ZONES DE GUERRE", fm, t, L1(205.7), 30, (200, 196, 186, al))
        bug_and_source(d, t, S); return to_cv(pil)
    pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); bug_and_source(d, t, S); return to_cv(pil)
E.screen_overlays = screen_overlays

def paper(title, items, h): return E.make_paper([(title, 30), ("", 18)] + [(x, 26) for x in items], NOTE_WD, h)
def build():
    E.add(E.make_card(E.IMG["nb"], 560), *NB, 2, -1)
    E.add(paper("UN PETIT COMMERÇANT", ["> PAYER POUR AVOIR", "  LE DROIT DE TRAVAILLER"], 300), *NOTE_K, 2, -1)
    E.add(paper("CE QUE FONT LES GANGS", ["> CONTRÔLE DES TERRITOIRES", "> EXTORSION DES COMMERÇANTS", "> MENACES SUR LES HABITANTS", "> RECRUTEMENT DES ADOLESCENTS"], 380), *NOTE_C, -1.5, -1)
    E.add(paper("UN CHAUFFEUR DE BUS", ["> MENACÉ S'IL REFUSE", "  DE PAYER"], 300), *BUS, -1.5, .3)
    E.add(paper("UNE FAMILLE", ["> VIVRE DANS LA PEUR", "> HABITER LE « MAUVAIS » QUARTIER"], 300), *FAM, 1.5, L1(178.6))
    E.add(E.make_card(E.IMG["quart"], 560), *QU, -3, L2(15.1))
    E.add(E.make_card(E.IMG["maire"], 700), *MA, 2.5, L2(22.6))
    E.add(paper("SES PROMESSES", ["> COMBATTRE LA CORRUPTION", "> MODERNISER LE PAYS", "> ROMPRE AVEC LES ANCIENNES", "  PRATIQUES POLITIQUES"], 380), *PRO, -1, L2(38.7))
    return E.make_stamp("X")
E.build = build

if __name__ == "__main__":
    run(globals())
