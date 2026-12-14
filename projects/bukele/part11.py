"""Partie 11 (global 859.05 -> fin) : conclusion, question au public, abonnement GRAIN DE SABLE."""
import sys, math, numpy as np, cv2
from common import *
from PIL import Image, ImageDraw

G0, G1 = 853.21, 987.92
def g(a): return a - G0
_G = G
def G(prefix, after=853.16, word=None): return _G(prefix, after=max(after, 853.16), word=word)
E.DUR = G1 - G0; E.FADEIN = False
E.IMG = dict(onu=A + "bukele_onu.jpg", man=A + "manifestation_familles.jpg", tat=A + "tatouages_gang.jpg",
             gra=A + "graffiti_gang.jpg", bar=A + "haiti_barricade.jpg", pol=A + "bukele_police_armee.jpg")
E.build_bg = lambda: build_bg(True)
S = Scene(); NOTE_WD = 820
ONU, MAN, CHF, TAT, ETAT, GRA, BAR, POL = (2500, 1800), (1350, 2900), (2600, 3250), (3800, 2900), (3600, 3650), (1400, 3700), (1050, 1450), (2500, 2600)
HT = LL(-72.5, 19.0)

t_alo = G("Alors,"); t_qui = G("qui est vraiment"); t_o1 = G("Un président courageux"); t_o2 = G("Un dirigeant autoritaire")
t_o3 = G("Ou peut-être un mélange"); t_sec = G("Il est difficile de nier"); t_acc = G("Il est tout aussi important")
t_cpw = G("Il est tout aussi important", word="concentration")
t_chf = G("Il faut également garder"); t_cpt = G("La manière de compter"); t_don = G("l'accès aux données"); t_cri = G("l'accès aux données", word="critères")
t_lec = G("La véritable leçon"); t_men = G("C'est plutôt de comprendre"); t_mpw = G("C'est plutôt de comprendre", word="menace")
t_s1 = G("La sécurité est indispensable"); t_jus = G("Mais la justice,"); t_ins = G("les institutions et les libertés")
t_lib = G("les institutions et les libertés", word="libertés")
t_etat = G("Un État fort"); t_inn = G("C'est aussi un État capable"); t_jug = G("de juger équitablement"); t_dro = G("de garantir les droits")
t_ter = G("de garantir les droits", word="reprendre")
t_hai = G("Et c'est peut-être là"); t_haw = G("Et c'est peut-être là", word="Haïti"); t_afr = G("pour l'Afrique")
t_fer = G("Faut-il un président"); t_sol = G("Ou faut-il construire")
t_avi = G("Et maintenant,"); t_tet = G("Si vous étiez"); t_mal = G("du Mali,"); t_ado = G("adopteriez-vous")
t_acp = G("Accepteriez-vous"); t_aut = G("Ou pensez-vous"); t_com = G("Écrivez votre opinion"); t_lir = G("Je lirai")
t_doc = G("Et si vous aimez"); t_abo = G("abonnez-vous"); t_his = G("Parce que certaines"); t_end = GE("Parce que certaines")

MID = ((HT[0] + LL(-2, 14)[0]) / 2, (HT[1] + LL(-2, 14)[1]) / 2)
E.K = [(0, ONU[0], ONU[1], 1.0, 1), (g(t_acc) - .4, ONU[0], ONU[1], 1.1, 1),
       (g(t_acc) + .2, MAN[0], MAN[1], 1.0, -1), (g(t_chf) - .2, MAN[0] + 40, MAN[1], 1.06, -1),
       (g(t_chf) + .4, CHF[0], CHF[1], 1.05, 1), (g(t_lec) - .2, CHF[0], CHF[1], 1.12, 1),
       (g(t_lec) + .4, TAT[0], TAT[1], .95, -1), (g(t_s1) - .2, TAT[0], TAT[1], 1.05, -1),
       (g(t_etat) + .3, (ETAT[0] + GRA[0]) / 2, ETAT[1] - 50, .66, 0), (g(t_hai) - .3, (ETAT[0] + GRA[0]) / 2, ETAT[1] - 30, .7, 0),
       (g(t_hai) + .5, HT[0] - 300, HT[1] + 200, 1.0, 0), (g(t_afr) - .2, HT[0] - 250, HT[1] + 200, 1.08, 0),
       (g(t_afr) + .6, MID[0], MID[1] + 150, .5, 0), (g(t_fer) - .3, MID[0], MID[1] + 150, .54, 0),
       (g(t_fer) + .4, POL[0], POL[1], 1.0, 1), (g(t_avi), POL[0], POL[1], 1.1, 1), (E.DUR, POL[0], POL[1], 1.2, 1)]
