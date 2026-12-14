"""Partie 1 (0:00-1:27.2) - Bukele documentaire, style Kaz Documentary."""
import sys, math, numpy as np, cv2
sys.path.insert(0, "/home/user/HSM/video-studio-plugin/skills/kaz-documentary/scripts")
import board_engine as E
from PIL import Image, ImageDraw

A = "/home/user/HSM/projects/bukele/assets/"
E.IMG = dict(mrs=A + "marseille.jpg", pap=A + "haiti_deplaces.jpg", sahel=A + "sahel_village.jpg",
             cecot=A + "cecot_aerien.jpg", nb=A + "bukele_portrait.jpg")
sys.path.insert(0, "/home/user/HSM/projects/bukele")
W, H = E.W, E.H
END = 87.2
E.DUR = END

def build_bg():
    bg = np.zeros((E.WH, E.WW, 3), np.float32) + np.array([42, 40, 22], np.float32)
    n = cv2.resize(E.rng.random((E.WH // 40, E.WW // 40)).astype(np.float32), (E.WW, E.WH), interpolation=cv2.INTER_CUBIC)
    bg += (n[..., None] - .5) * 14
    for g in range(0, E.WW, 250): bg[:, g:g + 2] += 6
    for g in range(0, E.WH, 250): bg[g:g + 2, :] += 6
    return np.clip(bg, 0, 255).astype(np.uint8)
E.build_bg = build_bg

MRS, NOTE, PAP, NOTE2 = (1200, 1000), (2150, 1150), (3400, 900), (4350, 1200)
SAH, CEC, NB = (3500, 2250), (1250, 2450), (2650, 3600)
IM = [(2500, 2050), (2550, 2330), (2500, 2610), (2550, 2890)]   # 4 notes "imaginez"

E.K = [(0, 1200, 1000, .78, -1), (5.9, 1200, 960, .98, -1),
       (6.5, 2080, 1120, 1.05, 0), (9.3, 2090, 1120, 1.15, 0),
       (9.8, 980, 820, 1.45, -1.5), (12.6, 960, 800, 1.7, -1.5),
       (13.3, 3400, 900, .85, 1), (17.4, 3400, 880, .95, 1),
       (18.0, 3350, 980, 1.25, 1), (23.4, 3330, 980, 1.4, 1),
       (24.0, 4300, 1180, 1.1, 0), (30.3, 4300, 1180, 1.2, 0),
       (31.0, 3500, 2250, .9, -1), (38.9, 3500, 2230, 1.02, -1),
       (40.0, 2700, 1700, .36, 0), (45.4, 2700, 1700, .4, 0),
       (46.0, 2520, 2150, 1.0, 0), (51.2, 2520, 2250, 1.0, 0),
       (51.7, 2520, 2450, 1.0, 0), (56.2, 2520, 2550, 1.0, 0),
       (56.7, 2520, 2700, 1.0, 0), (61.6, 2520, 2750, 1.0, 0),
       (62.2, 1250, 2450, .9, -1), (70.0, 1250, 2430, 1.08, -1),
       (76.4, 2650, 3600, .7, 0), (80.0, 2650, 3550, .78, 0),
       (80.3, 2530, 3480, .82, -1), (87.2, 2670, 3460, .9, 1)]

# tags: anchor, text, t0, offset, fade_after
TAGS = [((MRS[0] + 300, MRS[1] - 330), "MARSEILLE · FRANCE", .7, (40, -70)),
        ((MRS[0] - 300, MRS[1] - 200), "QUARTIERS NORD", 2.2, (-60, 70)),
        ((MRS[0] - 150, MRS[1] - 80), "LA PEUR DE SORTIR", 10.6, (60, 80)),
        ((PAP[0] + 200, PAP[1] - 300), "PORT-AU-PRINCE · HAÏTI", 13.7, (30, -70)),
        ((PAP[0] - 150, PAP[1] + 120), "QUARTIERS SOUS CONTRÔLE DE GROUPES ARMÉS", 18.0, (-300, 110)),
        ((SAH[0] - 250, SAH[1] - 200), "MALI", 32.2, (-80, -80)),
        ((SAH[0] + 250, SAH[1] - 150), "BURKINA FASO", 33.4, (40, -80)),
        ((SAH[0], SAH[1] + 150), "TERRITOIRES HORS DE CONTRÔLE DE L'ÉTAT", 35.6, (-250, 100)),
        ((CEC[0] + 250, CEC[1] - 280), "PRISON DE TRÈS HAUTE SÉCURITÉ", 63.5, (30, -70)),
        ((CEC[0] - 100, CEC[1] + 150), "DES DIZAINES DE MILLIERS DE DÉTENUS", 67.0, (-200, 110)),
        ((NB[0] - 200, NB[1] - 250), "« A SAUVÉ SON PAYS »", 80.0, (-470, -60)),
        ((NB[0] + 200, NB[1] - 150), "« UN DANGER POUR LA DÉMOCRATIE »", 83.6, (80, -60))]
REVEAL = (40.3, 45.4)    # all place tags come back on the wide shot
LINES = [((MRS[0] + 300, MRS[1] - 330), (PAP[0] - 400, PAP[1] - 250), 13.1, .8),
         ((PAP[0] - 100, PAP[1] + 250), (SAH[0] - 50, SAH[1] - 250), 31.0, .8),
         ((SAH[0] - 350, SAH[1] + 50), (IM[0][0] + 250, IM[0][1]), 45.8, .7),
         ((IM[3][0] - 250, IM[3][1]), (CEC[0] + 300, CEC[1] + 100), 62.0, .7)]
ELLS = [((MRS[0] - 300, MRS[1] - 200), 230, 120, 2.0, .45),
        ((NOTE[0] - 30, NOTE[1] - 12), 250, 38, 7.4, .4),
        ((PAP[0] - 150, PAP[1] + 120), 260, 140, 18.3, .5)]

def wob(c, rx, ry, frac, C, seed):
    return E.wobble_ellipse(c, rx, ry, frac, C, seed)

def draw_overlays(img, t, C):
    pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(pil, "RGBA"); z = C[2]
    for c, rx, ry, t0, du in ELLS:
        if t < t0: continue
        pts = wob(c, rx, ry, E.clamp((t - t0) / du), C, t0)
        d.line([tuple(p) for p in pts], fill=E.RED + (240,), width=max(3, int(5 * z)), joint="curve")
    for A_, B_, t0, du in LINES:
        if t < t0: continue
        u = E.ease((t - t0) / du); a = E.to_screen(A_, C); b0 = E.to_screen(B_, C)
        b = (a[0] + (b0[0] - a[0]) * u, a[1] + (b0[1] - a[1]) * u + math.sin(u * math.pi) * 25 * z)
        d.line([a, b], fill=E.RED + (230,), width=max(2, int(4 * z)))
        for p in (a, b): d.ellipse([p[0] - 7, p[1] - 7, p[0] + 7, p[1] + 7], fill=E.RED + (255,))
    fm = E.font(E.MONO, 30)
    for i, (anchor, txt, t0, off) in enumerate(TAGS):
        if t < t0: continue
        life = 1 - E.ss((t - t0 - 7) / .5)
        if REVEAL[0] < t < REVEAL[1] + .5 and i < 8:
            life = max(life, E.ss((t - REVEAL[0]) / .6) * (1 - E.ss((t - REVEAL[1]) / .5)))
        if life <= 0: continue
        LA = int(235 * life)
        n = min(len(txt), int((t - t0) * 22)); s = txt[:n]
        if n < len(txt) or int(t * 2.5) % 2 == 0 and t - t0 < 3: s += "_"
        p = E.to_screen(anchor, C); q = (p[0] + off[0], p[1] + off[1])
        tw = fm.getbbox(txt + "_")[2]
        d.line([p, (q[0], q[1] + 22)], fill=E.RED + (LA,), width=2)
        d.ellipse([p[0] - 6, p[1] - 6, p[0] + 6, p[1] + 6], fill=E.RED + (LA,))
        d.rectangle([q[0] - 10, q[1] - 4, q[0] + tw + 10, q[1] + 44], fill=(14, 14, 14, LA))
        d.text((q[0], q[1] + 2), s, font=fm, fill=(235, 235, 228, LA))
    return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
E.draw_overlays = draw_overlays

SRC = [(0, "Photo : Marseille, vue aérienne"), (13.2, "Photo : familles fuyant leur quartier, Port-au-Prince"),
       (31.0, "Photo : route rurale, Afrique de l'Ouest"), (40.0, ""), (62.2, "Vidéo : transfert de détenus au CECOT, gouvernement du Salvador"),
       (70.5, ""), (76.4, "Photo : portrait officiel de Nayib Bukele")]

def bug_and_source(d, t):
    f = E.font(E.MONO, 26); s = "GRAIN DE SABLE"; w = f.getbbox(s)[2]
    d.rectangle([W - w - 70, 40, W - 40, 86], fill=(14, 14, 14, 200))
    d.rectangle([W - w - 70, 40, W - w - 62, 86], fill=E.RED + (255,))
    d.text((W - w - 52, 48), s, font=f, fill=(235, 235, 228, 230))
    src = [s for t0, s in SRC if t >= t0][-1]
    if src: d.text((40, H - 50), src, font=E.font(E.MONO, 20), fill=(210, 210, 200, 170))

def screen_overlays(img, t):
    out = img.astype(np.float32)
    # thesis: CE PRESIDENT EXISTE / NAYIB BUKELE / LE SALVADOR (70.6 - 76.6)
    if 70.4 < t < 76.9:
        a = E.ss((t - 70.4) / .4) * (1 - E.ss((t - 76.3) / .5))
        out *= 1 - .7 * a
        pil = Image.fromarray(cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(pil, "RGBA")
        al = int(255 * a); f1 = E.font(E.MONO, 48); s1 = "CE PRÉSIDENT EXISTE."
        n = min(len(s1), int(max(0, t - 70.6) * 18)); w1 = f1.getbbox(s1)[2]
        d.text(((W - w1) / 2, 330), s1[:n], font=f1, fill=(220, 220, 212, al))
        if t > 72.3:
            f2 = E.font(E.SERIF, 150); s2 = "NAYIB BUKELE"; n2 = min(len(s2), int((t - 72.3) * 14)); w2 = f2.getbbox(s2 + ".")[2]
            d.text(((W - w2) / 2, 420), s2[:n2], font=f2, fill=(242, 238, 228, al))
            if n2 == len(s2): d.text(((W - w2) / 2 + f2.getbbox(s2)[2], 420), ".", font=f2, fill=E.RED + (al,))
        if t > 75.2:
            f3 = E.font(E.MONO, 44); s3 = "LE SALVADOR"; n3 = min(len(s3), int((t - 75.2) * 18)); w3 = f3.getbbox(s3)[2]
            d.text(((W - w3) / 2, 640), s3[:n3], font=f3, fill=E.RED + (al,))
        bug_and_source(d, t)
        return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
    pil = Image.fromarray(cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(pil, "RGBA")
    bug_and_source(d, t)
    return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
E.screen_overlays = screen_overlays

def build():
    E.add(E.make_card(E.IMG["mrs"], 1150), *MRS, -3, .15)
    E.add(E.make_paper([("DOSSIER : MARSEILLE", 30), ("", 18), ("> TRAFIC DE DROGUE", 26),
                        ("> RÈGLEMENTS DE COMPTES", 26), ("> FAMILLES TOUCHÉES", 26)], 640, 380), *NOTE, 2, 6.3)
    E.add(E.make_card(E.IMG["pap"], 1150), *PAP, 3, 13.0)
    E.add(E.make_paper([("DOSSIER : PORT-AU-PRINCE", 30), ("", 18), ("> FAMILLES CONTRAINTES DE FUIR", 24),
                        ("> COMMERCES FERMÉS", 24), ("> INSTITUTIONS PARALYSÉES", 24)], 700, 380), *NOTE2, -2, 23.9)
    E.add(E.make_card(E.IMG["sahel"], 1000), *SAH, -2, 30.9)
    notes = [("IMAGINEZ…", "> LES CRIMINELS DERRIÈRE LES BARREAUX", 45.9),
             ("IMAGINEZ…", "> DES QUARTIERS OÙ L'ON MARCHE LIBREMENT", 51.6),
             ("IMAGINEZ…", "> DES BOUTIQUES SANS RACKET", 56.5),
             ("IMAGINEZ…", "> UNE PRISON GÉANTE", 61.9)]
    for (h, l, t0), pos, rot in zip(notes, IM, (-2, 1.5, -1, 2)):
        E.add(E.make_paper([(h, 28), ("", 10), (l, 24)], 760, 190), *pos, rot, t0)
    common.add_video("/home/user/HSM/projects/bukele/vid_user.mp4", 520, *CEC, -3, 62.0)
    E.add(E.make_card(E.IMG["nb"], 560), *NB, 2, 76.3)
    return E.make_stamp("X")
E.build = build

import inspect
sys.path.insert(0, "/home/user/HSM/projects/bukele")
import common
_src = E._RENDER_SRC.replace("(53.55, 69.25)", "()").replace("for st in (69.25,):", "for st in ():").replace('im = cd["img"]', 'im = cd["vid"](t) if "vid" in cd else cd["img"]')
_src = _src.replace("if t > 53.55:", "if False:").replace("if 53.55 < t < 53.75:", "if False:")
exec(_src, E.__dict__)

if __name__ == "__main__":
    a, b, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    E.render(range(a, b), out)
