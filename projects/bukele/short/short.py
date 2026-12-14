"""Short vertical 9:16 (1080x1920) - teaser du documentaire Bukele, style Kaz Documentary.
Usage: python3 short.py FRAME_A FRAME_B OUT.mp4"""
import sys, json, math, re, subprocess, glob, tempfile
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = "/home/user/HSM/projects/bukele/short/"; A = "/home/user/HSM/projects/bukele/assets/"
W, H, FPS = 1080, 1920, 30
DUR = 63.3
MONO = "/usr/share/fonts/truetype/freefont/FreeMonoBold.ttf"
SERIF = "/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf"
SANS = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
RED = (208, 49, 45); CREAM = (242, 238, 228)
_fc = {}
def font(p, s):
    k = (p, int(s))
    if k not in _fc: _fc[k] = ImageFont.truetype(p, int(s))
    return _fc[k]
def clamp(x, a=0, b=1): return max(a, min(b, x))
def ss(x): x = clamp(x); return x * x * (3 - 2 * x)
def ease(x): x = clamp(x); return 4*x*x*x if x < .5 else 1 - (-2*x+2)**3/2
def backout(x, s=1.7): x = clamp(x) - 1; return 1 + (s+1)*x**3 + s*x**2

AL = json.load(open(D + "align.json"))
def T(prefix, after=0.0):
    for o in AL:
        if o["start"] >= after - .01 and o["phrase"].startswith(prefix): return o["start"]
    raise KeyError(prefix)
def syl(w): return max(1, len(re.findall(r"[aeiouyàâäéèêëîïôöûùüœ]+", w.lower())))
def TW(prefix, word, after=0.0):
    for o in AL:
        if o["start"] >= after - .01 and o["phrase"].startswith(prefix):
            ws = o["phrase"].split(); tot = sum(syl(w) for w in ws); acc = 0
            for w in ws:
                if w.strip("«»,.:;?!…").startswith(word): return o["start"] + (o["end"] - o["start"]) * acc / tot
                acc += syl(w)
    raise KeyError(word)

# ---------- key times ----------
t_hai, t_mal, t_bur, t_fra, t_par = 0.0, 1.59, 2.75, 4.32, 5.58
t_mais = T("Mais un petit"); t_rad = TW("Mais un petit", "radicale"); t_prix = T("Et elle a marché")
t_2015 = T("En 2015"); t_meur = T("le Salvador était")
t_pro1 = T("Je vous raconte"); t_gang = T("Les gangs contrôlaient"); t_hom = T("Puis un homme"); t_nb = T("Nayib Bukele.")
t_jam = T("Et il fait ce"); t_80 = T("Plus de 80"); t_40 = T("Une prison géante"); t_98 = T("Des homicides en chute")
t_aut = T("Mais derrière"); t_pro2 = T("Celle que je raconte"); t_mod = T("Ce modèle pourrait"); t_moh = TW("Ce modèle pourrait", "Haïti")
t_moa = TW("Ce modèle pourrait", "Afrique"); t_mof = TW("Ce modèle pourrait", "France")
t_rep = T("La réponse va"); t_pro3 = T("Allez voir"); t_like = T("Like si"); t_sur = T("Et surtout"); t_abo = T("abonne-toi"); t_his = T("parce que certaines")
t_end = AL[-1]["end"]

# ---------- map ----------
import geopandas as gpd, warnings
warnings.filterwarnings("ignore")
WORLD = gpd.read_file(gpd.datasets.get_path("naturalearth_lowres"))
PX, LON0, LAT0 = 20, -115.0, 62.0
MW, MH = int(150 * PX), int(68 * PX)
def mp(lon, lat): return ((lon - LON0) * PX, (LAT0 - lat) * PX)
def polys(name):
    g = WORLD[WORLD.name == name].geometry.iloc[0]
    gs = g.geoms if g.geom_type == "MultiPolygon" else [g]
    return [np.array([mp(x, y) for x, y in p.exterior.coords], np.int32) for p in gs if name != "France" or p.centroid.x > -10]
