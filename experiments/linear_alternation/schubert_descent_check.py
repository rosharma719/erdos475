"""Checks for incoming report N (Schubert-basis divided-difference descent).

Ring R_n = Z[x_1..x_n]/(e_1..e_n), integral normal form via the triangular basis
(lex x_1 > ... > x_n is NOT used here; we use the convention of coinv_content.py:
x_k has exponent bound k, i.e. reduce x_k^k by h_k(x_k..x_n) -- 0-indexed variable
k-1 bound k).  f_m (= +-Q_m, the cyclic chord class) as in coinv_content.py.

Checks:
 (1) Theorem 1 kernel: common kernel of {rho_n d_w : l(w)=n-2} on (R_n)_d equals
     (x_1^{n-1}) in degree d -- tested mod 101 for n = 4, 5 and every degree.
     NB: with our exponent convention the 'x_1' whose top power is x^{n-1} is the
     LAST variable (bound n); we test the statement for both end variables.
 (2) Single-swap content preservation: cont(d_i f_m) = cont(f_m) for m <= 8, every i.
 (3) Leading split term (n even): u^r * t * Q~_{n-1} != 0 mod p in R_n, r=(n-4)/2,
     and the corollaries u^2 q~ != 0, u t q~ != 0 (q~ = lift of the rank n-1 class with
     the merged variable t = x_1 + x_2).
"""
import sys, itertools, random
from math import gcd
from functools import reduce, lru_cache


class Ring:
    def __init__(self, n, mod=None):
        self.n = n; self.mod = mod
        self.cache = {}

    def hpoly(self, k, start):
        out = []
        for combo in itertools.combinations_with_replacement(range(start, self.n), k):
            e = [0] * self.n
            for v in combo: e[v] += 1
            out.append(tuple(e))
        return out

    def red(self, mono):
        c = self.cache.get(mono)
        if c is not None: return c
        n = self.n
        for k in range(n):
            if mono[k] >= k + 1:
                base = list(mono); base[k] -= k + 1; res = {}
                for j in range(0, k + 1):
                    for e in self.hpoly(k + 1 - j, k + 1):
                        nm = list(base); nm[k] += j
                        nm = tuple(a + b for a, b in zip(nm, e))
                        for kk, vv in self.red(nm).items():
                            res[kk] = res.get(kk, 0) - vv
                if self.mod: res = {kk: vv % self.mod for kk, vv in res.items()}
                res = {kk: vv for kk, vv in res.items() if vv}
                self.cache[mono] = res; return res
        res = {mono: 1}; self.cache[mono] = res; return res

    def reduce(self, P):
        out = {}
        for mono, c in P.items():
            for kk, vv in self.red(mono).items():
                out[kk] = out.get(kk, 0) + c * vv
        if self.mod: out = {k: v % self.mod for k, v in out.items()}
        return {k: v for k, v in out.items() if v}

    def mul_lin(self, P, coeffs):  # coeffs: dict var->coef
        out = {}
        for mono, c in P.items():
            for i, a in coeffs.items():
                nm = list(mono); nm[i] += 1; nm = tuple(nm)
                out[nm] = out.get(nm, 0) + a * c
        return self.reduce(out)


def dd(P, i, n):
    """divided difference in (x_i, x_{i+1}), 0-indexed, on a polynomial dict"""
    out = {}
    for mono, c in P.items():
        a, b = mono[i], mono[i + 1]
        if a == b: continue
        sgn = 1
        lo, hi = (b, a) if a > b else (a, b)
        if a < b: sgn = -1
        # (x^a y^b - x^b y^a)/(x-y) = sum_{k} x^{hi-1-k} y^{lo+k} ... for a>b:
        # x^b y^b (x^{a-b} - y^{a-b})/(x-y) = x^b y^b sum_{j=0}^{a-b-1} x^{a-b-1-j} y^j
        for j in range(hi - lo):
            nm = list(mono); nm[i] = lo + (hi - lo - 1 - j); nm[i + 1] = lo + j
            nm = tuple(nm); out[nm] = out.get(nm, 0) + sgn * c
    return {k: v for k, v in out.items() if v}


def content(P):
    return reduce(gcd, [abs(v) for v in P.values()], 0)


def f_class(R):
    m = R.n; P = {tuple([0] * m): 1}
    for i in range(2, m + 1):
        for j in range(i + 1, m + 1):
            if (i, j) == (2, m): continue
            P = R.mul_lin(P, {k: 1 for k in range(i - 1, j)})
    return P


def check_single_swap(mmax=8):
    for m in range(4, mmax + 1):
        R = Ring(m); f = f_class(R); g = content(f)
        cs = [content(R.reduce(dd(f, i, m))) for i in range(m - 1)]
        print(f"[swap] m={m}: cont(f)={g}, cont(d_i f) for i=1..{m-1}: {cs}", flush=True)


# ----- Theorem 1 kernel (mod p, small n) -----
def monomial_basis(n, d):
    out = []
    def rec(k, left, cur):
        if k == n:
            if left == 0: out.append(tuple(cur))
            return
        for e in range(0, min(k, left) + 1):  # var k (0-idx) has bound k+1 -> exps 0..k
            cur.append(e); rec(k + 1, left - e, cur); cur.pop()
    rec(0, d, [])
    return out


