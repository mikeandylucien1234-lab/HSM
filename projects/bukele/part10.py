"""Partie 10 (global 745.46 -> 859.05) : Sahel (suite) et France."""
import sys, math, numpy as np, cv2
from common import *
from PIL import Image, ImageDraw

G0, G1 = 739.62, 853.21
def g(a): return a - G0
_G = G
def G(prefix, after=739.16, word=None): return _G(prefix, after=max(after, 739.16), word=word)
E.DUR = G1 - G0; E.FADEIN = False
E.IMG = dict(sah=A + "sahel.jpg", car=A + "sahel_carte.jpg", sol=A + "sahel_soldats.jpg", mc=A + "marseille_cite.jpg",
             sen=A + "senat_rapport.jpg", mp=A + "marseille_police.jpg", tri=A + "tribunal_france.jpg", sai=A + "saisie_drogue.jpg")
E.build_bg = lambda: build_bg(True)
S = Scene(); NOTE_WD = 820
SAH, CAR, SOL, NOTE1 = (3500, 2400), (2250, 2350), (2300, 3300), (3450, 3350)
FR = LL(2.5, 46.5); MRS = LL(5.37, 43.3)
MC, SEN, MP, TRI, SAI, FRN = (1150, 750), (2150, 700), (1150, 1550), (2200, 1500), (900, 3300), (900, 2450)

t_imp = G("Elles peuvent s'implanter"); t_axe = G("contrôler des axes"); t_inf = G("contrôler des axes", word="influence")
t_dif = G("C'est une différence essentielle"); t_sv = G("Au Salvador,", after=744.16); t_sv2 = G("la stratégie de Bukele visait")
t_sah = G("Au Sahel,", after=754.16); t_vas = G("les défis sont plus vastes"); t_mil = G("Les opérations militaires seules")
t_pro = G("Il faut aussi protéger"); t_ser = G("restaurer les services publics"); t_con = G("renforcer la confiance")
t_sol = G("renforcer la confiance", word="trouver")
t_pri = G("Une prison géante"); t_pau = G("Une prison géante", word="pauvreté"); t_abs = G("à l'absence de services")
t_ten = G("aux tensions communautaires"); t_fai = G("aux tensions communautaires", word="faiblesse")
t_mod = G("Le modèle salvadorien peut"); t_uni = G("mais il ne constitue pas")
t_fra = G("Et qu'en est-il de la France"); t_mrs = G("À Marseille,"); t_tra = G("le trafic de drogue et les règlements")
t_reg = G("le trafic de drogue et les règlements", word="règlements")
t_sen = G("Le Sénat français"); t_49 = G("Le Sénat français", word="49")
t_qua = G("Dans certains quartiers,", after=794.16); t_pre = G("les réseaux criminels exercent")
t_eco = G("les réseaux criminels exercent", word="contrôler")
t_rap = G("La situation peut rappeler"); t_pas = G("Mais la France n'est pas")
t_ins = G("Elle possède des institutions"); t_pol = G("une police nationale"); t_ren = G("des services de renseignement")
t_dem = G("des services de renseignement", word="système"); t_moy = G("Les moyens de lutte")
t_enq = G("La France peut renforcer"); t_bla = G("lutter contre le blanchiment"); t_dis = G("démanteler les réseaux")
t_tem = G("démanteler les réseaux", word="protéger"); t_coo = G("Elle peut également s'inspirer")
t_arr = G("Mais instaurer une politique"); t_sus = G("Mais instaurer une politique", word="suspendre")
t_ne = G("Mais instaurer une politique", word="constituerait"); t_lib = G("Cela poserait des questions")

