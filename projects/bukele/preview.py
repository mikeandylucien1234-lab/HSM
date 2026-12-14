"""Apercu 15 s - Bukele documentaire (style Kaz Documentary, board engine)."""
import sys, math, numpy as np, cv2
sys.path.insert(0, "/home/user/HSM/video-studio-plugin/skills/kaz-documentary/scripts")
import board_engine as E
from PIL import Image, ImageDraw

A = "/home/user/HSM/projects/bukele/assets/"
E.IMG = dict(mrs=A + "marseille.jpg", pap=A + "port_au_prince.jpg")
E.DUR = 15.0

def build_bg():
    bg = np.zeros((E.WH, E.WW, 3), np.float32) + np.array([42, 40, 22], np.float32)
    n = cv2.resize(E.rng.random((E.WH // 40, E.WW // 40)).astype(np.float32), (E.WW, E.WH), interpolation=cv2.INTER_CUBIC)
    bg += (n[..., None] - .5) * 14
    for g in range(0, E.WW, 250): bg[:, g:g + 2] += 6
    for g in range(0, E.WH, 250): bg[g:g + 2, :] += 6
    return np.clip(bg, 0, 255).astype(np.uint8)
E.build_bg = build_bg

MRS, NOTE, PAP = (1200, 1000), (2150, 1150), (3400, 900)
E.K = [(0, 1200, 1000, .78, -1), (5.9, 1200, 960, .98, -1),
       (6.5, 2080, 1120, 1.05, 0), (9.3, 2090, 1120, 1.15, 0),
       (9.8, 980, 820, 1.45, -1.5), (12.6, 960, 800, 1.7, -1.5),
       (13.3, 3400, 900, .85, 1), (15.0, 3400, 880, .95, 1)]
E.TAGS = [((MRS[0] + 300, MRS[1] - 330), "MARSEILLE · FRANCE", .7, (40, -70)),
          ((MRS[0] - 300, MRS[1] - 200), "QUARTIERS NORD", 2.2, (-60, 70)),
          ((MRS[0] - 150, MRS[1] - 80), "LA PEUR DE SORTIR", 10.6, (60, 80)),
          ((PAP[0] + 200, PAP[1] - 300), "PORT-AU-PRINCE · HAÏTI", 13.7, (30, -70))]
E.LINES = [((MRS[0] + 300, MRS[1] - 330), (PAP[0] - 400, PAP[1] - 250), 13.1, .8, "string")]
E.ELLS = [((MRS[0] - 300, MRS[1] - 200), 230, 120, 2.0, .45),
          ((NOTE[0] - 30, NOTE[1] - 12), 250, 38, 7.4, .4)]
E.ROUTE = []

def screen_overlays(img, t):
    pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(pil, "RGBA")
    # habillage chaine
    f = E.font(E.MONO, 26); s = "GRAIN DE SABLE"; w = f.getbbox(s)[2]
    d.rectangle([W - w - 70, 40, W - 40, 86], fill=(14, 14, 14, 200))
    d.rectangle([W - w - 70, 40, W - w - 62, 86], fill=E.RED + (255,))
    d.text((W - w - 52, 48), s, font=f, fill=(235, 235, 228, 230))
    # source
    fs = E.font(E.MONO, 20)
    src = "Photo : Marseille, vue aérienne" if t < 13.2 else "Photo : Port-au-Prince, vue aérienne"
    d.text((40, H - 50), src, font=fs, fill=(210, 210, 200, 170))
    return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
W, H = E.W, E.H
E.screen_overlays = screen_overlays

def build():
    E.add(E.make_card(E.IMG["mrs"], 1150), *MRS, -3, .15)
    E.add(E.make_paper([("DOSSIER : MARSEILLE", 30), ("", 18), ("> TRAFIC DE DROGUE", 26),
                        ("> RÈGLEMENTS DE COMPTES", 26), ("> FAMILLES TOUCHÉES", 26)], 640, 380), *NOTE, 2, 6.3)
    E.add(E.make_card(E.IMG["pap"], 1150), *PAP, 3, 13.0)
    return E.make_stamp("X")
E.build = build

if __name__ == "__main__":
    a, b, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    E.render(range(a, b), out)