def rank_mod(rows, p):
    rows = [dict(r) for r in rows if r]; rk = 0; piv = {}
    basis = []
    for r in rows:
        r = {k: v % p for k, v in r.items() if v % p}
        for (k0, br) in basis:
            if k0 in r:
                f = r[k0]
                for k, v in br.items():
                    r[k] = (r.get(k, 0) - f * v) % p
                r = {k: v for k, v in r.items() if v}
        if r:
            k0 = min(r); inv = pow(r[k0], p - 2, p)
            r = {k: v * inv % p for k, v in r.items()}
            # eliminate from existing
            nb = []
            for (k1, br) in basis:
                if k0 in br:
                    f = br[k0]
                    br = {k: (br.get(k, 0) - f * r.get(k, 0)) % p for k in set(br) | set(r)}
                    br = {k: v for k, v in br.items() if v}
                nb.append((k1, br))
            basis = nb + [(k0, r)]
    return len(basis)


def perms_of_length(n, L):
    out = []
    for w in itertools.permutations(range(n)):
        inv = sum(1 for i in range(n) for j in range(i + 1, n) if w[i] > w[j])
        if inv == L: out.append(w)
    return out


def reduced_word(w):
    w = list(w); word = []
    while True:
        for i in range(len(w) - 1):
            if w[i] > w[i + 1]:
                w[i], w[i + 1] = w[i + 1], w[i]; word.append(i); break
        else:
            return word[::-1]


def check_kernel(n, p=101):
    Rn = Ring(n, p); Rm = Ring(n - 1, p)
    words = [reduced_word(w) for w in perms_of_length(n, n - 2)]
    for last in (n - 1, 0):  # restriction x_last = 0 ; 'first' variable = other end
        res = []
        for d in range(n - 2, n * (n - 1) // 2 + 1):
            B = monomial_basis(n, d)
            if not B: continue
            # matrix of T: each basis monomial -> concatenated images
            cols = []
            for mono in B:
                img = {}
                for wi, word in enumerate(words):
                    P = {mono: 1}
                    for i in word:  # apply right-to-left: word lists s_{i1}...; apply last first
                        pass
                    for i in reversed(word):
                        P = Rn.reduce(dd(P, i, n))
                    # restrict x_last = 0, map remaining vars to R_{n-1} in order
                    Q = {}
                    for mm, c in P.items():
                        if mm[last]: continue
                        nm = tuple(e for k, e in enumerate(mm) if k != last)
                        Q[nm] = Q.get(nm, 0) + c
                    Q = Rm.reduce(Q)
                    for mm, c in Q.items(): img[(wi, mm)] = c
                cols.append(img)
            rk = rank_mod(cols, p)
            kerdim = len(B) - rk
            # dim of (y^{n-1}) in degree d where y is the variable with exponent bound n
            # (0-idx var n-1 in our convention): multiplication by y^{n-1} image dimension
            ydeg = n - 1
            if d >= ydeg:
                imgs = []
                for mono in monomial_basis(n, d - ydeg):
                    nm = list(mono); nm[n - 1] += ydeg
                    imgs.append(Rn.reduce({tuple(nm): 1}))
                idim = rank_mod(imgs, p)
            else:
                idim = 0
            res.append((d, kerdim, idim))
        print(f"[ker] n={n}, restrict var {last+1}: (deg, dim ker T, dim (x_top^(n-1))_d): {res}", flush=True)


def check_split(nmax=8, p=10007):
    for n in range(4, nmax + 1):
        Rn = Ring(n, p)
        # q~ : rank n-1 class f_{n-1} written in variables (t, x_3..x_n) with t=x_1+x_2
        Rm = Ring(n - 1)
        q = f_class(Rm)   # variables y_1..y_{n-1}; substitute y_1 -> x_1+x_2, y_k -> x_{k+1}
        P = {}
        for mono, c in q.items():
            # expand (x1+x2)^{e1}
            e1 = mono[0]
            from math import comb
            for a in range(e1 + 1):
                nm = (a, e1 - a) + mono[1:]
                P[nm] = P.get(nm, 0) + c * comb(e1, a)
        P = Rn.reduce(P)
        t = {0: 1, 1: 1}
        tq = Rn.mul_lin(P, t)
        def mul_u(X):  # u = x1*x2
            out = {}
            for mono, c in X.items():
                nm = list(mono); nm[0] += 1; nm[1] += 1; nm = tuple(nm)
                out[nm] = out.get(nm, 0) + c
            return Rn.reduce(out)
        u2q = mul_u(mul_u(P)); utq = mul_u(tq)
        msg = f"[split] n={n} (mod {p}): q~!=0:{bool(P)}, tq~!=0:{bool(tq)}, u^2 q~!=0:{bool(u2q)}, u t q~!=0:{bool(utq)}"
        if n % 2 == 0:
            r = (n - 4) // 2; X = tq
            for _ in range(r): X = mul_u(X)
            msg += f", u^{r} t q~ != 0: {bool(X)}"
        print(msg, flush=True)


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "swap"): check_single_swap(int(sys.argv[2]) if len(sys.argv) > 2 else 8)
    if which in ("all", "ker"):
        for n in (3, 4, 5): check_kernel(n)
    if which in ("all", "split"): check_split()