rng = np.random.default_rng(3)
MAP = np.zeros((MH, MW, 3), np.float32) + np.array([30, 34, 24], np.float32)
n = cv2.resize(rng.random((MH // 30, MW // 30)).astype(np.float32), (MW, MH), interpolation=cv2.INTER_CUBIC)
MAP += (n[..., None] - .5) * 16
for g in WORLD.geometry:
    gs = g.geoms if g.geom_type == "MultiPolygon" else [g]
    for p in gs:
        pts = np.array([mp(x, y) for x, y in p.exterior.coords], np.int32)
        cv2.fillPoly(MAP, [pts], (52, 72, 58)); cv2.polylines(MAP, [pts], True, (98, 132, 112), 2, cv2.LINE_AA)
MASKS = {}
for nm in ("Haiti", "Mali", "Burkina Faso", "France", "El Salvador"):
    m = np.zeros((MH, MW), np.uint8); cv2.fillPoly(m, polys(nm), 255); MASKS[nm] = m
CENT = {"Haiti": (-72.5, 19.0), "Mali": (-2.0, 17.5), "Burkina Faso": (-1.6, 12.3), "France": (2.5, 46.6), "El Salvador": (-88.9, 13.8)}
YC = 760  # vertical center of the content area

def cam(t):
    # (lon, lat, zoom)
    K = [(0, -33, 30, .55), (t_par, -33, 30, .57), (t_mais + .2, -80, 18, 1.0), (t_2015 - .3, -88.9, 13.8, 2.6),
         (t_2015, -88.9, 13.8, 2.6), (t_mod - .4, -88.9, 13.8, 2.6), (t_mod + .3, -33, 30, .55), (DUR, -33, 30, .58)]
    for (a, x0, y0, z0), (b, x1, y1, z1) in zip(K, K[1:]):
        if a <= t <= b:
            u = ease((t - a) / max(b - a, 1e-3)) if b - a < 4 else (t - a) / (b - a)
            if b - a >= 4: return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, z0 + (z1 - z0) * u
            return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, z0 + (z1 - z0) * u
    return K[-1][1:]
def map_M(t):
    lon, lat, z = cam(t); cx, cy = mp(lon, lat)
    return np.float32([[z, 0, W / 2 - z * cx], [0, z, YC - z * cy]])
def to_scr(lon, lat, t):
    M = map_M(t); x, y = mp(lon, lat); return M[0, 0] * x + M[0, 2], M[1, 1] * y + M[1, 2]

FILLS = [("Haiti", t_hai, t_mais + .5), ("Mali", t_mal, t_mais + .5), ("Burkina Faso", t_bur, t_mais + .5), ("France", t_fra, t_mais + .5),
         ("El Salvador", t_mais + .6, t_mod), ("Haiti", t_moh, 99), ("Mali", t_moa, 99), ("Burkina Faso", t_moa + .2, 99), ("France", t_mof, 99)]

def background(t):
    M = map_M(t)
    fr = cv2.warpAffine(MAP, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(30, 34, 24))
    for nm, a, b in FILLS:
        if a <= t < b:
            al = ss((t - a) / .35) * (1 - ss((t - b + .3) / .3)) * .9
            m = cv2.warpAffine(MASKS[nm], M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32)[..., None] / 255 * al
            col = [215, 120, 30] if nm == "Burkina Faso" else [45, 49, 208]
            fr = fr * (1 - m) + np.array(col, np.float32) * m
            if nm in ("Mali", "Burkina Faso"):
                mk = (m[..., 0] > .45 * al).astype(np.uint8)
                cs, _ = cv2.findContours(mk, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
                ov = fr.copy(); cv2.drawContours(ov, cs, -1, (40, 40, 235), 6, cv2.LINE_AA)
                fr = fr * (1 - al) + ov * al
    return fr

# ---------- cards ----------
def make_card(path, w, border=12, blur=0, crop=None):
    im = Image.open(path).convert("RGB")
    if crop: im = im.crop(crop)
    h = int(im.height * w / im.width); im = im.resize((w, h), Image.LANCZOS)
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    pad = 40; c = Image.new("RGBA", (w + 2*border + 2*pad, h + 2*border + 2*pad), (0, 0, 0, 0))
    sh = Image.new("L", c.size, 0); ImageDraw.Draw(sh).rectangle([pad, pad + 14, pad + w + 2*border, pad + h + 2*border + 14], fill=150)
    c.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
    paper = Image.new("RGBA", (w + 2*border, h + 2*border), (234, 227, 210, 255)); paper.paste(im, (border, border))
    c.alpha_composite(paper, (pad, pad)); return c
CARD = {k: make_card(A + f, w) for k, (f, w) in dict(
    bar=("haiti_barricade.jpg", 380), sol=("sahel_soldats.jpg", 380), mrs=("marseille_cite.jpg", 380),
    tat=("tatouages_gang.jpg", 900), bur=("burkina_ville.jpg", 380), gra=("graffiti_gang.jpg", 860), nb=("bukele_campagne_2019.jpg", 860),
    man=("manifestation_familles.jpg", 860)).items()}
THUMB = make_card(D + "thumb.png", 900); THUMB_B = make_card(D + "thumb.png", 900, blur=14)
# CECOT clip (no text: first 1.5 s), ping-pong
_tmp = tempfile.mkdtemp()
subprocess.run(["ffmpeg", "-v", "error", "-t", "1.5", "-i", "/home/user/HSM/projects/bukele/vid_user.mp4", "-vf", "fps=15", f"{_tmp}/f%03d.jpg"], check=True)
_fr = sorted(glob.glob(f"{_tmp}/f*.jpg"))
VIDBG = [Image.eval(Image.open(f).convert("RGB").resize((W, H)).filter(ImageFilter.GaussianBlur(10)), lambda v: int(v * .32)) for f in _fr]; VIDBG = VIDBG + VIDBG[-2:0:-1]

def paste_card(pil, card, cx, cy, rot, t, t0, t1=99, scale=1.0):
    if t < t0 or t > t1 + .3: return
    u = (t - t0) / .4; a = ss(u * 1.6) * (1 - ss((t - t1) / .3))
    sc = scale * (1.15 - .15 * backout(u))
    im = card.rotate(rot, resample=Image.BICUBIC, expand=True)
    if abs(sc - 1) > .002: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
    if a < 1: al = im.getchannel("A").point(lambda v: int(v * a)); im.putalpha(al)
    pil.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2 - 40 * (1 - ease(u)))))

def tag(d, anchor, text, t, t0, off, fs=34):
    if t < t0: return
    f = font(MONO, fs); n = min(len(text), int((t - t0) * 30)); s = text[:n] + ("_" if n < len(text) else "")
    x, y = anchor[0] + off[0], anchor[1] + off[1]; w = f.getbbox(text + "_")[2]
    x = clamp(x, 30, W - w - 50)
    d.line([anchor, (x + 10, y + fs // 2)], fill=RED + (255,), width=3); d.ellipse([anchor[0] - 7, anchor[1] - 7, anchor[0] + 7, anchor[1] + 7], fill=RED + (255,))
    d.rectangle([x - 12, y - 8, x + w + 12, y + fs + 10], fill=(14, 14, 14, 235)); d.text((x, y), s, font=f, fill=(240, 236, 226, 255))

def centered(d, y, s, f, fill, stroke=0):
    w = f.getbbox(s)[2]; d.text(((W - w) / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0, fill[3] if len(fill) > 3 else 255))

def stamp(pil, text, t, t0, cx, cy, rot=-10, fs=96):
    if t < t0: return
    f = font(SERIF, fs); w = f.getbbox(text)[2]; h = fs + 40
    im = Image.new("RGBA", (w + 80, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([10, 10, w + 70, h + 30], outline=RED + (255,), width=8); d.text((40, 22), text, font=f, fill=RED + (255,))
    u = (t - t0) / .22; sc = 1.8 - .8 * backout(u, 2.2)
    im = im.rotate(rot, resample=Image.BICUBIC, expand=True); im = im.resize((int(im.width * sc), int(im.height * sc)))
    pil.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

# ---------- captions (word by word) ----------
WORDS = []
for o in AL:
    ws = o["phrase"].split(); tot = sum(syl(w) for w in ws); acc = 0
    for w in ws:
        WORDS.append((o["start"] + (o["end"] - o["start"]) * acc / tot, w, o["line"], o["start"], o["end"])); acc += syl(w)
def captions(d, t):
    cur = [k for k, w in enumerate(WORDS) if w[0] <= t]
    if not cur: return
    k = cur[-1]; ph_s, ph_e = WORDS[k][3], WORDS[k][4]
    if t > ph_e + .35: return
    grp = [w for w in WORDS if w[3] == ph_s]
    f = font(SANS, 66); lines, line = [], []
    for w in grp:
        test = " ".join(x[1] for x in line + [w])
        if f.getbbox(test)[2] > 940 and line: lines.append(line); line = [w]
        else: line.append(w)
    lines.append(line)
    y = 1290 - 42 * (len(lines) - 1)
    for ln in lines:
        tw = f.getbbox(" ".join(x[1] for x in ln))[2]; x = (W - tw) / 2
        for w in ln:
            s = w[1] + " "; active = w[0] <= t
            col = (255, 214, 64, 255) if (active and w is WORDS[k]) else ((255, 255, 255, 255) if active else (255, 255, 255, 110))
            d.text((x, y), w[1], font=f, fill=col, stroke_width=6, stroke_fill=(0, 0, 0, 255))
            x += f.getbbox(s)[2]
        y += 84

SRC = [(0, "Photos : Port-au-Prince · Sahel · Burkina Faso · Marseille"), (t_mais, "Carte : Natural Earth (domaine public)"),
       (t_2015, "Source : chiffres officiels, gouvernement du Salvador"), (t_pro1, ""),
       (t_gang, "Photo : graffiti de gang au Salvador"), (t_hom, "Photo : Nayib Bukele, soirée électorale, 2019"),
       (t_80, "Chiffres : CRS · gouvernement du Salvador · vidéo : gouvernement du Salvador"),
       (t_aut, "Photo : proches de détenus (MOVIR), San Salvador"), (t_mod, "Carte : Natural Earth (domaine public)"), (t_rep, "")]
def chrome(d, t):
    f = font(MONO, 30); s = "GRAIN DE SABLE"; w = f.getbbox(s)[2]
    d.rectangle([W - w - 80, 150, W - 40, 202], fill=(14, 14, 14, 210)); d.rectangle([W - w - 80, 150, W - w - 70, 202], fill=RED + (255,))
    d.text((W - w - 55, 160), s, font=f, fill=(235, 232, 222, 255))
    src = [s for t0, s in SRC if t >= t0][-1]
    if src: d.text((40, 1630), src, font=font(MONO, 22), fill=(215, 211, 200, 230))
    if t > t_pro1:   # persistent banner
        a = ss((t - t_pro1) / .4); pulse = 1 + .03 * math.sin(t * 5)
        bw, bh = 820 * pulse, 84 * pulse; x0, y0 = (W - bw) / 2, 1500 - (bh - 84) / 2
        d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=18, fill=RED + (int(240 * a),))
        fb = font(SANS, 42); s = "VIDÉO COMPLÈTE SUR LA CHAÎNE"; tw = fb.getbbox(s)[2]
        tx = (W - tw) / 2 + 30; d.polygon([(tx - 60, y0 + bh / 2 - 18), (tx - 60, y0 + bh / 2 + 18), (tx - 28, y0 + bh / 2)], fill=(255, 255, 255, int(255 * a)))
        d.text((tx, y0 + bh / 2 - 26), s, font=fb, fill=(255, 255, 255, int(255 * a)))

def promo(pil, t, t0, t1, locked=False, y=700):
    if not (t0 - .05 < t < t1 + .35): return
    a = ss((t - t0) / .35) * (1 - ss((t - t1) / .3)); u = backout((t - t0) / .45)
    card = THUMB_B if locked else THUMB
    im = card.copy()
    if a < 1: im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    sc = .92 + .08 * u; im = im.resize((int(im.width * sc), int(im.height * sc)))
    cx, cy = W / 2, y; pil.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
    d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
    if locked:   # padlock
        d.rounded_rectangle([cx - 70, cy - 20, cx + 70, cy + 90], radius=14, fill=(240, 236, 226, al))
        d.arc([cx - 50, cy - 100, cx + 50, cy + 10], 180, 360, fill=(240, 236, 226, al), width=20)
        d.line([(cx - 50, cy - 45), (cx - 50, cy - 18)], fill=(240, 236, 226, al), width=20); d.line([(cx + 50, cy - 45), (cx + 50, cy - 18)], fill=(240, 236, 226, al), width=20)
        d.ellipse([cx - 14, cy + 15, cx + 14, cy + 43], fill=(20, 20, 20, al)); d.rectangle([cx - 6, cy + 35, cx + 6, cy + 70], fill=(20, 20, 20, al))
    else:        # play button + duration
        pc = cy + 160; d.ellipse([cx - 55, pc - 55, cx + 55, pc + 55], fill=RED + (int(230 * a),)); d.polygon([(cx - 18, pc - 30), (cx - 18, pc + 30), (cx + 32, pc)], fill=(255, 255, 255, al))
        d.rectangle([cx + 330, cy + 190, cx + 430, cy + 232], fill=(10, 10, 10, int(220 * a))); d.text((cx + 342, cy + 196), "16:28", font=font(SANS, 30), fill=(255, 255, 255, al))
    lab = "LA RÉPONSE EST ICI" if locked else "DOCUMENTAIRE COMPLET · 16 MIN"
    f = font(SANS, 46); w = f.getbbox(lab)[2]
    d.rectangle([(W - w) / 2 - 20, cy - 330, (W + w) / 2 + 20, cy - 262], fill=(14, 14, 14, int(230 * a)))
    d.text(((W - w) / 2, cy - 322), lab, font=f, fill=(255, 214, 64, al) if locked else (255, 255, 255, al))
    # bouncing arrow toward the banner
    by = cy + 300 + 18 * abs(math.sin(t * 6))
    d.polygon([(cx - 50, by), (cx + 50, by), (cx, by + 60)], fill=RED + (al,)); d.rectangle([cx - 16, by - 60, cx + 16, by], fill=RED + (al,))

def dim(pil, k):
    if k <= 0: return pil
    ov = Image.new("RGBA", pil.size, (0, 0, 0, int(255 * k))); pil.alpha_composite(ov); return pil

def frame(t):
    bg = background(t)
    pil = Image.fromarray(cv2.cvtColor(np.clip(bg, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB)).convert("RGBA")
    d = ImageDraw.Draw(pil, "RGBA")
    # S1 countries
    if t < t_mais + .6:
        out = ss((t - t_mais - .1) / .4)
        for nm, t0, card, (px, py) in (("Haiti", t_hai, "bar", (260, 400)), ("Mali", t_mal, "sol", (280, 1130)), ("Burkina Faso", t_bur, "bur", (800, 1150)), ("France", t_fra, "mrs", (800, 330))):
            if t >= t0 + .1 and t < t_mais + .3:
                q = to_scr(*CENT[nm], t); u = ease((t - t0 - .1) / .4)
                ImageDraw.Draw(pil, "RGBA").line([(px, py), (px + (q[0] - px) * u, py + (q[1] - py) * u)], fill=RED + (230,), width=4)
            if t >= t0: paste_card(pil, CARD[card], px, py, (-4 if px < 500 else 4), t, t0 + .1, t_mais)
        d = ImageDraw.Draw(pil, "RGBA")
        for nm, t0, lab, off in (("Haiti", t_hai, "HAÏTI", (-60, -110)), ("Mali", t_mal, "MALI", (-200, -110)), ("Burkina Faso", t_bur, "BURKINA FASO", (-420, -20)), ("France", t_fra, "FRANCE", (-280, 0))):
            if t >= t0 and t < t_mais: tag(d, to_scr(*CENT[nm], t), lab, t, t0, off)
        if t_par < t < t_mais: centered(d, 260, "GANGS · GROUPES ARMÉS", font(SANS, 70), RED + (int(255 * ss((t - t_par) / .3)),), 5)
    # S2 salvador + question
    if t_mais + .4 < t < t_2015:
        p = to_scr(*CENT["El Salvador"], t)
        if t > t_mais + 1.0: tag(d, p, "UN PETIT PAYS", t, t_mais + 1.0, (-330, -190))
        if t > t_rad: centered(d, 300, "UNE MÉTHODE RADICALE", font(SANS, 74), (255, 255, 255, 255), 6)
        if t > t_prix: centered(d, 400, "… À UN PRIX", font(SANS, 74), RED + (255,), 6)
        if t > t_mais + 2.0: centered(d, 950, "?", font(SERIF, 260), RED + (int(255 * ss((t - t_mais - 2) / .3)),), 6)
    # S3 2015 counter
    if t_2015 - .1 < t < t_pro1 + .3:
        a = ss((t - t_2015 + .1) / .3) * (1 - ss((t - t_pro1) / .3))
        pil = dim(pil, .75 * a); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        paste_card(pil, CARD["tat"], W / 2, 900, -2, t, t_2015, t_pro1)
        d = ImageDraw.Draw(pil, "RGBA")
        centered(d, 260, "SALVADOR · 2015", font(MONO, 50), (235, 232, 222, al))
        v = int(106 * ease((t - t_2015) / 1.2)); centered(d, 330, f"{v}", font(SERIF, 230), RED + (al,), 6)
        centered(d, 575, "HOMICIDES POUR 100 000 HAB.", font(MONO, 40), (235, 232, 222, al))
        if t > t_meur + 1.0: centered(d, 1180, "LE PLUS MEURTRIER DU MONDE", font(SANS, 58), (255, 255, 255, al), 6)
    # S4 promo 1
    if t_pro1 - .1 < t < t_gang + .3:
        a = ss((t - t_pro1 + .1) / .3) * (1 - ss((t - t_gang) / .3)); pil = dim(pil, .8 * a)
        promo(pil, t, t_pro1, t_gang)
        d = ImageDraw.Draw(pil, "RGBA")
    # S5 gangs -> bukele
    if t_gang - .1 < t < t_80 + .3:
        a = ss((t - t_gang + .1) / .3) * (1 - ss((t - t_80) / .3)); pil = dim(pil, .6 * a)
        paste_card(pil, CARD["gra"], W / 2 + 20, 650, 2, t, t_gang, t_hom + .2)
        paste_card(pil, CARD["nb"], W / 2 - 10, 720, -2, t, t_hom + .1, t_80)
        d = ImageDraw.Draw(pil, "RGBA")
        if t < t_hom + .3: tag(d, (W / 2 - 100, 560), "QUARTIERS CONTRÔLÉS", t, t_gang + .6, (-220, -330))
        else:
            tag(d, (W / 2 + 60, 560), "NAYIB BUKELE", t, t_nb, (-260, -330))
            tag(d, (W / 2 + 60, 900), "PRÉSIDENT · 2019", t, t_nb + .6, (-40, 170))
        if t > t_jam + .8: stamp(pil, "DU JAMAIS VU", t, t_jam + .8, W / 2, 1000, -8, 90)
        d = ImageDraw.Draw(pil, "RGBA")
    # S6 statistics : one animated infographic per figure, CECOT clip blurred behind
    if t_80 - .1 < t < t_aut + .3:
        a = ss((t - t_80 + .1) / .3) * (1 - ss((t - t_aut) / .3)); al = int(255 * a)
        bgv = VIDBG[int((t - t_80) * 15) % len(VIDBG)]
        pil = Image.blend(pil.convert("RGB"), bgv, a).convert("RGBA"); d = ImageDraw.Draw(pil, "RGBA")
        fN, fL = font(SERIF, 170), font(MONO, 40)
        if t < t_40:        # 80 000 arrests: people grid filling
            u = ease((t - t_80) / 1.6); v = int(80000 * u)
            centered(d, 250, f"{v:,}".replace(",", " ") + " +", fN, RED + (al,), 6)
            centered(d, 450, "ARRESTATIONS DEPUIS 2022", fL, (240, 236, 226, al))
            cols, rows = 10, 8; n_on = int(cols * rows * u)
            for k in range(cols * rows):
                cx, cy = 165 + (k % cols) * 83, 580 + (k // cols) * 70
                c = RED + (al,) if k < n_on else (90, 90, 86, int(al * .6))
                d.ellipse([cx - 11, cy - 26, cx + 11, cy - 4], fill=c); d.rounded_rectangle([cx - 18, cy, cx + 18, cy + 36], radius=9, fill=c)
            d.text((165, 1155), "1 SILHOUETTE = 1 000 PERSONNES", font=font(MONO, 26), fill=(200, 196, 186, al))
        elif t < t_98:      # 40 000 places: prison gate closing
            u = ease((t - t_40) / 1.3); v = int(40000 * u)
            centered(d, 250, f"{v:,}".replace(",", " "), fN, (245, 241, 230, al), 6)
            centered(d, 450, "PLACES AU CECOT", fL, (240, 236, 226, al))
            centered(d, 505, "UNE DES PLUS GRANDES PRISONS AU MONDE", font(MONO, 30), RED + (al,))
            g = ease((t - t_40 - .3) / 1.0); x0, x1, y0, y1 = 160, 920, 600, 1150
            d.rectangle([x0, y0, x1, y1], outline=(200, 196, 186, al), width=8)
            yb = y0 + (y1 - y0) * g
            for k in range(11):
                x = x0 + 30 + k * (x1 - x0 - 60) / 10; d.line([(x, y0), (x, yb)], fill=(170, 168, 160, al), width=14)
            d.line([(x0, yb), (x1, yb)], fill=(170, 168, 160, al), width=16); d.line([(x0, y0 + 40), (x1, y0 + 40)], fill=(170, 168, 160, al), width=12)
        else:               # -98 % homicides: bar chart dropping
            u = ease((t - t_98) / 1.4)
            centered(d, 250, f"-{int(98 * u)} %", fN, RED + (al,), 6)
            centered(d, 450, "D'HOMICIDES", fL, (240, 236, 226, al))
            base, top = 1130, 600; hmax = base - top
            h1 = hmax; h2 = hmax * (1 - u * (1 - 1.3 / 106))
            d.rectangle([230, base - h1, 450, base], fill=(150, 146, 138, al)); d.rectangle([630, base - h2, 850, base], fill=RED + (al,))
            d.line([(180, base), (900, base)], fill=(220, 216, 206, al), width=4)
            for x, yr, val, hh in ((340, "2015", "106", h1), (740, "2025", f"{106 - (106 - 1.3) * u:.1f}".replace(".", ","), h2)):
                fv = font(SERIF, 64); w = fv.getbbox(val)[2]; d.text((x - w / 2, base - hh - 80), val, font=fv, fill=(245, 241, 230, al))
                fy = font(MONO, 38); w = fy.getbbox(yr)[2]; d.text((x - w / 2, base + 20), yr, font=fy, fill=(220, 216, 206, al))
            if u > .3:
                ax = ease((u - .3) / .7); ex, ey = 465 + 140 * ax, 620 + 400 * ax
                d.line([(465, 620), (ex, ey)], fill=RED + (al,), width=10)
                if ax > .95: d.polygon([(ex - 25, ey - 30), (ex + 25, ey - 15), (ex + 5, ey + 25)], fill=RED + (al,))
            centered(d, 505, "POUR 100 000 HABITANTS · 2015 → 2025", font(MONO, 30), RED + (al,))
    # S7 autre côté + promo 2
    if t_aut - .1 < t < t_mod + .3:
        a = ss((t - t_aut + .1) / .3) * (1 - ss((t - t_mod) / .3)); pil = dim(pil, .82 * a)
        if t < t_pro2 + .2:
            paste_card(pil, CARD["man"], W / 2, 780, -2, t, t_aut + .2, t_pro2)
            stamp(pil, "L'AUTRE CÔTÉ", t, t_aut + 1.3, W / 2, 420, -9, 100)
        promo(pil, t, t_pro2, t_mod)
        d = ImageDraw.Draw(pil, "RGBA")
    # S8 et chez vous ?
    if t_mod < t < t_rep + .3:
        a = ss((t - t_mod - .3) / .4) * (1 - ss((t - t_rep) / .3)); al = int(255 * a)
        for nm, t0, lab, off in (("Haiti", t_moh, "HAÏTI", (-160, 40)), ("Mali", t_moa, "AFRIQUE", (-150, -70)), ("France", t_mof, "FRANCE", (-230, 10))):
            if t >= t0: tag(d, to_scr(*CENT[nm], t), lab, t, t0, off)
        centered(d, 300, "ET CHEZ VOUS ?", font(SANS, 96), (255, 255, 255, al), 7)
    # S9 locked answer
    if t_rep - .1 < t < t_like + .3:
        a = ss((t - t_rep + .1) / .3) * (1 - ss((t - t_like) / .3)); pil = dim(pil, .85 * a)
        promo(pil, t, t_rep, t_like, locked=True)
        d = ImageDraw.Draw(pil, "RGBA")
    # S10 like + subscribe
    if t > t_like - .1:
        a = ss((t - t_like + .1) / .3); fade = 1 - ss((t - (DUR - 1.0)) / .9)
        pil = dim(pil, .9 * a); d = ImageDraw.Draw(pil, "RGBA"); al = int(255 * a)
        # like button
        lu = backout((t - t_like) / .5); liked = t > t_like + 1.2
        cx, cy = W / 2, 520 if t > t_sur else 700; s = 1.0 + (.15 * math.sin((t - t_like - 1.2) * 12) * max(0, 1 - (t - t_like - 1.2) / .6) if liked else 0)
        col = (255, 255, 255) if liked else (235, 232, 222)
        bw, bh = 420 * lu * s, 150 * lu * s
        d.rounded_rectangle([cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2], radius=75, fill=((60, 60, 60) if not liked else (40, 40, 40)) + (al,))
        if lu > .3:  # thumb icon
            ix, iy, k = cx - 110 * s, cy, s
            fill = (255, 255, 255, al) if liked else (200, 200, 200, al)
            d.rectangle([ix - 40 * k, iy - 10 * k, ix - 18 * k, iy + 45 * k], fill=fill)
            d.rounded_rectangle([ix - 12 * k, iy - 18 * k, ix + 45 * k, iy + 45 * k], radius=10, fill=fill)
            d.polygon([(ix - 10 * k, iy - 16 * k), (ix + 8 * k, iy - 55 * k), (ix + 22 * k, iy - 50 * k), (ix + 18 * k, iy - 16 * k)], fill=fill)
            d.text((cx - 40 * s, cy - 32 * s), "LIKE", font=font(SANS, int(58 * s)), fill=col + (al,))
        # subscribe
        if t > t_sur - .1:
            b = ss((t - t_sur + .1) / .3); ab = int(al * b)
            fs = font(SERIF, 100); s2 = "GRAIN DE SABLE"; w = fs.getbbox(s2)[2]; x = (W - w) / 2
            d.rectangle([x - 40, 820, x - 26, 930], fill=RED + (ab,)); d.text((x, 815), s2, font=fs, fill=CREAM + (ab,))
            clicked = t > t_abo + .6
            bw2, bh2 = 560, 130; cx2, cy2 = W / 2 - 40, 1060
            pl = 1 + (.04 * math.sin(t * 7) if not clicked else 0)
            d.rounded_rectangle([cx2 - bw2 / 2 * pl, cy2 - bh2 / 2 * pl, cx2 + bw2 / 2 * pl, cy2 + bh2 / 2 * pl], radius=22, fill=((90, 90, 86) if clicked else RED) + (ab,))
            st = "ABONNÉ" if clicked else "S'ABONNER"; fb = font(SANS, 64); w = fb.getbbox(st)[2]
            d.text((cx2 - w / 2, cy2 - 40), st, font=fb, fill=(255, 255, 255, ab))
            bx, by = cx2 + bw2 / 2 + 70, cy2 - 45
            ring = math.sin((t - t_abo - .8) * 25) * 12 * max(0, 1 - (t - t_abo - .8) / 1.2) if t > t_abo + .8 else 0
            d.pieslice([bx - 42 + ring, by, bx + 42 + ring, by + 94], 180, 360, fill=CREAM + (ab,))
            d.rectangle([bx - 42 + ring, by + 47, bx + 42 + ring, by + 84], fill=CREAM + (ab,))
            d.ellipse([bx - 11 + ring, by + 84, bx + 11 + ring, by + 106], fill=CREAM + (ab,))
            if t > t_abo - .8:
                v = ease((t - t_abo + .8) / .9); px, py = 900 + (cx2 + 30 - 900) * v, 1500 + (cy2 + 10 - 1500) * v
                d.polygon([(px, py), (px, py + 62), (px + 16, py + 47), (px + 30, py + 75), (px + 41, py + 70), (px + 27, py + 43), (px + 48, py + 43)], fill=(255, 255, 255, ab), outline=(0, 0, 0, ab))
        # cursor on like
        if t_like + .2 < t < t_sur:
            v = ease((t - t_like - .2) / .8); px, py = 900 + (cx - 100 - 900) * v, 1300 + (cy + 10 - 1300) * v
            d.polygon([(px, py), (px, py + 62), (px + 16, py + 47), (px + 30, py + 75), (px + 41, py + 70), (px + 27, py + 43), (px + 48, py + 43)], fill=(255, 255, 255, al), outline=(0, 0, 0, al))
    d = ImageDraw.Draw(pil, "RGBA")
    chrome(d, t); captions(d, t)
    arr = cv2.cvtColor(np.array(pil.convert("RGB")), cv2.COLOR_RGB2BGR).astype(np.float32)
    if t > t_like - .1: arr *= 1 - ss((t - (DUR - 1.0)) / .9)
    return arr

def render(frames, out):
    yy, xx = np.ogrid[:H, :W]; vig = (1 - .4 * np.clip(((xx - W/2)/(W*.7))**2 + ((yy - H/2)/(H*.7))**2, 0, 1))[..., None].astype(np.float32)
    grains = [rng.normal(0, 6, (H, W, 1)).astype(np.float32) for _ in range(5)]
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for fi in frames:
        t = fi / FPS; f = frame(t) * vig + grains[fi % 5]
        ff.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait()

if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ts = [float(x) for x in sys.argv[3:]]; render([int(t * FPS) for t in ts], "/tmp/claude-0/s/034810106738/scratchpad/_sh.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/claude-0/s/034810106738/scratchpad/_sh.mp4", "-vf", "scale=360:-1,tile=6x%d" % ((len(ts) + 5) // 6), "-frames:v", "1", sys.argv[2]], check=True)
    else:
        render(range(int(sys.argv[1]), int(sys.argv[2])), sys.argv[3])
