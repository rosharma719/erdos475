"""Report O (author's 'Report L'): Theorem L1, universal spectral gap for dense label sets.
max_{k!=0} |R^(k)|/|R| <= 1 - kappa_delta, kappa_delta = (1 - cos(pi delta/4))/2, for |R| >= delta p.
Worst cases are interval-like; test intervals, APs (dilates of intervals), unions, random sets."""
import numpy as np, random
rng = random.Random(0)
def theta(R, p):
    v = np.zeros(p); v[list(R)] = 1
    return float(np.max(np.abs(np.fft.fft(v)[1:]))) / len(R)
worst = []
for p in (1009, 10007):
    for delta in (0.02, 0.05, 0.1, 0.2, 0.4):
        r = int(np.ceil(delta * p)); kap = (1 - np.cos(np.pi * delta / 4)) / 2
        sets = {"interval": range(1, r + 1), "AP x7": [7 * i % p for i in range(1, r + 1)],
                "two intervals": list(range(1, r // 2 + 1)) + list(range(p // 3, p // 3 + r - r // 2)),
                "random": rng.sample(range(1, p), r)}
        for name, R in sets.items():
            th = theta(R, p)
            worst.append((th <= 1 - kap, p, delta, name, th, 1 - kap))
            print(f"p={p} delta={delta} {name:13s}: max|theta|={th:.5f}  bound 1-kappa={1-kap:.5f}  ok={th <= 1-kap}")
print("all within bound:", all(w[0] for w in worst))
