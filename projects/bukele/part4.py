"""Partie 4 (global 249.5 -> 340.5) : election 2019, plan de controle, etat d'exception, arrestations, CECOT."""
import sys, math, numpy as np, cv2
from common import *
from PIL import Image, ImageDraw

G0, G1 = 243.66, 334.86
def g(a): return a - G0
E.DUR = G1 - G0; E.FADEIN = False
E.IMG = dict(nb=A + "bukele_campagne_2019.jpg", crs=A + "crs_rapport.jpg", pol=A + "police_operation.jpg",
             cec=A + "cecot_aerien.jpg", maire=A + "bukele_maire.jpg")
E.build_bg = lambda: build_bg(True)
S = Scene()
NOTE_WD = 760
SV = LL(-88.9, 13.7)
PRO, MA = (4250, 3870), (4520, 2960)
NB2, CRS, POL, SUS, CEC = (3300, 2950), (1350, 2350), (2350, 2500), (1200, 3350), (2700, 3500)

t_2019 = G("En 2019"); t_ctrl = G("Mais Bukele ne veut"); t_plan = G("En juin 2019"); t_forces = G("Les forces de sécurité")
t_mars = G("Mais le véritable tournant"); t_exc = G("le gouvernement déclare"); t_tout = G("Et là"); t_susp = G("L'état d'exception permet")
t_pol = G("La police et l'armée"); t_mill = G("Des milliers de personnes"); t_diz = G("Puis des dizaines"); t_ops = G("Les opérations se multiplient")
t_gouv = G("Le gouvernement affirme"); t_msg = G("Son message est clair"); t_q = G("Mais une question importante"); t_rep = G("La réponse de Bukele")
t_cec = G("Le CECOT,"); t_inau = G("Inaugurée en 2023"); t_40 = G("cette prison de très haute", word="40")

E.K = [(0, PRO[0], PRO[1], 1.22, 1), (g(t_2019) + .4, NB2[0], NB2[1], .95, 0), (g(t_plan) - 1.0, NB2[0], NB2[1], 1.12, 0),
       (g(t_plan) - .3, SV[0], SV[1], 1.6, 0), (g(t_mars) - .4, SV[0], SV[1], 1.9, 0),
       (g(t_mars), CRS[0], CRS[1], .95, -1), (g(t_tout) - .2, CRS[0] + 60, CRS[1] - 80, 1.2, -1),
       (g(t_susp), SUS[0], SUS[1], 1.05, 1), (g(t_pol) - .3, SUS[0], SUS[1], 1.12, 1),
       (g(t_pol), POL[0], POL[1], .95, 0), (g(t_q) - .3, POL[0] + 80, POL[1], 1.15, 0),
       (g(t_rep), CEC[0], CEC[1], .8, -1), (E.DUR, CEC[0] - 60, CEC[1], .95, -1)]

S.FILLS = [("El Salvador", g(t_plan) - .3, g(t_mars) - .2)]
# control zones lighting up across the country
ZONES = [LL(-89.6, 13.85), LL(-89.2, 13.7), LL(-88.9, 13.95), LL(-88.5, 13.5), LL(-88.1, 13.6), LL(-89.0, 13.45)]
S.ELLS = [(z, 22, 18, g(t_forces) + .45 * k, .3) for k, z in enumerate(ZONES)]
S.ELLS += [((CRS[0] - 120, CRS[1] - 300), 240, 40, g(t_exc) + .8, .4)]
S.TAGS = [((NB2[0], NB2[1] - 330), "2019 · ÉLU PRÉSIDENT", g(t_2019) + .5, (-200, -80)),
          ((NB2[0] + 150, NB2[1]), "REPRENDRE LE CONTRÔLE DU TERRITOIRE", g(G("Il veut reprendre")), (60, 60)),
          (SV, "PLAN DE CONTRÔLE TERRITORIAL · JUIN 2019", g(t_plan) + .4, (40, -110)),
          (SV, "FORCES DE SÉCURITÉ DÉPLOYÉES", g(t_forces), (40, 60)),
          ((CRS[0] + 200, CRS[1] - 380), "MARS 2022", g(t_mars) + .6, (40, -90)),
          ((CRS[0] - 120, CRS[1] - 300), "ÉTAT D'EXCEPTION", g(t_exc) + .7, (-420, -110)),
          ((POL[0] - 200, POL[1] - 250), "POLICE ET ARMÉE", g(t_pol) + .5, (-260, -90)),
          ((POL[0] + 150, POL[1] + 150), "QUARTIERS BASTIONS DES GANGS", g(t_ops) + .3, (60, 100)),
          ((POL[0], POL[1] - 300), "« DÉMANTELER LES STRUCTURES CRIMINELLES »", g(t_gouv) + .3, (-330, -120)),
          ((CEC[0] + 300, CEC[1] - 350), "CECOT · CENTRE DE CONFINEMENT DU TERRORISME", g(t_cec), (-500, -110)),
          ((CEC[0] - 300, CEC[1] + 200), "INAUGURÉ EN 2023", g(t_inau), (-200, 100))]
