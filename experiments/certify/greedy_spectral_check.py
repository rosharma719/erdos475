"""Checks for incoming report M (labelled "Report K" by its author): greedy
sequencing with a spectrally controlled endgame.

(K1) quadratic-residue dead-end construction: verify every stated property.
(K2) Parseval identity sum_y |alpha(y)-mu|^2 = (1/p) sum_{k!=0} |R^(k)|^2 |U^(k)|^2
     and the one-step extension argument, on random (R,U).
"""
import random, sys
import numpy as np


def fourier_max(S, p):
    v = np.zeros(p); v[list(S)] = 1
    F = np.fft.fft(v)
    return float(np.max(np.abs(F[1:])))


def qr_generator(p):
    # generator of the subgroup Q of squares: square of a primitive root
    fac = []; m = p - 1; d = 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0: m //= d
        d += 1
    if m > 1: fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g * g % p
    raise ValueError


def k1(p, rng):
    q = (p - 1) // 2
    g = qr_generator(p)
    Q = {pow(g, i, p) for i in range(q)}
    assert len(Q) == q
    verts = [(pow(g, i, p) - 1) % p for i in range(q)]          # v_0 = 0, ..., v_{q-1}
    labels = [(verts[i] - verts[i - 1]) % p for i in range(1, q)]
    assert len(set(verts)) == q and verts[0] == 0
    assert len(set(labels)) == q - 1 and 0 not in labels
    U = set(verts); s = verts[-1]; E = set(labels)
    assert U == {(x - 1) % p for x in Q}
    assert s == (pow(g, p - 2, p) - 1) % p
    h = (s + 1) % p
    gm1Q = {(g - 1) * x % p for x in Q}
    C = {(x - h) % p for x in Q} - gm1Q - {0}
    assert not (C & E)
    target = (sum(C) + s) % p
    Cl = sorted(C)
    for _ in range(200000):
        D4 = rng.sample(Cl, 4)
        last = (target - sum(D4)) % p
        if last in C and last not in D4:
            D = set(D4) | {last}; break
    else:
        raise RuntimeError("no balancing 5-set found")
    R = C - D
    A = E | R
    assert len(A) == len(E) + len(R) and 0 not in A
    assert sum(A) % p == 0, "A not zero-sum"
    assert sum(R) % p == (-s) % p
    blocked = all((s + x) % p in U for x in R)
    alpha = sum(1 for x in R if (s + x) % p not in U)
    lam = max(fourier_max(A, p), fourier_max(R, p), fourier_max(U, p))
    mu = len(R) * (1 - len(U) / p)
    print(f"[K1] p={p}: |A|={len(A)} (3p/4={3*p/4:.0f}), |R|={len(R)} (p/4={p/4:.0f}), |U|={len(U)}, "
          f"alpha(s)={alpha}, all blocked={blocked}, naive mu={mu:.1f}, "
          f"max Fourier/sqrt(p)={lam/np.sqrt(p):.3f}", flush=True)
    return sorted(A)


def k2(trials=200, seed=1):
    rng = random.Random(seed); worst = 0.0; ext_fail = 0; ext_tested = 0
    for _ in range(trials):
        p = rng.choice([101, 211, 401, 1009])
        r = rng.randint(5, p // 2); u = rng.randint(5, p // 2)
        R = rng.sample(range(1, p), r); U = rng.sample(range(p), u)
        Ui = np.zeros(p); Ui[U] = 1; Ri = np.zeros(p); Ri[R] = 1
        mu = r * (1 - u / p)
        Us = set(U)
        alpha = np.array([sum(1 for a in R if (y + a) % p not in Us) for y in range(p)], float)
        lhs = float(np.sum((alpha - mu) ** 2))
        FR = np.fft.fft(Ri); FU = np.fft.fft(Ui)
        rhs = float(np.sum(np.abs(FR[1:]) ** 2 * np.abs(FU[1:]) ** 2) / p)
        worst = max(worst, abs(lhs - rhs) / max(1.0, rhs))
        lamR = np.max(np.abs(FR[1:])); lamU = np.max(np.abs(FU[1:]))
        M = min(lamR ** 2 * u * (1 - u / p), lamU ** 2 * r * (1 - r / p))
        assert rhs <= M + 1e-6
        if 12 * M < mu ** 3 and mu >= 6:
            # check extension from every endpoint s with alpha(s) >= mu/3 that is in U
            for s in U:
                if alpha[s] < mu / 3: continue
                ext_tested += 1
                ok = False
                for a in R:
                    y = (s + a) % p
                    if y in Us: continue
                    R2 = [b for b in R if b != a]; U2 = Us | {y}
                    al = sum(1 for b in R2 if (y + b) % p not in U2)
                    mu2 = (r - 1) * (1 - (u + 1) / p)
                    if al >= mu2 / 3: ok = True; break
                ext_fail += not ok
    print(f"[K2] Parseval identity: max relative error {worst:.2e} over {trials} random (R,U); "
          f"extension step under 12M<mu^3: {ext_tested - ext_fail}/{ext_tested}", flush=True)


if __name__ == "__main__":
    rng = random.Random(4)
    k2()
    for p in (137, 1009, 10007, 100003):
        k1(p, rng)
