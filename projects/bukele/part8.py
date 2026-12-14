"""Partie 8 (global 583.4 -> 682.6) : securite vs democratie, Haiti."""
import sys, math, numpy as np, cv2
from common import *
from PIL import Image, ImageDraw

G0, G1 = 577.56, 676.76
def g(a): return a - G0
E.DUR = G1 - G0; E.FADEIN = False
E.IMG = dict(pap=A + "port_au_prince.jpg")
E.build_bg = lambda: build_bg(True)
S = Scene()
REF = (2300, 3350)
HT, SV, ML, FR = LL(-72.5, 18.9), LL(-88.9, 13.7), LL(-2, 17), LL(2.3, 46.5)
PAP = (2350, 2350)

t_q = G("Cela soulève"); t_peut = G("Peut-on obtenir"); t_cont = G("C'est précisément ce qui rend")
t_un = G("D'un côté"); t_aut = G("De l'autre"); t_main = G("Et maintenant,", after=594.16); t_aill = G("est-ce que ce modèle pourrait")
t_hai = G("Commençons par Haïti"); t_pap = G("À Port-au-Prince", after=594.16); t_att = G("Ils s'attaquent")
t_rou = G("Des routes stratégiques"); t_qua = G("Des quartiers entiers deviennent"); t_fam = G("Des familles sont déplacées")
t_onu = G("Selon des estimations"); t_85 = G("les gangs contrôlaient", word="85"); t_cpx = G("La situation est donc")
t_dif = G("Mais il existe une différence"); t_sv = G("Au Salvador,", after=644.16); t_ht = G("En Haïti,", after=644.16)
t_poli = G("La police manque"); t_res = G("les ressources sont limitées"); t_ad = G("Autrement dit"); t_dab = G("Il faut d'abord permettre")

E.K = [(0, REF[0], REF[1], 1.12, 1), (g(t_main) - .5, REF[0], REF[1], 1.15, 1),
       (g(t_main) + .3, 2300, 950, .42, 0), (g(t_hai) - .3, 2300, 950, .45, 0),
       (g(t_hai) + .3, HT[0], HT[1], 1.6, 0), (g(t_pap) - .3, HT[0], HT[1], 1.8, 0),
       (g(t_pap) + .2, PAP[0], PAP[1], .9, -1), (g(t_onu) - .3, PAP[0] + 50, PAP[1], 1.1, -1),
       (g(t_onu), PAP[0], PAP[1], 1.0, -1), (E.DUR, PAP[0], PAP[1], 1.05, -1)]
S.FILLS = [("Haiti", g(t_aill), g(t_pap)), ("Mali", g(t_aill) + .3, g(t_hai)), ("Burkina Faso", g(t_aill) + .3, g(t_hai)), ("France", g(t_aill) + .6, g(t_hai))]
S.TAGS = [(HT, "HAÏTI", g(t_aill) + .2, (40, -70)), (ML, "MALI · BURKINA FASO", g(t_aill) + .5, (40, -70)), (FR, "FRANCE", g(t_aill) + .8, (40, -70)),
          (HT, "UNE CRISE SÉCURITAIRE EXTRÊMEMENT GRAVE", g(G("Haïti connaît")), (40, 60)),
          ((PAP[0] + 300, PAP[1] - 300), "PORT-AU-PRINCE", g(t_pap) + .3, (40, -90)),
          ((PAP[0] - 200, PAP[1] + 100), "GROUPES ARMÉS SUR DE VASTES PORTIONS DU TERRITOIRE", g(t_pap) + 1.2, (-350, 130)),
          ((PAP[0] + 250, PAP[1] - 100), "HABITANTS · ENTREPRISES · INFRASTRUCTURES", g(t_att) + .3, (40, -70)),
          ((PAP[0] - 350, PAP[1] - 200), "ROUTES BLOQUÉES", g(t_rou), (-250, -90)),
          ((PAP[0] + 100, PAP[1] + 50), "QUARTIERS INACCESSIBLES", g(t_qua), (60, 40)),
          ((PAP[0] - 100, PAP[1] + 250), "FAMILLES DÉPLACÉES", g(t_fam), (-250, 90))]
