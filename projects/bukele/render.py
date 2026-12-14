"""Render one part end to end: frames (4 processes), automatic sound cues, mix with the voiceover.
Usage: python3 render.py partN.py G0 OUT.mp4   (G0 = global voiceover time where the part starts)"""
import sys, os, json, subprocess, importlib.util
part, g0, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D); sys.path.insert(0, D)
S_DIR = "/home/user/HSM/video-studio-plugin/skills/kaz-documentary/scripts"
spec = importlib.util.spec_from_file_location("p", part); m = importlib.util.module_from_spec(spec); sys.argv = ["x"]; spec.loader.exec_module(m)
E = m.E; dur = E.DUR; N = int(round(dur * 30)); base = os.path.splitext(out)[0]
procs = [subprocess.Popen([sys.executable, part, str(N * i // 4), str(N * (i + 1) // 4), f"{base}_{i}.mp4"], stderr=subprocess.DEVNULL) for i in range(4)]
for p in procs: assert p.wait() == 0
open(f"{base}_l.txt", "w").write("".join(f"file {os.path.basename(base)}_{i}.mp4\n" for i in range(4)))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-i", f"{base}_l.txt", "-c", "copy", f"{base}_board.mp4"], check=True)
# automatic cues: whoosh on each camera move start, typing on each tag, thud on each card
K = E.K; wh = [K[i][0] for i in range(1, len(K)) if i % 2 == 1]
S = m.S
cues = dict(duration=dur, whoosh=[t for t in wh if 0 < t < dur - .5],
            type=[[t0, len(txt)] for _, txt, t0, _ in S.TAGS if 0 <= t0 < dur - 1],
            thud=[c["t0"] for c in E.CARDS if 0 < c["t0"] < dur - .5][:40], tension=[dur * .3, dur * .7])
cues.update(getattr(m, "EXTRA_CUES", {}))
json.dump(cues, open(f"{base}_cues.json", "w"))
subprocess.run([sys.executable, f"{S_DIR}/sound_bed.py", f"{base}_cues.json", f"{base}_bed.wav"], check=True)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(g0), "-t", str(dur), "-i", "vo_all.wav", f"{base}_vo.wav"], check=True)
subprocess.run(["bash", f"{S_DIR}/mix_and_mux.sh", f"{base}_board.mp4", f"{base}_vo.wav", f"{base}_bed.wav", out], check=True)
for f in [f"{base}_{i}.mp4" for i in range(4)] + [f"{base}_l.txt", f"{base}_board.mp4", f"{base}_vo.wav", f"{base}_bed.wav", f"{base}_cues.json"]:
    os.remove(f)
print("done", out, dur)