S.FILLS = [("Haiti", g(t_haw), E.DUR + 5), ("Mali", g(t_afr) + .3, E.DUR + 5), ("Burkina Faso", g(t_afr) + .6, E.DUR + 5)]
S.TAGS = [((ONU[0] - 200, ONU[1] + 150), "SÉCURITÉ NETTEMENT AMÉLIORÉE · CHIFFRES OFFICIELS", g(t_sec) + 1.5, (-500, 230)),
          ((MAN[0] + 100, MAN[1] - 200), "ACCUSATIONS D'ABUS DOCUMENTÉES", g(t_acc) + 1.5, (80, -120)),
          ((MAN[0] - 100, MAN[1] + 200), "CONCENTRATION DU POUVOIR", g(t_cpw), (-200, 130)),
          ((TAT[0] - 200, TAT[1] - 200), "NE PAS COPIER À L'IDENTIQUE", g(t_lec) + 1.5, (-420, -110)),
          ((TAT[0] + 100, TAT[1] + 150), "LA MENACE PERMANENTE DES GROUPES CRIMINELS", g(t_mpw), (-300, 170)),
          ((GRA[0] + 150, GRA[1] - 100), "LE CONTRÔLE DU TERRITOIRE", g(t_ter) + .5, (100, -230)),
          ((BAR[0] + 150, BAR[1] - 150), "HAÏTI", g(t_haw) + .3, (120, -120)),
          ((POL[0] - 250, POL[1] - 200), "UN PRÉSIDENT FERME ?", g(t_fer) + .6, (-330, -110)),
          ((POL[0] + 250, POL[1] + 150), "OU DES INSTITUTIONS SOLIDES ?", g(t_sol) + .4, (40, 150))]
def under_items(c, h, items, dy=32):
    top, left = c[1] - h / 2, c[0] - NOTE_WD / 2 + 36
    return [((left, top + 121.6 + 44.2 * k + dy), (left + len(x) * 15.7, top + 121.6 + 44.2 * k + dy), t0, .4) for k, (x, t0) in enumerate(items)]
NC = [("? LA MANIÈRE DE COMPTER LES HOMICIDES", g(t_cpt)), ("? L'ACCÈS AUX DONNÉES", g(t_don)), ("? LES CRITÈRES UTILISÉS", g(t_cri))]
NE = [("> PROTÉGER LES INNOCENTS", g(t_inn) + 1.2), ("> JUGER ÉQUITABLEMENT", g(t_jug)), ("> GARANTIR LES DROITS", g(t_dro)),
      ("> GARDER LE CONTRÔLE DU TERRITOIRE", g(t_ter))]
S.UNDER = under_items(CHF, 330, NC) + under_items(ETAT, 380, NE)
S.SRC = [(0, "Photo : Nayib Bukele à l'Assemblée générale des Nations unies"), (g(t_acc) + .2, "Photo : manifestation de proches de détenus (MOVIR), San Salvador"),
         (g(t_chf) + .4, ""), (g(t_lec) + .4, "Photo : membres de la MS-13 en détention"), (g(t_s1) - .1, ""),
         (g(t_etat) + .3, "Photo : graffiti de gang au Salvador"), (g(t_hai) + .5, "Photo : barricade enflammée à Port-au-Prince"),
         (g(t_afr) + .6, "Carte : Natural Earth (domaine public)"), (g(t_fer) + .4, "Photo : Nayib Bukele et les forces armées du Salvador"), (g(t_avi), "")]
E.draw_overlays = make_overlays(S)

def dim(out, a, k=.88): return out * (1 - k * a)
def centered(d, y, s, f, fill): w = f.getbbox(s)[2]; d.text(((W - w) / 2, y), s, font=f, fill=fill)

