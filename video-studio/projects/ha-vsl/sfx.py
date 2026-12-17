"""Synthesizes the SFX track and music bed (no network needed) -> out/sfx.wav, out/music.wav
Then: python3 mix.py <voice.mp3>  ->  out/HA_VSL_16x9.mp4"""
import numpy as np, wave, os
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, "out")
SR, DUR = 44100, 119.6
N = int(SR * DUR); rng = np.random.default_rng(7)
t_ = lambda d: np.arange(int(SR * d)) / SR

def env(n, a=0.005, r=None, curve=4.0):
    e = np.ones(n); na = max(1, int(SR * a)); e[:na] = np.linspace(0, 1, na)
    if r is None: e *= np.exp(-curve * np.linspace(0, 1, n))
    return e
def lp(x, k):  # one-pole lowpass, k 0..1
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x): acc += k * (v - acc); y[i] = acc
    return y
def noise(d, color="white"):
    n = rng.standard_normal(int(SR * d))
    if color == "pink": n = lp(n, 0.08) * 4
    if color == "brown": n = np.cumsum(n); n -= lp(n, 0.002); n /= (np.abs(n).max() + 1e-9)
    return n
def norm(x, db): return x / (np.abs(x).max() + 1e-9) * 10 ** (db / 20)

def whoosh(d=0.5):
    n = noise(d, "pink"); hp = n - lp(n, 0.02); e = np.sin(np.pi * np.linspace(0, 1, len(n))) ** 2
    return hp * e
def pop():
    t = t_(0.09); f = 900 * np.exp(-t * 18) + 300
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), curve=9)
def boom():
    t = t_(1.2); f = 75 * np.exp(-t * 3) + 38
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), curve=4)
    k = noise(0.12, "brown"); s[:len(k)] += 0.6 * k * env(len(k), curve=10)
    return s
def impact():
    t = t_(0.5); s = np.sin(2 * np.pi * 60 * t) * env(len(t), curve=7)
    n = noise(0.5, "pink") * env(len(t), curve=14); return s + 0.5 * n
def ding(f=1568):
    t = t_(0.9); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.5 * t) + .25 * np.sin(2 * np.pi * f * 2.01 * t)) * env(len(t), a=.002, curve=6)
def tick():
    n = noise(0.012); return (n - lp(n, 0.3)) * env(len(n), a=.0005, curve=8)
def click():
    t = t_(0.04); return np.sin(2 * np.pi * 2200 * t) * env(len(t), a=.0005, curve=20) + 0.6 * tick()[:len(t)].sum() * 0
def ring():
    out = np.zeros(int(SR * 2.0))
    for k in range(3):
        t = t_(0.4); s = (np.sin(2 * np.pi * 440 * t) + np.sin(2 * np.pi * 480 * t)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 20 * t)))
        s *= np.minimum(1, np.minimum(t / .01, (0.4 - t) / .02)); a = int(SR * k * 0.65); out[a:a + len(s)] += s
    return out
def rumble(d=2.6):
    n = noise(d, "brown"); e = np.sin(np.pi * np.linspace(0, 1, len(n))) ** 1.5
    t = t_(d); return (n * 0.8 + 0.4 * np.sin(2 * np.pi * 48 * t)) * e
def riser(d=2.2):
    n = noise(d, "pink"); n = n - lp(n, 0.05); e = np.linspace(0, 1, len(n)) ** 3; e[-int(SR * .05):] *= np.linspace(1, 0, int(SR * .05)); return n * e

LIB = dict(whoosh=whoosh, pop=pop, boom=boom, impact=impact, ding=ding, tick=tick, click=click, ring=ring, rumble=rumble, riser=riser)
CACHE = {}
def S(name):
    if name not in CACHE: CACHE[name] = LIB[name]()
    return CACHE[name]

EV = []  # (time, name, dB)
EV += [(0.0, "boom", -8)]
for c in [8.65, 27.75, 42.0, 47.4, 57.9, 81.6, 90.4, 105.95]: EV.append((c - 0.25, "whoosh", -14))
for c in [21.45, 35.45, 55.05, 72.15]: EV.append((c, "impact", -11))
for c in [3.55, 51.04, 70.4]: EV.append((c + 0.28, "boom", -9))
for c in [1.5, 6.75, 10.2, 10.5, 20.6, 26.05, 32.3, 33.3, 34.25, 37.25, 39.5, 41.0, 76.2, 77.4, 86.2, 108.1, 116.0]: EV.append((c + 0.05, "pop", -15))
for c in [14.5, 16.42, 19.0, 11.3, 60.0, 63.6, 67.1, 24.85, 83.3, 84.4, 110.4]: EV.append((c - 0.1, "whoosh", -20))
for i in range(4): EV.append((22.4 + i * 0.32, "pop", -16))
for i in range(8): EV.append((84.7 + i * 0.18, "tick", -18))
for i in range(3): EV.append((106.7 + i * 0.2, "pop", -15))
for c in [68.5, 93.84, 98.68, 100.64, 103.17, 26.0]: EV.append((c, "ding", -17))
EV += [(12.2, "riser", -22), (43.2, "rumble", -14), (83.5, "ring", -20), (111.9, "click", -10), (111.95, "ding", -15)]
for i in range(len("excavation near me")): EV.append((73.75 + i / 14, "tick", -17))

def write(path, x):
    x = np.clip(x, -1, 1); st = np.stack([x, x], 1); w = wave.open(path, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes()); w.close()

sfx = np.zeros(N)
for t0, name, db in EV:
    s = norm(S(name), db); a = int(t0 * SR); b = min(N, a + len(s)); sfx[a:b] += s[:b - a]
write(os.path.join(out, "sfx.wav"), sfx)

# music bed: dark 96 bpm pulse + low pad, quiet
bpm = 96; beat = 60 / bpm; mus = np.zeros(N)
kick = norm(boom()[:int(SR * .45)] * env(int(SR * .45), curve=6), -6)
hat = norm(tick(), -22)
for k in range(int(DUR / beat)):
    a = int(k * beat * SR)
    if a + len(kick) < N: mus[a:a + len(kick)] += kick * (0.9 if k % 4 == 0 else 0.6)
    h = int((k + .5) * beat * SR)
    if h + len(hat) < N: mus[h:h + len(hat)] += hat
tt = np.arange(N) / SR
chords = [55.0, 55.0, 49.0, 58.27]  # A, A, G, Bb root cycle every 4 bars
root = np.array([chords[int(x / (beat * 16)) % 4] for x in tt[::441]]).repeat(441)[:N]
ph = 2 * np.pi * np.cumsum(root) / SR
pad = (np.sin(ph) + .5 * np.sin(ph * 1.5) + .3 * np.sin(ph * 2)) * (0.6 + 0.4 * np.sin(2 * np.pi * tt / (beat * 2)))
mus += norm(pad, -16)
fade = np.ones(N); fade[:int(SR * 1.5)] = np.linspace(0, 1, int(SR * 1.5)); fade[-int(SR * 3):] = np.linspace(1, 0, int(SR * 3))
write(os.path.join(out, "music.wav"), norm(mus, -3) * fade)
print("events", len(EV))