E.K = [(0, SAH[0], SAH[1], 1.05, 1), (g(t_imp) + .1, CAR[0], CAR[1], .95, -1), (g(t_dif) - .2, CAR[0], CAR[1], 1.05, -1),
       (g(t_sah) + .2, SOL[0], SOL[1], .95, 1), (g(t_pro) - .1, SOL[0] + 60, SOL[1], 1.02, 1),
       (g(t_pro) + .5, NOTE1[0], NOTE1[1], 1.05, -1), (g(t_pri) - .2, NOTE1[0], NOTE1[1] + 30, 1.12, -1),
       (g(t_fra) + .1, FR[0] - 150, FR[1] + 250, 1.35, 0), (g(t_mrs) - .1, FR[0] - 100, FR[1] + 300, 1.45, 0),
       (g(t_mrs) + .5, MC[0], MC[1], .95, 1), (g(t_sen) - .3, MC[0], MC[1], 1.02, 1),
       (g(t_sen) + .3, SEN[0], SEN[1], 1.0, -1), (g(t_qua) - .3, SEN[0], SEN[1] + 20, 1.08, -1),
       (g(t_qua) + .3, MP[0], MP[1], .95, 1), (g(t_rap) - .2, MP[0], MP[1], 1.05, 1),
       (g(t_ins) + .2, TRI[0], TRI[1], .95, -1), (g(t_enq) - .3, TRI[0], TRI[1] + 30, 1.05, -1),
       (g(t_enq) + .4, FRN[0] + 100, (SAI[1] + FRN[1]) / 2, .82, 0), (g(t_arr), FRN[0] + 100, (SAI[1] + FRN[1]) / 2, .9, 0),
       (E.DUR, FRN[0] + 100, (SAI[1] + FRN[1]) / 2, .95, 0)]
S.FILLS = [("France", g(t_fra) + .2, E.DUR + 5)]
S.TAGS = [((CAR[0] - 200, CAR[1] - 150), "ZONES RURALES", g(t_imp) + 1.0, (-260, -110)),
          ((CAR[0] + 150, CAR[1] - 50), "AXES DE CIRCULATION", g(t_axe) + .3, (90, -120)),
          ((CAR[0] + 100, CAR[1] + 150), "INFLUENCE SUR LES POPULATIONS", g(t_inf), (60, 110)),
          ((SOL[0] - 200, SOL[1] - 220), "DES DÉFIS PLUS VASTES", g(t_vas), (-260, -100)),
          ((SOL[0] + 150, SOL[1] + 150), "LA FORCE MILITAIRE SEULE NE SUFFIT PAS", g(t_mil) + 1.0, (-120, 130)),
          (MRS, "MARSEILLE", g(t_fra) + 1.2, (60, 60)),
          ((MC[0] - 250, MC[1] - 150), "TRAFIC DE DROGUE", g(t_tra) + .5, (-300, -120)),
          ((MC[0] + 200, MC[1] + 150), "RÈGLEMENTS DE COMPTES", g(t_reg), (60, 120)),
          ((MP[0] - 200, MP[1] - 100), "PRESSION SUR LES HABITANTS", g(t_pre) + 1.2, (-380, -130)),
          ((MP[0] + 150, MP[1] + 100), "CONTRÔLE D'ACTIVITÉS ÉCONOMIQUES", g(t_eco), (-60, 170)),
          ((TRI[0] - 250, TRI[1] - 200), "INSTITUTIONS JUDICIAIRES", g(t_ins) + .6, (-330, -110)),
          ((TRI[0] + 250, TRI[1] - 150), "POLICE NATIONALE", g(t_pol), (70, -110)),
          ((TRI[0] + 250, TRI[1] + 100), "RENSEIGNEMENT", g(t_ren) + .5, (80, 40)),
          ((TRI[0] - 200, TRI[1] + 200), "SYSTÈME DÉMOCRATIQUE", g(t_dem), (-330, 110)),
          ((TRI[0], TRI[1] + 250), "DES MOYENS ADAPTÉS AU CONTEXTE", g(t_moy) + 1.0, (-100, 190)),
          ((SAI[0] + 300, SAI[1] - 100), "SAISIE · POLICE NATIONALE", g(t_enq) + .8, (120, -60))]
