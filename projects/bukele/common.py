"""Shared helpers for the Bukele documentary parts (Kaz Documentary board engine)."""
import sys, math, inspect, numpy as np, cv2
sys.path.insert(0, "/home/user/HSM/video-studio-plugin/skills/kaz-documentary/scripts")
import board_engine as E
from PIL import Image, ImageDraw

A = "/home/user/HSM/projects/bukele/assets/"
W, H = E.W, E.H
RED = E.RED

# --- remove the sample video's hard-coded shakes / stamp / flash ---
E._RENDER_SRC = inspect.getsource(E.render)
_src = E._RENDER_SRC.replace("(53.55, 69.25)", "SHAKES").replace("for st in (69.25,):", "for st in FLASHES:")
_src = _src.replace("if t > 53.55:", "if False:").replace("if 53.55 < t < 53.75:", "if False:")
_src = _src.replace("if t < .5:", "if FADEIN and t < .5:")
_src = _src.replace('im = cd["img"]', 'im = cd["vid"](t) if "vid" in cd else cd["img"]')
E.SHAKES, E.FLASHES, E.FADEIN = (), (), True
exec(_src, E.__dict__)

# --- world map (equirectangular) -------------------------------------------
MAP_LON0, MAP_LAT0, MAP_S, MAP_X0, MAP_Y0 = -125.0, 56.0, 30.0, 175, 60
def LL(lon, lat):
    return (MAP_X0 + (lon - MAP_LON0) * MAP_S, MAP_Y0 + (MAP_LAT0 - lat) * MAP_S)

_world = None
def world():
    global _world
    if _world is None:
        import geopandas as g
        _world = g.read_file(g.datasets.get_path("naturalearth_lowres"))
    return _world

def polys(name):
    geom = world()[world().name == name].geometry.iloc[0]
    gs = geom.geoms if geom.geom_type == "MultiPolygon" else [geom]
    return [[LL(x, y) for x, y in p.exterior.coords] for p in gs if name != "France" or p.centroid.x > -10]