def screen_overlays(img, t):
    out = img.astype(np.float32)
    # who really is Nayib Bukele + 3 answers
    if t < g(t_sec) - .1:
        a = 1 - E.ss((t - g(t_sec) + .5) / .4)
        pil = to_pil(dim(out, a, .82 if t > g(t_o1) else .9)); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        if t < g(t_o1) - .1:
            centered(d, 330, "QUI EST VRAIMENT", E.font(E.SERIF, 90), (242, 238, 228, al))
            if t > g(t_qui) - .2: centered(d, 460, "NAYIB BUKELE ?", E.font(E.SERIF, 130), RED + (al,))
        else:
            fm = E.font(E.MONO, 44)
            for k, (s, tk) in enumerate((("UN PRÉSIDENT COURAGEUX ?", g(t_o1)), ("UN DIRIGEANT AUTORITAIRE ?", g(t_o2)), ("UN MÉLANGE DES DEUX ?", g(t_o3)))):
                if t > tk:
                    cur = k == sum(t > x for x in (g(t_o1), g(t_o2), g(t_o3))) - 1
                    col = RED + (al,) if (k == 2 and cur) else ((240, 236, 225, al) if cur else (130, 130, 122, al))
                    typed(d, 330 + 130 * k, s, fm, t, tk, 30, col)
        bug_and_source(d, t, S); return to_cv(pil)
    # four pillars
    if g(t_s1) - .1 < t < g(t_etat) + .2:
        a = E.ss((t - g(t_s1) + .1) / .4) * (1 - E.ss((t - g(t_etat) + .2) / .4))
        pil = to_pil(dim(out, a)); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        fs = E.font(E.SERIF, 86)
        words = [("SÉCURITÉ", g(t_s1) + .2, RED), ("JUSTICE", g(t_jus) + .3, (242, 238, 228)),
                 ("INSTITUTIONS", g(t_ins), (242, 238, 228)), ("LIBERTÉS", g(t_lib), (242, 238, 228))]
        for k, (s, tk, c) in enumerate(words):
            if t > tk:
                u = E.backout((t - tk) / .4); w = fs.getbbox(s)[2]
                d.text(((W - w) / 2, 210 + 165 * k + 25 * (1 - u)), s, font=fs, fill=c + (int(al * min(1, u)),))
        bug_and_source(d, t, S); return to_cv(pil)
    # and you?
    if g(t_avi) - .1 < t < g(t_doc) + .1:
        a = E.ss((t - g(t_avi) + .1) / .4) * (1 - E.ss((t - g(t_doc) + .1) / .3))
        pil = to_pil(dim(out, a, .9)); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        if t < g(t_com) - .1:
            centered(d, 150, "ET VOUS ?", E.font(E.SERIF, 120), RED + (al,))
            fm = E.font(E.MONO, 36)
            if t > g(t_tet):
                typed(d, 370, "SI VOUS ÉTIEZ À LA TÊTE D'HAÏTI, DU MALI,", fm, t, g(t_tet), 26, (235, 232, 222, al))
                typed(d, 425, "DU BURKINA FASO OU D'UN AUTRE PAYS…", fm, t, g(t_mal) + .3, 26, (235, 232, 222, al))
            if t > g(t_ado): typed(d, 510, "ADOPTERIEZ-VOUS LES MÉTHODES DE BUKELE ?", fm, t, g(t_ado), 30, RED + (al,))
            if t > g(t_acp): typed(d, 650, "LA SÉCURITÉ À TOUT PRIX ?", E.font(E.MONO, 44), t, g(t_acp) + .3, 26, (242, 238, 228, al))
            if t > g(t_aut): typed(d, 740, "OU UNE AUTRE VOIE, SANS SACRIFIER LES LIBERTÉS ?", E.font(E.MONO, 40), t, g(t_aut) + .5, 26, (242, 238, 228, al))
        else:
            u = E.backout((t - g(t_com)) / .5); bw, bh = 1100, 250; x0, y0 = (W - bw) / 2, 330 + 30 * (1 - u)
            d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=40, fill=(242, 238, 228, al))
            d.polygon([(x0 + 160, y0 + bh - 2), (x0 + 130, y0 + bh + 90), (x0 + 270, y0 + bh - 2)], fill=(242, 238, 228, al))
            typed(d, y0 + 50, "VOTRE AVIS", E.font(E.SERIF, 80), t, g(t_com) + .2, 20, (20, 20, 20, al))
            typed(d, y0 + 160, "EN COMMENTAIRE", E.font(E.MONO, 40), t, g(t_com) + .8, 24, RED + (al,))
            if t > g(t_lir): centered(d, 720, "JE LIRAI VOS RÉACTIONS.", E.font(E.MONO, 34), (200, 196, 186, int(al * E.ss((t - g(t_lir)) / .4))))
        bug_and_source(d, t, S); return to_cv(pil)
    # outro: subscribe
    if t > g(t_doc) - .1:
        a = E.ss((t - g(t_doc) + .1) / .3)
        fade = 1 - E.ss((t - (E.DUR - 1.3)) / 1.2)
        pil = to_pil(dim(out, a, .95)); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        fs = E.font(E.SERIF, 120); s = "GRAIN DE SABLE"; w = fs.getbbox(s)[2]; x = (W - w) / 2
        u = E.ease((t - g(t_doc)) / .8)
        d.rectangle([x - 50, 250, x - 34, 390], fill=RED + (al,))
        d.text((x, 245 + 30 * (1 - u)), s, font=fs, fill=(242, 238, 228, int(al * u)))
        typed(d, 430, "POLITIQUE · ÉCONOMIE · SOCIÉTÉ", E.font(E.MONO, 34), t, g(t_doc) + 1.5, 20, (200, 196, 186, al))
        # subscribe button
        clicked = t > g(t_abo) + .6
        bx, by, bw, bh = W / 2 - 260, 560, 520, 120
        pulse = 1 + (.04 * math.sin(t * 7) if not clicked else 0)
        cx, cy = bx + bw / 2, by + bh / 2; hw, hh = bw / 2 * pulse, bh / 2 * pulse
        d.rounded_rectangle([cx - hw, cy - hh, cx + hw, cy + hh], radius=20, fill=((90, 90, 86) if clicked else RED) + (al,))
        fb = E.font(E.SERIF, 62); s = "ABONNÉ ✓" if clicked else "S'ABONNER"
        if clicked and "✓" not in fb.getbbox(s) and False: pass
        s = "ABONNÉ" if clicked else "S'ABONNER"; w = fb.getbbox(s)[2]; d.text((cx - w / 2, cy - 40), s, font=fb, fill=(245, 242, 235, al))
        # bell
        bxl, byl = bx + bw + 60, by + 20; ring = math.sin((t - g(t_abo) - .8) * 25) * 12 * max(0, 1 - (t - g(t_abo) - .8) / 1.2) if t > g(t_abo) + .8 else 0
        d.pieslice([bxl - 40 + ring, byl, bxl + 40 + ring, byl + 90], 180, 360, fill=(242, 238, 228, al))
        d.rectangle([bxl - 40 + ring, byl + 45, bxl + 40 + ring, byl + 80], fill=(242, 238, 228, al))
        d.ellipse([bxl - 10 + ring, byl + 80, bxl + 10 + ring, byl + 100], fill=(242, 238, 228, al))
        # cursor
        if t > g(t_abo) - .8:
            v = E.ease((t - g(t_abo) + .8) / .9); px, py = 1500 + (cx + 40 - 1500) * v, 950 + (cy + 10 - 950) * v
            if g(t_abo) + .5 < t < g(t_abo) + .8: px += 3; py += 3
            d.polygon([(px, py), (px, py + 58), (px + 15, py + 44), (px + 28, py + 70), (px + 38, py + 65), (px + 25, py + 40), (px + 45, py + 40)],
                      fill=(255, 255, 255, al), outline=(0, 0, 0, al))
        if t > g(t_his): typed(d, 800, "CERTAINES HISTOIRES MÉRITENT D'ÊTRE RACONTÉES.", E.font(E.MONO, 38), t, g(t_his) + .2, 28, RED + (al,))
        bug_and_source(d, t, S)
        res = to_cv(pil)
        return (res.astype(np.float32) * fade).astype(np.uint8)
    pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA"); bug_and_source(d, t, S); return to_cv(pil)
E.screen_overlays = screen_overlays

def build():
    E.add(E.make_card(E.IMG["onu"], 1100), *ONU, 1.5, -1)
    E.add(E.make_card(E.IMG["man"], 820), *MAN, -2, g(t_acc))
    E.add(E.make_paper([("LES CHIFFRES OFFICIELS", 30), ("", 18)] + [(x, 26) for x, _ in NC], NOTE_WD, 330), *CHF, 1.5, g(t_chf))
    E.add(E.make_card(E.IMG["tat"], 1000), *TAT, -1.5, g(t_lec))
    E.add(E.make_paper([("UN ÉTAT FORT, C'EST AUSSI…", 30), ("", 18)] + [(x, 26) for x, _ in NE], NOTE_WD, 380), *ETAT, 1.5, g(t_etat))
    E.add(E.make_card(E.IMG["gra"], 900), *GRA, -2, g(t_etat) + .4)
    E.add(E.make_card(E.IMG["bar"], 800), *BAR, 2, g(t_haw) - .2)
    E.add(E.make_card(E.IMG["pol"], 900), *POL, -1.5, g(t_fer))
    return E.make_stamp("X")
E.build = build

if __name__ == "__main__":
    run(globals())