def under_items(c, h, items, dy=32):
    top, left = c[1] - h / 2, c[0] - NOTE_WD / 2 + 36
    return [((left, top + 121.6 + 44.2 * k + dy), (left + len(x) * 15.7, top + 121.6 + 44.2 * k + dy), t0, .4) for k, (x, t0) in enumerate(items)]
N1 = [("> PROTÉGER LES POPULATIONS", g(t_pro) + .3), ("> RESTAURER LES SERVICES PUBLICS", g(t_ser)),
      ("> RENFORCER LA CONFIANCE", g(t_con)), ("> SOLUTIONS POLITIQUES", g(t_sol))]
NF = [("> ENQUÊTES FINANCIÈRES", g(t_enq) + .8), ("> LUTTE CONTRE LE BLANCHIMENT", g(t_bla)),
      ("> DÉMANTELER LES RÉSEAUX", g(t_dis)), ("> PROTÉGER TÉMOINS ET HABITANTS", g(t_tem)),
      ("> COORDINATION SÉCURITAIRE", g(t_coo) + 1.5)]
S.UNDER = under_items(NOTE1, 370, N1) + under_items(FRN, 420, NF)
S.SRC = [(0, "Photo : paysage du Sahel"), (g(t_imp) + .1, "Carte : Africa Center for Strategic Studies, Washington"), (g(t_dif) - .1, ""),
         (g(t_sah) + .2, "Photo : soldats des forces armées, Sahel"), (g(t_pro) + .5, ""),
         (g(t_fra) + .1, "Carte : Natural Earth (domaine public)"), (g(t_mrs) + .5, "Photo : cités des quartiers nord de Marseille"),
         (g(t_sen) + .3, "Document : IRIS, « Lutte contre le narcotrafic : le rapport du Sénat sera-t-il suivi d'effets ? », juin 2024"),
         (g(t_qua) + .3, "Photo : intervention de police à Marseille"), (g(t_rap) - .1, ""),
         (g(t_ins) + .2, "Photo : Palais de justice de Paris"), (g(t_enq) + .4, "Photo : saisie de la Police nationale (DCPJ)"), (g(t_arr), "")]
E.draw_overlays = make_overlays(S)

def dim(out, a, k=.88): return out * (1 - k * a)

