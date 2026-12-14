"""Pause-based forced alignment for French narration (no ASR available).
Splits the text into phrases at punctuation, then matches phrase boundaries to detected
pauses with dynamic programming so that every stretch of speech has a steady syllable rate.
Writes align.json: list of {line, phrase, start, end} in GLOBAL time (vo1 + vo2 + vo3)."""
import re, json, math

DUR = {"vo1": 221.152625, "vo2": 277.797563, "vo3": 240.666063}
OFFS = {"vo1": 0.0, "vo2": DUR["vo1"], "vo3": DUR["vo1"] + DUR["vo2"]}
LAST_LINE = 98
NUM = {"1980": 6, "1992": 6, "2015": 4, "106": 2, "100": 1, "000": 1, "24": 3, "1981": 6, "2019": 4,
       "2022": 4, "2023": 4, "40": 2, "2024": 4, "7,8": 3, "2,4": 3, "1,9": 3, "2026": 4, "82": 4,
       "2025": 4, "1,3": 3, "85": 4, "%": 3, "30": 1, "13": 1, "18": 2, "MS-13": 4, "49": 3}

def syl(word):
    w = word.lower().strip("«»\"'’.,:;?!()")
    if not w: return 0
    if word.strip("«»\"'’.,:;?!()") in NUM: return NUM[word.strip("«»\"'’.,:;?!()")]
    if re.fullmatch(r"[\d,%]+", w): return 3
    w = re.sub(r"(es|e|ent)$", "", w) if len(w) > 3 else w
    n = len(re.findall(r"[aeiouyàâäéèêëîïôöûùüœ]+", w))
    return max(1, n)

lines = open("narration.txt").read().strip().split("\n")[:LAST_LINE]
phr = []                       # (line_idx, text, syllables, strength)
for li, l in enumerate(lines):
    parts = re.findall(r"[^,.:;?!]+[,.:;?!]*", l)
    for p in parts:
        p = p.strip()
        if not p: continue
        s = sum(syl(w) for w in p.split())
        strength = 2 if p[-1] in ".?!" else (1 if p[-1] in ",:;" else 0)
        phr.append([li, p, s, strength])
    phr[-1][3] = 3            # end of line = end of sentence group

# speech islands per file
pauses = []                    # global (start, end), plus file joins as hard pauses
for f in ("vo1", "vo2", "vo3"):
    o = OFFS[f]
    for row in open(f"sil_{f}.txt"):
        a, b = map(float, row.split()); pauses.append((o + a, o + b, f))
P = [(0.0, 0.0)] + [(a, b) for a, b, _ in pauses]
ends = sum(DUR.values())
P.append((ends, ends))
HARD = {len(P) - 1}
# file joins: the last pause before a join is merged with it
for f in ("vo2", "vo3"):
    j = OFFS[f]
    P.append((j - 0.05, j + 0.05))
P = sorted(set(P)); HARD = {i for i, (a, b) in enumerate(P) if any(abs(a + .05 - OFFS[f]) < 1e-6 for f in ("vo2", "vo3"))} | {len(P) - 1}
n, m = len(phr), len(P)
tot_syl = sum(p[2] for p in phr)
speech = ends - sum(b - a for a, b in P)
r0 = tot_syl / speech
print(f"{n} phrases, {m} pauses, {tot_syl} syl, base rate {r0:.2f} syl/s")

INF = 1e18
# state (i, k): phrases [0, i) are done, and we are at the end of pause k
best = {(0, 0): (0.0, None)}
order = sorted(best)
MAXJ, MAXL = 8, 6
for k in range(m):
    for i in range(n + 1):
        if (i, k) not in best: continue
        c0 = best[(i, k)][0]
        for j in range(i + 1, min(n, i + MAXJ) + 1):
            s = sum(phr[x][2] for x in range(i, j))
            inner = sum((3.0 if phr[x][3] >= 2 else .6 if phr[x][3] == 1 else .1) for x in range(i, j - 1))
            for l in range(k + 1, min(m - 1, k + MAXL) + 1):
                skipped = [q for q in range(k + 1, l)]
                if any(q in HARD for q in skipped): break
                D = P[l][0] - P[k][1] - sum(P[q][1] - P[q][0] for q in skipped)
                if D <= .2: continue
                r = s / D
                c = c0 + 40 * math.log(r / r0) ** 2 + inner + 2.5 * len(skipped)
                c += 0 if phr[j - 1][3] >= 1 else 4      # a pause should sit on punctuation
                key = (j, l)
                if c < best.get(key, (INF,))[0]: best[key] = (c, (i, k))
end = (n, m - 1)
assert end in best, "no alignment"
path, cur = [], end
while cur: path.append(cur); cur = best[cur][1]
path = path[::-1]
out = []
for (i, k), (j, l) in zip(path, path[1:]):
    t0, t1 = P[k][1], P[l][0]
    s = sum(phr[x][2] for x in range(i, j)); acc = 0
    for x in range(i, j):
        a = t0 + (t1 - t0) * acc / s; acc += phr[x][2]; b = t0 + (t1 - t0) * acc / s
        out.append(dict(line=phr[x][0] + 1, phrase=phr[x][1], start=round(a, 2), end=round(b, 2), syl=phr[x][2]))
json.dump(out, open("align.json", "w"), ensure_ascii=False, indent=0)
print("cost", round(best[end][0], 1))
for f in ("vo2", "vo3"):
    first = next(o for o in out if o["start"] >= OFFS[f] - .01)
    print(f, "starts with line", first["line"], first["phrase"][:40])
