"""Report AC: sharp bound |P_{n,l}(x)| <= (sin(pi l/n)/sin(pi/n))^n for unit-modulus zero-sum x,
the spectral inequality (2), and the full bound |Q_n| <= n^{n/2}/(2 sin(pi/n))^N."""
import numpy as np, itertools
rng = np.random.default_rng(0)
worst2 = 0.0
for n in range(3, 61):
    for l in range(1, n):
        b = abs(np.sin(np.pi * l / n) / np.sin(np.pi / n))
        for q in range(1, n):
            v = abs(np.sin(np.pi * q * l / n) / np.sin(np.pi * q / n))
            worst2 = max(worst2, v / b)
print(f"[(2)] max over n<=60, l, q of |sin(pi q l/n)/sin(pi q/n)| / bound: {worst2:.12f}")
def P(x, l):
    n = len(x); return np.prod([sum(x[(i + j) % n] for j in range(l)) for i in range(n)])
def Q(x):
    n = len(x); s = np.concatenate([[0], np.cumsum(x)[:-1]])
    return np.prod([s[j] - s[i] for i in range(n) for j in range(i + 1, n) if (j - i) % n not in (1, n - 1)])
viol = 0; tot = 0; maxratioQ = 0
for _ in range(3000):
    n = int(rng.integers(4, 13))
    # unit-modulus zero-sum: union of rotated regular polygons of sizes summing to n
    sizes = []; m = n
    while m:
        k = int(rng.integers(2, m + 1)) if m >= 2 else 0
        if m - k == 1: k = m
        sizes.append(k); m -= k
    x = np.concatenate([np.exp(1j * (rng.uniform(0, 2 * np.pi) + 2 * np.pi * np.arange(k) / k)) for k in sizes])
    x = rng.permutation(x)
    for l in range(2, n - 1):
        tot += 1
        if abs(P(x, l)) > (np.sin(np.pi * l / n) / np.sin(np.pi / n)) ** n * (1 + 1e-9): viol += 1
    N = n * (n - 1) // 2
    maxratioQ = max(maxratioQ, abs(Q(x)) / (n ** (n / 2) / (2 * np.sin(np.pi / n)) ** N))
print(f"[layer bound] violations: {viol}/{tot}; max |Q_n| / bound over samples: {maxratioQ:.6f}")
n = 9; z = np.exp(2j * np.pi * np.arange(n) / n)
print(f"[equality] geometric n=9: |Q|/bound = {abs(Q(z)) / (n ** (n / 2) / (2 * np.sin(np.pi / n)) ** (n*(n-1)//2)):.9f}")