def build_bg(with_map=True):
    bg = np.zeros((E.WH, E.WW, 3), np.float32) + np.array([42, 40, 22], np.float32)
    n = cv2.resize(E.rng.random((E.WH // 40, E.WW // 40)).astype(np.float32), (E.WW, E.WH), interpolation=cv2.INTER_CUBIC)
    bg += (n[..., None] - .5) * 14
    for g in range(0, E.WW, 250): bg[:, g:g + 2] += 6
    for g in range(0, E.WH, 250): bg[g:g + 2, :] += 6
    if with_map:
        land = np.zeros((E.WH, E.WW), np.uint8)
        for geom in world().geometry:
            gs = geom.geoms if geom.geom_type == "MultiPolygon" else [geom]
            for p in gs:
                pts = np.array([LL(x, y) for x, y in p.exterior.coords], np.int32)
                cv2.fillPoly(land, [pts], 255)
                cv2.polylines(bg, [pts], True, (70, 72, 44), 3, cv2.LINE_AA)
        m = cv2.GaussianBlur(land.astype(np.float32) / 255, (0, 0), 1.5)[..., None]
        bg = bg * (1 - .55 * m) + np.array([92, 96, 64], np.float32) * .55 * m
        for geom in world().geometry:
            gs = geom.geoms if geom.geom_type == "MultiPolygon" else [geom]
            for p in gs:
                pts = np.array([LL(x, y) for x, y in p.exterior.coords], np.int32)
                cv2.polylines(bg, [pts], True, (128, 132, 96), 2, cv2.LINE_AA)
    return np.clip(bg, 0, 255).astype(np.uint8)

# --- overlays: ellipses, strings, dashed routes, country fills, tags ---------
class Scene:
    def __init__(s):
        s.TAGS, s.LINES, s.ELLS, s.ROUTES, s.FILLS, s.REVEALS, s.UNDER = [], [], [], [], [], [], []
        s.SRC = [(0, "")]

def dashed(d, pts, u, width=5):
    segs = len(pts) - 1; L = u * segs
    for i in range(segs):
        if L <= i: break
        f = min(1, L - i); a, b = pts[i], pts[i + 1]; b = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        n = int(math.dist(a, b) // 14)
        for k in range(0, n, 2):
            p, q = k / max(n, 1), min(1, (k + 1) / max(n, 1))
            d.line([(a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p), (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q)], fill=RED + (240,), width=width)

def make_overlays(S):
    def draw_overlays(img, t, C):
        pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(pil, "RGBA"); z = C[2]
        for name, t0, t1 in S.FILLS:              # country glow
            if t < t0 or t > t1 + .6: continue
            a = E.ss((t - t0) / .5) * (1 - E.ss((t - t1) / .6))
            for p in polys(name):
                q = [E.to_screen(v, C) for v in p]
                if len(q) > 2:
                    d.polygon(q, fill=RED + (int(150 * a),)); d.line(q + [q[0]], fill=(255, 120, 110, int(255 * a)), width=3)
        for c, rx, ry, t0, du in S.ELLS:
            if t < t0: continue
            pts = E.wobble_ellipse(c, rx, ry, E.clamp((t - t0) / du), C, t0)
            d.line([tuple(p) for p in pts], fill=RED + (240,), width=max(3, int(5 * z)), joint="curve")
        for A_, B_, t0, du in S.UNDER:              # straight underline
            if t < t0: continue
            u = E.ease((t - t0) / du); a = E.to_screen(A_, C); b = E.to_screen(B_, C)
            d.line([a, (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)], fill=RED + (240,), width=max(4, int(6 * z)))
        for A_, B_, t0, du in S.LINES:
            if t < t0: continue
            u = E.ease((t - t0) / du); a = E.to_screen(A_, C); b0 = E.to_screen(B_, C)
            b = (a[0] + (b0[0] - a[0]) * u, a[1] + (b0[1] - a[1]) * u + math.sin(u * math.pi) * 25 * z)
            d.line([a, b], fill=RED + (230,), width=max(2, int(4 * z)))
            for p in (a, b): d.ellipse([p[0] - 7, p[1] - 7, p[0] + 7, p[1] + 7], fill=RED + (255,))
        for pts, t0, du in S.ROUTES:
            if t < t0: continue
            dashed(d, [E.to_screen(p, C) for p in pts], E.clamp((t - t0) / du))
        fm = E.font(E.MONO, 30)
        for i, (anchor, txt, t0, off) in enumerate(S.TAGS):
            if t < t0: continue
            life = 1 - E.ss((t - t0 - 7) / .5)
            for r0, r1, ids in S.REVEALS:
                if i in ids and r0 < t < r1 + .5:
                    life = max(life, E.ss((t - r0) / .6) * (1 - E.ss((t - r1) / .5)))
            if life <= 0: continue
            LA = int(235 * life)
            n = min(len(txt), int((t - t0) * 22)); s = txt[:n]
            if n < len(txt) or int(t * 2.5) % 2 == 0 and t - t0 < 3: s += "_"
            p = E.to_screen(anchor, C); q = (p[0] + off[0], p[1] + off[1])
            tw = fm.getbbox(txt + "_")[2]
            d.line([p, (q[0], q[1] + 22)], fill=RED + (LA,), width=2)
            d.ellipse([p[0] - 6, p[1] - 6, p[0] + 6, p[1] + 6], fill=RED + (LA,))
            d.rectangle([q[0] - 10, q[1] - 4, q[0] + tw + 10, q[1] + 44], fill=(14, 14, 14, LA))
            d.text((q[0], q[1] + 2), s, font=fm, fill=(235, 235, 228, LA))
        return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
    return draw_overlays

def bug_and_source(d, t, S):
    f = E.font(E.MONO, 26); s = "GRAIN DE SABLE"; w = f.getbbox(s)[2]
    d.rectangle([W - w - 70, 40, W - 40, 86], fill=(14, 14, 14, 200))
    d.rectangle([W - w - 70, 40, W - w - 62, 86], fill=RED + (255,))
    d.text((W - w - 52, 48), s, font=f, fill=(235, 235, 228, 230))
    src = [x for t0, x in S.SRC if t >= t0][-1]
    if src: d.text((40, H - 50), src, font=E.font(E.MONO, 20), fill=(210, 210, 200, 170))

def to_pil(out): return Image.fromarray(cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB))
def to_cv(pil): return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)

def typed(d, y, s, f, t, t0, cps, fill):
    n = min(len(s), int(max(0, t - t0) * cps)); w = f.getbbox(s)[2]; x = (W - w) / 2
    d.text((x, y), s[:n], font=f, fill=fill); return x, w, n == len(s)

def run(main_file_globals):
    a, b, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    E.render(range(a, b), out)

# --- alignment lookups (global voiceover time) -----------------------------
import json as _json, re as _re
ALIGN = _json.load(open("/home/user/HSM/projects/bukele/align.json")) + _json.load(open("/home/user/HSM/projects/bukele/align4.json"))
def G(prefix, after=0.0, word=None):
    """start time of the first phrase starting with `prefix` (after `after`);
    with `word`, the estimated start of that word inside the phrase."""
    for o in ALIGN:
        if o["start"] >= after - .01 and o["phrase"].startswith(prefix):
            if word is None: return o["start"]
            ws = o["phrase"].split(); acc = 0; tot = max(1, sum(_syl(w) for w in ws))
            for w in ws:
                if w.strip("«»,.:;?!").startswith(word): return o["start"] + (o["end"] - o["start"]) * acc / tot
                acc += _syl(w)
            raise KeyError(word)
    raise KeyError(prefix)
def GE(prefix, after=0.0):
    for o in ALIGN:
        if o["start"] >= after - .01 and o["phrase"].startswith(prefix): return o["end"]
    raise KeyError(prefix)
def _syl(w):
    w = w.lower(); n = len(_re.findall(r"[aeiouyàâäéèêëîïôöûùüœ]+", w)); return max(1, n)


def add_video(path, wworld, cx, cy, rot, t0, start=0.0, dur=1.5, fps=12, crop=None, blur=False):
    """Animated card: frames of a clip, ping-pong looped."""
    import subprocess, tempfile, os, glob
    d = tempfile.mkdtemp()
    subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(dur), "-i", path, "-vf", f"fps={fps}" + (",split[a][b];[b]crop=iw:200:0:340,boxblur=18:3[c];[a][c]overlay=0:340" if blur else ""), f"{d}/f%03d.jpg"], check=True)
    fr = [E.make_card(f, wworld, crop=crop) for f in sorted(glob.glob(f"{d}/f*.jpg"))]
    seq = fr + fr[-2:0:-1]
    E.add(fr[0], cx, cy, rot, t0)
    E.CARDS[-1]["vid"] = lambda t, seq=seq, t0=t0: seq[int(max(0, t - t0) * fps) % len(seq)]