def screen_overlays(img, t):
    out = img.astype(np.float32)
    # Salvador vs Sahel
    if g(t_dif) - .1 < t < g(t_sah) + .2:
        a = E.ss((t - g(t_dif) + .1) / .4) * (1 - E.ss((t - g(t_sah) + .2) / .4))
        pil = to_pil(dim(out, a)); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        typed(d, 120, "UNE DIFFÉRENCE ESSENTIELLE", E.font(E.MONO, 40), t, g(t_dif) + .2, 28, (210, 206, 196, al))
        d.line([(W / 2, 230), (W / 2, 900)], fill=(120, 120, 110, al), width=2)
        fh, fb = E.font(E.SERIF, 80), E.font(E.MONO, 32)
        d.text((200, 230), "SALVADOR", font=fh, fill=(240, 236, 225, al))
        for k, s in enumerate(("Des gangs criminels", "urbains", "Des structures", "bien identifiées")):
            if t > g(t_sv2) + 1.2 * k: d.text((200, 380 + 56 * k), s, font=fb, fill=(220, 216, 206, al))
        d.text((W / 2 + 110, 230), "SAHEL", font=fh, fill=RED + (al,))
        for k, s in enumerate(("Des groupes armés insurgés", "Des zones rurales", "Des revendications", "idéologiques")):
            if t > g(t_dif) + .8 + .5 * k: d.text((W / 2 + 110, 380 + 56 * k), s, font=fb, fill=(220, 216, 206, al))
        bug_and_source(d, t, S); return to_cv(pil)
    # a giant prison cannot solve...
    if g(t_pri) - .1 < t < g(t_fra) + .2:
        a = E.ss((t - g(t_pri) + .1) / .4) * (1 - E.ss((t - g(t_fra) + .2) / .4))
        pil = to_pil(dim(out, a)); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        if t < g(t_mod) - .1:
            fs = E.font(E.SERIF, 72); s = "UNE PRISON GÉANTE"; w = fs.getbbox(s)[2]; d.text(((W - w) / 2, 170), s, font=fs, fill=(242, 238, 228, al))
            typed(d, 290, "NE PEUT PAS RÉSOUDRE À ELLE SEULE :", E.font(E.MONO, 38), t, g(t_pri) + 1.0, 30, RED + (al,))
            fm = E.font(E.MONO, 40)
            for k, (s, tk) in enumerate((("LA PAUVRETÉ", g(t_pau)), ("L'ABSENCE DE SERVICES PUBLICS", g(t_abs)),
                                          ("LES TENSIONS COMMUNAUTAIRES", g(t_ten)), ("LA FAIBLESSE DE L'ÉTAT", g(t_fai)))):
                if t > tk:
                    u = E.ss((t - tk) / .3); y = 420 + 95 * k; w = fm.getbbox(s)[2]
                    d.text(((W - w) / 2, y + 20 * (1 - u)), s, font=fm, fill=(225, 221, 210, int(al * u)))
        else:
            fm = E.font(E.MONO, 44)
            for k, (s, ok, tk) in enumerate((("DES PISTES DE RÉFLEXION", True, g(t_mod) + .3), ("UNE SOLUTION UNIVERSELLE", False, g(t_uni)))):
                if t > tk:
                    y = 380 + 170 * k; w = fm.getbbox(s)[2]; x = (W - w) / 2 + 60
                    d.text((x, y), s, font=fm, fill=(235, 232, 222, al))
                    col = (110, 190, 110, al) if ok else RED + (al,)
                    if ok: d.line([(x - 110, y + 28), (x - 85, y + 52), (x - 40, y)], fill=col, width=9)
                    else:
                        d.line([(x - 105, y), (x - 50, y + 55)], fill=col, width=9); d.line([(x - 50, y), (x - 105, y + 55)], fill=col, width=9)
                        u = E.ease((t - tk - 1.2) / .4)
                        if u > 0: d.line([(x - 10, y + 30), (x - 10 + (w + 20) * u, y + 30)], fill=col, width=7)
        bug_and_source(d, t, S); return to_cv(pil)
    # Senate figure: 49
    if g(t_49) - .2 < t < g(t_qua) + .2:
        a = E.ss((t - g(t_49) + .2) / .3) * (1 - E.ss((t - g(t_qua)) / .3))
        pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        x0, y0 = 1230, 300
        d.rectangle([x0, y0, x0 + 560, y0 + 380], fill=(14, 14, 14, int(215 * a)))
        d.rectangle([x0, y0, x0 + 10, y0 + 380], fill=RED + (al,))
        n = int(49 * E.ease((t - g(t_49)) / 1.4))
        d.text((x0 + 50, y0 + 20), f"{n}", font=E.font(E.SERIF, 190), fill=RED + (al,))
        fm = E.font(E.MONO, 28)
        for k, s in enumerate(("RÈGLEMENTS DE COMPTES", "LIÉS AU NARCOTRAFIC", "MARSEILLE · 2023")):
            d.text((x0 + 50, y0 + 240 + 40 * k), s, font=fm, fill=(235, 232, 222, al))
        d.text((x0 + 50, y0 + 395), "SOURCE : SÉNAT FRANÇAIS", font=E.font(E.MONO, 20), fill=(200, 196, 186, al))
        bug_and_source(d, t, S); return to_cv(pil)
    # France is not Salvador
    if g(t_rap) - .1 < t < g(t_ins) + .2:
        a = E.ss((t - g(t_rap) + .1) / .4) * (1 - E.ss((t - g(t_ins) + .2) / .4))
        pil = to_pil(dim(out, a)); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        typed(d, 300, "CERTAINS ASPECTS DU SALVADOR D'AVANT BUKELE…", E.font(E.MONO, 40), t, g(t_rap) + .3, 34, (210, 206, 196, al))
        if t > g(t_pas):
            fs = E.font(E.SERIF, 130); u = E.backout((t - g(t_pas)) / .45)
            parts = [("FRANCE", (242, 238, 228)), ("  ≠  ", RED), ("SALVADOR", (242, 238, 228))]
            tw = sum(fs.getbbox(s)[2] for s, _ in parts); x = (W - tw) / 2
            for s, c in parts:
                d.text((x, 470 + 30 * (1 - u)), s, font=fs, fill=c + (al,)); x += fs.getbbox(s)[2]
        bug_and_source(d, t, S); return to_cv(pil)
    # mass arrests / suspended guarantees -> liberties
    if t > g(t_arr) - .1:
        a = E.ss((t - g(t_arr) + .1) / .4)
        pil = to_pil(dim(out, a)); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        fs = E.font(E.SERIF, 70)
        for k, (s, tk) in enumerate((("ARRESTATIONS MASSIVES", g(t_arr) + .8), ("GARANTIES SUSPENDUES", g(t_sus)))):
            if t > tk: w = fs.getbbox(s)[2]; d.text(((W - w) / 2, 230 + 100 * k), s, font=fs, fill=(240, 236, 225, al))
        if t > g(t_ne):
            typed(d, 470, "≠ UNE SIMPLE ADAPTATION DU MODÈLE", E.font(E.MONO, 44), t, g(t_ne), 28, RED + (al,))
        if t > g(t_lib):
            fm = E.font(E.MONO, 50)
            for k, s in enumerate(("LIBERTÉS INDIVIDUELLES ?", "ÉTAT DE DROIT ?")):
                tk = g(t_lib) + 2.2 + 1.6 * k
                if t > tk:
                    u = E.ss((t - tk) / .3); w = fm.getbbox(s)[2]
                    d.text(((W - w) / 2, 640 + 90 * k), s, font=fm, fill=RED + (int(al * u),))
        bug_and_source(d, t, S); return to_cv(pil)
    pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); bug_and_source(d, t, S); return to_cv(pil)