S.LINES = [(SV, HT, g(t_aill) - .1, .5), (SV, ML, g(t_aill) + .2, .6), (SV, FR, g(t_aill) + .5, .6)]
S.SRC = [(0, ""), (g(t_main) + .3, "Carte : Natural Earth (domaine public)"), (g(t_pap) + .2, "Photo : Port-au-Prince, vue aérienne"),
         (g(t_onu), "Source : estimations des Nations unies, 2025"), (g(t_dif), "")]
E.draw_overlays = make_overlays(S)

def screen_overlays(img, t):
    out = img.astype(np.float32)
    # security vs institutions (scale) + split screen
    if t < g(t_main) + .1:
        a = E.ss(t / .4) * (1 - E.ss((t - g(t_main) + .3) / .4))
        out *= 1 - .88 * a; pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        if t < g(t_un) - .1:
            typed(d, 150, "UNE QUESTION FONDAMENTALE", E.font(E.MONO, 40), t, g(t_q) + .2, 28, (210, 206, 196, al))
            if t > g(t_peut):
                tilt = 10 * E.ease((t - g(t_peut) - 1.5) / 2.0)
                cx, cy = W / 2, 520; L = 460; dx = L * math.cos(math.radians(tilt)); dy = L * math.sin(math.radians(tilt))
                d.polygon([(cx - 40, 820), (cx + 40, 820), (cx, cy)], fill=(160, 160, 150, al))
                d.line([(cx - dx, cy - dy), (cx + dx, cy + dy)], fill=(220, 216, 206, al), width=8)
                fm = E.font(E.MONO, 38)
                for sgn, s, col in ((-1, "SÉCURITÉ", RED), (1, "INSTITUTIONS", (235, 232, 222))):
                    x, y = cx + sgn * dx, cy + sgn * dy
                    d.line([(x, y), (x, y + 120)], fill=(200, 200, 190, al), width=3)
                    d.rectangle([x - 170, y + 120, x + 170, y + 190], fill=col + (al,) if sgn < 0 else (90, 90, 84, al))
                    w = fm.getbbox(s)[2]; d.text((x - w / 2, y + 133), s, font=fm, fill=(20, 20, 20, al) if sgn < 0 else (235, 232, 222, al))
                if t > g(t_cont):
                    fs = E.font(E.SERIF, 80); s = "UN MODÈLE CONTROVERSÉ"; w = fs.getbbox(s)[2]; d.text(((W - w) / 2, 880), s, font=fs, fill=RED + (al,))
        else:
            d.line([(W / 2, 220), (W / 2, 860)], fill=(120, 120, 110, al), width=2)
            fh, fb = E.font(E.MONO, 34), E.font(E.SERIF, 56)
            d.text((150, 260), "D'UN CÔTÉ", font=fh, fill=(200, 200, 190, al))
            for k, s in enumerate(("Des habitants qui veulent", "simplement vivre", "sans peur.")):
                if t > g(t_un) + .5 + .6 * k: d.text((150, 360 + 80 * k), s, font=fb, fill=(240, 236, 225, al))
            if t > g(t_aut) - .1:
                d.text((W / 2 + 90, 260), "DE L'AUTRE", font=fh, fill=(200, 200, 190, al))
                for k, s in enumerate(("Les défenseurs des droits", "humains : un État doit", "aussi respecter la loi.")):
                    if t > g(t_aut) + .5 + .9 * k: d.text((W / 2 + 90, 360 + 80 * k), s, font=fb, fill=RED + (al,) if k == 2 else (240, 236, 225, al))
        bug_and_source(d, t, S); return to_cv(pil)
    # UN 85 %
    if g(t_onu) - .1 < t < g(t_dif):
        a = E.ss((t - g(t_onu) + .1) / .4) * (1 - E.ss((t - g(t_dif) + .4) / .4))
        out *= 1 - .8 * a; pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        typed(d, 150, "NATIONS UNIES · 2025", E.font(E.MONO, 40), t, g(t_onu) + .2, 30, (210, 206, 196, al))
        u = E.ease((t - g(t_85) + .8) / 1.3); cx, cy, r = 620, 560, 250
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(70, 70, 66, al))
        if u > 0: d.pieslice([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * .85 * u, fill=RED + (al,))
        fs = E.font(E.SERIF, 200); s = f"{int(85 * max(0, u))} %"; d.text((1000, 380), s, font=fs, fill=RED + (al,))
        fm = E.font(E.MONO, 30)
        for k, s in enumerate(("DE LA ZONE MÉTROPOLITAINE DE PORT-AU-PRINCE", "CONTRÔLÉE OU INFLUENCÉE PAR LES GANGS")):
            if t > g(t_onu) + 1.0: d.text((1000, 640 + 50 * k), s, font=fm, fill=(235, 232, 222, al))
        if t > g(t_cpx): typed(d, 900, "UNE SITUATION PARTICULIÈREMENT COMPLEXE", E.font(E.MONO, 36), t, g(t_cpx), 30, RED + (al,))
        bug_and_source(d, t, S); return to_cv(pil)
    # Salvador vs Haiti comparison, then "d'abord reprendre le controle"
    if t > g(t_dif) - .1:
        a = E.ss((t - g(t_dif) + .1) / .4)
        out *= 1 - .88 * a; pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        if t < g(t_ad) - .1:
            typed(d, 120, "UNE DIFFÉRENCE FONDAMENTALE", E.font(E.MONO, 40), t, g(t_dif) + .3, 28, (210, 206, 196, al))
            d.line([(W / 2, 230), (W / 2, 900)], fill=(120, 120, 110, al), width=2)
            fh, fb = E.font(E.SERIF, 80), E.font(E.MONO, 32)
            if t > g(t_sv):
                d.text((200, 230), "SALVADOR", font=fh, fill=(240, 236, 225, al))
                for k, s in enumerate(("Des institutions nationales", "capables de mobiliser", "les forces de sécurité", "sur tout le territoire")):
                    if t > g(t_sv) + .8 + .6 * k: d.text((200, 380 + 56 * k), s, font=fb, fill=(220, 216, 206, al))
            if t > g(t_ht):
                d.text((W / 2 + 110, 230), "HAÏTI", font=fh, fill=RED + (al,))
                for k, (s, tk) in enumerate((("Des institutions", g(t_ht) + .8), ("beaucoup plus fragilisées", g(t_ht) + 1.4),
                                              ("Une police sans moyens", g(t_poli)), ("Des ressources limitées", g(t_res)),
                                              ("Un contrôle partiel", g(t_res) + 2.0), ("du territoire", g(t_res) + 2.4))):
                    if t > tk: d.text((W / 2 + 110, 380 + 56 * k), s, font=fb, fill=(220, 216, 206, al))
        else:
            typed(d, 300, "LE PROBLÈME N'EST PAS SEULEMENT", E.font(E.MONO, 44), t, g(t_ad) + .3, 30, (220, 216, 206, al))
            typed(d, 370, "D'ARRÊTER DES MILLIERS DE CRIMINELS.", E.font(E.MONO, 44), t, g(t_ad) + 1.8, 30, (220, 216, 206, al))
            if t > g(t_dab):
                fs = E.font(E.SERIF, 70)
                for k, s in enumerate(("D'abord : reprendre physiquement", "le contrôle des territoires.")):
                    if t > g(t_dab) + .9 * k: w = fs.getbbox(s)[2]; d.text(((W - w) / 2, 520 + 100 * k), s, font=fs, fill=RED + (al,) if k else (242, 238, 228, al))
        bug_and_source(d, t, S); return to_cv(pil)
    pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); bug_and_source(d, t, S); return to_cv(pil)
E.screen_overlays = screen_overlays

def build():
    E.add(E.make_paper([("RÉFORME CONSTITUTIONNELLE", 30), ("", 18), ("> LIMITE DES MANDATS PRÉSIDENTIELS", 26), ("", 26), ("JUILLET 2025", 26)], 820, 300), *REF, -1.5, -1)
    E.add(E.make_card(E.IMG["pap"], 1150), *PAP, 2, g(t_pap))
    return E.make_stamp("X")
E.build = build

if __name__ == "__main__":
    run(globals())