def under_items(c, h, items):
    top, left = c[1] - h / 2, c[0] - NOTE_WD / 2 + 36
    return [((left, top + 121.6 + 44.2 * k + 32), (left + len(x) * 15.7, top + 121.6 + 44.2 * k + 32), t0, .4) for k, (x, t0) in enumerate(items)]
S.UNDER = [((x0, y), (x1, y), t0, .4) for x0, x1, y, t0 in []]
S.SRC = [(0, ""), (g(t_2019), "Photo : Nayib Bukele, soirée électorale, février 2019"), (g(t_plan) - .3, "Carte : Natural Earth (domaine public)"),
         (g(t_mars), "Document : Congressional Research Service, « El Salvador's State of Exception », févr. 2025"),
         (g(t_susp), "Source : Congressional Research Service, févr. 2025"),
         (g(t_pol), "Photo : opération de police au Salvador"),
         (g(t_mill), "Chiffre : autorités salvadoriennes, citées par le CRS (mars 2022 – janv. 2025)"),
         (g(t_ops), "Photo : opération de police au Salvador"), (g(t_q) - .2, ""),
         (g(t_rep), "Photo : CECOT, vue aérienne"), (g(t_40), "Capacité annoncée par le gouvernement salvadorien")]
E.draw_overlays = make_overlays(S)

SUSP_ITEMS = [("> LIBERTÉ D'ASSOCIATION", .6), ("> DROIT À UNE PROCÉDURE RÉGULIÈRE", 2.2), ("> ACCÈS À UN AVOCAT", 3.8), ("> POUVOIRS D'ARRESTATION ÉLARGIS", 5.6)]
def stamp_draw(pil, t, t0, text):
    if t < t0: return
    u = (t - t0) / .22; sc = 1.7 - .7 * E.backout(u, 2.2)
    f = E.font(E.SERIF, int(120 * sc)); w = f.getbbox(text)[2]
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x, y = (W - w) / 2, H / 2 - 90 * sc
    d.rectangle([x - 30 * sc, y - 10 * sc, x + w + 30 * sc, y + 160 * sc], outline=RED + (235,), width=int(10 * sc))
    d.text((x, y), text, font=f, fill=RED + (235,))
    lay = lay.rotate(-8, center=(W / 2, H / 2))
    pil.alpha_composite(lay)