E.screen_overlays = screen_overlays

def build():
    E.add(E.make_card(E.IMG["sah"], 1000), *SAH, -2, -1)
    E.add(E.make_card(E.IMG["car"], 1100), *CAR, 1.5, g(t_imp) - .2)
    E.add(E.make_card(E.IMG["sol"], 1000), *SOL, -2, g(t_sah))
    E.add(E.make_paper([("CE QU'IL FAUT AUSSI", 30), ("", 18)] + [(x, 26) for x, _ in N1], NOTE_WD, 370), *NOTE1, 1.5, g(t_pro))
    E.add(E.make_card(E.IMG["mc"], 1000), *MC, -2, g(t_mrs) + .2)
    E.add(E.make_card(E.IMG["sen"], 560), *SEN, 2, g(t_sen))
    E.add(E.make_card(E.IMG["mp"], 900), *MP, -1.5, g(t_qua))
    E.add(E.make_card(E.IMG["tri"], 760), *TRI, 2, g(t_ins))
    E.add(E.make_card(E.IMG["sai"], 1000), *SAI, -2, g(t_enq) + .2)
    E.add(E.make_paper([("CE QUE LA FRANCE PEUT FAIRE", 30), ("", 18)] + [(x, 26) for x, _ in NF], NOTE_WD, 420), *FRN, 1.5, g(t_enq) + .5)
    return E.make_stamp("X")
E.build = build

if __name__ == "__main__":
    run(globals())