def screen_overlays(img, t):
    out = img.astype(np.float32)
    # stamp "ETAT D'EXCEPTION" on "Et la, tout change"
    if g(t_tout) - .05 < t < g(t_susp) + .3:
        k = 1 - E.ss((t - g(t_susp) + .2) / .4)
        if t - g(t_tout) < .3:   # shake + rgb split
            out = np.roll(out, int(12 * math.sin(t * 90)), axis=1)
            out[..., 2] = np.roll(out[..., 2], 10, axis=1); out[..., 0] = np.roll(out[..., 0], -10, axis=1)
        out *= 1 - .35 * k
        pil = to_pil(out).convert("RGBA"); stamp_draw(pil, t, g(t_tout), "ÉTAT D'EXCEPTION")
        pil = pil.convert("RGB"); d = ImageDraw.Draw(pil, "RGBA"); bug_and_source(d, t, S); return to_cv(pil)
    # strike the suspended guarantees on the SUS paper (screen-space, the camera holds still there)
    pil = to_pil(out); d = ImageDraw.Draw(pil, "RGBA")
    # arrest counter
    if g(t_mill) < t < g(t_ops) + .3:
        a = E.ss((t - g(t_mill)) / .3) * (1 - E.ss((t - g(t_ops)) / .3))
        u = E.ease((t - g(t_mill)) / (g(t_ops) - g(t_mill) - .6)); v = int(84000 * u ** 1.6)
        d.rectangle([W - 760, H - 330, W - 60, H - 110], fill=(12, 12, 12, int(220 * a)))
        d.text((W - 730, H - 320), f"{v:,}".replace(",", " "), font=E.font(E.SERIF, 120), fill=RED + (int(255 * a),))
        d.text((W - 730, H - 170), "PERSONNES DÉTENUES (MARS 2022 – JANV. 2025)", font=E.font(E.MONO, 22), fill=(230, 228, 220, int(255 * a)))
    # question card
    if g(t_q) - .1 < t < g(t_rep) + .2:
        a = E.ss((t - g(t_q) + .1) / .35) * (1 - E.ss((t - g(t_rep) + .2) / .4))
        o = np.array(pil).astype(np.float32) * (1 - .75 * a); pil = Image.fromarray(o.astype(np.uint8)); d = ImageDraw.Draw(pil, "RGBA")
        typed(d, 380, "QUE FAIRE DE TOUTES", E.font(E.MONO, 56), t, g(t_q) + .2, 22, (235, 232, 222, int(255 * a)))
        typed(d, 470, "CES PERSONNES ARRÊTÉES ?", E.font(E.MONO, 56), t, g(G("que faire de toutes")) + .4, 22, (235, 232, 222, int(255 * a)))
    # 40 000 counter
    if g(t_40) - .2 < t:
        a = E.ss((t - g(t_40) + .2) / .3)
        u = E.ease((t - g(t_40) + .2) / 1.3); v = int(40000 * u)
        d.rectangle([60, 120, 740, 330], fill=(12, 12, 12, int(220 * a)))
        d.text((90, 130), f"{v:,}".replace(",", " "), font=E.font(E.SERIF, 120), fill=RED + (int(255 * a),))
        d.text((90, 280), "DÉTENUS · CAPACITÉ ANNONCÉE", font=E.font(E.MONO, 26), fill=(230, 228, 220, int(255 * a)))
    bug_and_source(d, t, S); return to_cv(pil)
E.screen_overlays = screen_overlays

def susp_lines():
    top, left = SUS[1] - 380 / 2, SUS[0] - NOTE_WD / 2 + 36
    out = []
    for k, (x, dt) in enumerate(SUSP_ITEMS):
        y = top + 121.6 + 44.2 * k + 16
        out.append(((left, y), (left + len(x) * 15.7, y), g(t_susp) + dt, .35))
    return out
S.UNDER = susp_lines()

def build():
    E.add(E.make_paper([("SES PROMESSES", 30), ("", 18), ("> COMBATTRE LA CORRUPTION", 26), ("> MODERNISER LE PAYS", 26), ("> ROMPRE AVEC LES ANCIENNES", 26), ("  PRATIQUES POLITIQUES", 26)], NOTE_WD, 380), *PRO, -1, -1)
    E.add(E.make_card(E.IMG["maire"], 700), *MA, 2.5, -1)
    E.add(E.make_card(E.IMG["nb"], 820), *NB2, -2, g(t_2019) - .2)
    E.add(E.make_card(E.IMG["crs"], 760), *CRS, -2, g(t_mars) - .3)
    E.add(E.make_paper([("ÉTAT D'EXCEPTION : CE QUI CHANGE", 30), ("", 18)] + [(x, 26) for x, _ in SUSP_ITEMS], NOTE_WD, 380), *SUS, 1.5, g(t_susp) - .3)
    E.add(E.make_card(E.IMG["pol"], 1000), *POL, 2, g(t_pol) - .3)
    E.add(E.make_card(E.IMG["cec"], 1100), *CEC, -2, g(t_rep) - .3)
    return E.make_stamp("X")
E.build = build

if __name__ == "__main__":
    run(globals())
