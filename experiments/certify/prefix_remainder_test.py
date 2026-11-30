#!/usr/bin/env python3
"""Prefix-remainder lemma census (Graham rearrangement / Erdos #475).

Setup: A subset of F_p^*, zero-sum, distinct.  C = minimum-cardinality nonempty
zero-sum subset of A (every such C is tested), k=|C|, B = A\\C, m=|B|.
Absorption: connector d in B, ordering (c_1..c_k) of C, w_j = c_1+..+c_j,
F = {w_1..w_{k-1}, w_{k-1}+d}.

Lemma (strict): exist d, C-order, ordered prefix P (starting with d), R = B\\P with
 (i)  prefix vertices 0,x_1=d,..,x_l=h pairwise distinct, x_1..x_l avoid F
 (ii) R zero-sum-free
 (iii)(h+Sigma(R)) cap {x_0..x_l} = {0,h}
 (iv) |R| >= k+1
 (v)  some ordering of R completes the walk with all vertices avoiding F.
Relaxed: (iv) replaced by |R| >= 1.
Also: full absorption route (any simple cyclic ordering of B starting with d,
vertices avoiding F) is checked for every instance where the lemma fails.

All arithmetic exact mod p.  A is enumerated up to dilation x -> lambda*x
(which preserves everything); counts are reported both per orbit and weighted.
Every witness is verified by building the absorbed ordering of A and checking it
is simple (partial sums distinct).
"""
import sys, time, itertools
from sympy import isprime

T0 = time.time()
TIME_CAP = 20 * 60


def canon(A, p):
    best = None
    for lam in range(1, p):
        t = tuple(sorted((lam * a) % p for a in A))
        if best is None or t < best:
            best = t
    return best


def orbit_size(A, p):
    s = set()
    for lam in range(1, p):
        s.add(tuple(sorted((lam * a) % p for a in A)))
    return len(s)


def min_atoms(A, p):
    n = len(A)
    for k in range(1, n + 1):
        res = [c for c in itertools.combinations(A, k) if sum(c) % p == 0]
        if res:
            return k, res
    return None, []


def is_simple_cyclic(seq, p):
    s = 0
    seen = set()
    for x in seq:
        if s in seen:
            return False
        seen.add(s)
        s = (s + x) % p
    return s == 0


def mask_tables(B, p):
    m = len(B)
    full = (1 << m) - 1
    sig = [0] * (1 << m)        # bitmask over Z_p of subset sums (incl. 0)
    zsf = [True] * (1 << m)
    for M in range(1 << m):
        if M == 0:
            sig[M] = 1
            continue
        low = (M & -M).bit_length() - 1
        rest = M & (M - 1)
        s = sig[rest]
        b = B[low]
        sh = ((s << b) | (s >> (p - b))) & ((1 << p) - 1)
        sig[M] = s | sh
        # zero-sum-free iff rest zsf and no subset sum of rest equals -b
        zsf[M] = zsf[rest] and not ((s >> ((-b) % p)) & 1)
    return sig, zsf


def rotate(bits, h, p):
    return ((bits << h) | (bits >> (p - h))) & ((1 << p) - 1) if h else bits


def complete_R(Rlist, h, Fset, p):
    """(v): ordering of R whose intermediate vertices h+partial avoid F.
    Distinctness and avoidance of the prefix are guaranteed by (ii)+(iii)."""
    n = len(Rlist)
    def dfs(used, s, order):
        if used == (1 << n) - 1:
            return list(order)
        for i in range(n):
            if not used >> i & 1:
                t = (s + Rlist[i]) % p
                last = (used | (1 << i)) == (1 << n) - 1
                if not last and t in Fset:
                    continue
                order.append(Rlist[i])
                r = dfs(used | (1 << i), t, order)
                if r:
                    return r
                order.pop()
        return None
    return dfs(0, h, [])


def build_A_order(Border, corder, p):
    # Border starts with d; replace first edge d by (c_1..c_{k-1}, d, c_k)
    d = Border[0]
    return list(corder[:-1]) + [d, corder[-1]] + list(Border[1:])


def analyse(A, C, p):
    k = len(C)
    Cs = set(C)
    B = [a for a in A if a not in Cs]
    m = len(B)
    full = (1 << m) - 1
    sig, zsf = mask_tables(B, p)
    popc = [bin(M).count("1") for M in range(1 << m)]
    res = dict(strict_iv=False, strict_v=False, relaxed_v=False, witness=None,
               relaxed_witness=None)
    # B-level stats
    best_zsf = 0
    cap_ok = False
    cap_best = None
    for M in range(1, full + 1):
        if zsf[M]:
            best_zsf = max(best_zsf, popc[M])
            if popc[M] >= k + 1:
                lhs = bin(sig[M]).count("1") - popc[M] - 1
                slack = (p - m) - lhs
                if cap_best is None or slack > cap_best:
                    cap_best = slack
                if lhs <= p - m:
                    cap_ok = True
    res["zsf_ge_k1"] = best_zsf >= k + 1
    res["max_zsf"] = best_zsf
    res["cap_ok"] = cap_ok
    res["cap_slack"] = cap_best

    for di in range(m):
        d = B[di]
        for corder in itertools.permutations(C):
            w = []
            s = 0
            for c in corder[:-1]:
                s = (s + c) % p
                w.append(s)
            Fset = set(w) | {(w[-1] + d) % p if w else d}
            if k == 1:
                Fset = set()  # cannot happen (0 not in A)
            if d in Fset:
                continue
            # DFS over prefixes
            stack = [(1 << di, d, (1 << 0) | (1 << d), [d])]
            while stack:
                used, h, vis, pref = stack.pop()
                R = full & ~used
                if R and zsf[R]:
                    if rotate(sig[R], h, p) & vis == (1 | (1 << h)):
                        Rlist = [B[i] for i in range(m) if R >> i & 1]
                        strict = len(Rlist) >= k + 1
                        if strict:
                            res["strict_iv"] = True
                        if strict or not res["relaxed_v"]:
                            tail = complete_R(Rlist, h, Fset, p)
                            if tail is not None:
                                Bord = pref + tail
                                Aord = build_A_order(Bord, corder, p)
                                assert sorted(Aord) == sorted(A)
                                assert is_simple_cyclic(Aord, p), (A, C, Aord)
                                wit = dict(d=d, corder=corder, P=list(pref),
                                           R=tail, F=sorted(Fset), Aord=Aord)
                                if not res["relaxed_v"]:
                                    res["relaxed_v"] = True
                                    res["relaxed_witness"] = wit
                                if strict:
                                    res["strict_v"] = True
                                    res["witness"] = wit
                                    return res
                for i in range(m):
                    if not used >> i & 1:
                        t = (h + B[i]) % p
                        if t in Fset or (vis >> t) & 1:
                            continue
                        stack.append((used | (1 << i), t, vis | (1 << t), pref + [B[i]]))
    return res


def full_route(A, C, p):
    """Any d, C-order, simple cyclic ordering of B from d with vertices avoiding F."""
    Cs = set(C)
    B = [a for a in A if a not in Cs]
    m = len(B)
    for d in B:
        for corder in itertools.permutations(C):
            w = list(itertools.accumulate(corder[:-1], lambda x, y: (x + y) % p))
            Fset = set(w) | {(w[-1] + d) % p}
            if d in Fset:
                continue
            rest = [b for b in B if b != d]
            def dfs(remaining, s, vis, order):
                if not remaining:
                    return order if s == 0 else None
                for b in list(remaining):
                    t = (s + b) % p
                    last = len(remaining) == 1
                    if last:
                        if t != 0:
                            continue
                    elif t in Fset or t in vis:
                        continue
                    r = dfs(remaining - {b}, t, vis | {t}, order + [b])
                    if r:
                        return r
                return None
            r = dfs(frozenset(rest), d, {0, d}, [d])
            if r:
                Aord = build_A_order(r, corder, p)
                assert is_simple_cyclic(Aord, p)
                return dict(d=d, corder=corder, Bord=r, Aord=Aord)
    return None


def main():
    out = []
    def log(*a):
        s = " ".join(str(x) for x in a)
        print(s)
        out.append(s)
        sys.stdout.flush()

    # usage: prefix_remainder_test.py [primes comma-sep] [nmin] [nmax] [logfile]
    primes = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [11, 13, 17]
    nmin = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    nmax = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    logfile = sys.argv[4] if len(sys.argv) > 4 else __file__.replace(".py", ".log")
    sizes = range(nmin, nmax + 1)
    log("prefix_remainder_test: primes", primes, "sizes", list(sizes))
    table = []
    failures = []
    relaxed_fail = []
    route_fail = []
    covered = []
    for p in primes:
        assert isprime(p)
        for n in sizes:
            if n > p - 1:
                continue
            if time.time() - T0 > TIME_CAP:
                log(f"TIME CAP reached before p={p} n={n}")
                break
            seen = set()
            st = dict(orbits=0, sets=0, inst=0, inst_w=0, holds=0, holds_w=0,
                      iv_not_v=0, iv_not_v_w=0, fail=0, fail_w=0, zsf=0, zsf_w=0,
                      cap=0, cap_w=0, relax=0, relax_w=0, route=0, route_w=0,
                      kdist={})
            t1 = time.time()
            for A in itertools.combinations(range(1, p), n):
                if sum(A) % p:
                    continue
                c = canon(A, p)
                if c in seen:
                    continue
                seen.add(c)
                A = c
                w = orbit_size(A, p)
                st["orbits"] += 1
                st["sets"] += w
                k, atoms = min_atoms(A, p)
                for C in atoms:
                    st["inst"] += 1
                    st["inst_w"] += w
                    st["kdist"][k] = st["kdist"].get(k, 0) + 1
                    r = analyse(A, C, p)
                    if r["zsf_ge_k1"]:
                        st["zsf"] += 1; st["zsf_w"] += w
                    if r["cap_ok"]:
                        st["cap"] += 1; st["cap_w"] += w
                    if r["strict_v"]:
                        st["holds"] += 1; st["holds_w"] += w
                    else:
                        if r["strict_iv"]:
                            st["iv_not_v"] += 1; st["iv_not_v_w"] += w
                        else:
                            st["fail"] += 1; st["fail_w"] += w
                        rec = dict(p=p, A=A, C=C, k=k, m=n - k, ivnotv=r["strict_iv"],
                                   max_zsf=r["max_zsf"], cap_ok=r["cap_ok"],
                                   cap_slack=r["cap_slack"], relaxed=r["relaxed_v"],
                                   rw=r["relaxed_witness"])
                        if r["relaxed_v"]:
                            st["relax"] += 1; st["relax_w"] += w
                        else:
                            relaxed_fail.append(rec)
                        fr = full_route(A, C, p)
                        rec["route"] = fr
                        if fr:
                            st["route"] += 1; st["route_w"] += w
                        else:
                            route_fail.append(rec)
                        failures.append(rec)
            st["time"] = round(time.time() - t1, 1)
            covered.append((p, n))
            table.append((p, n, st))
            log(f"p={p} n={n}: orbits={st['orbits']} sets={st['sets']} inst(orbit)={st['inst']} "
                f"holds={st['holds']} iv_not_v={st['iv_not_v']} fail={st['fail']} "
                f"zsf>=k+1={st['zsf']} cap_ok={st['cap']} relaxed_rescues={st['relax']} "
                f"fullroute_rescues={st['route']} k-dist={dict(sorted(st['kdist'].items()))} t={st['time']}s")

    log("")
    log("TABLE (counts per dilation-orbit of (A,C); [weighted by orbit size of A])")
    hdr = "p  n | inst        | holds(i-v)  | (i-iv)!(v) | fail(i-iv)  | B has zsf>=k+1 | cap ok   | relaxed rescues | full-route rescues"
    log(hdr)
    for p, n, st in table:
        log(f"{p:2d} {n:2d} | {st['inst']:4d} [{st['inst_w']:6d}] | {st['holds']:4d} [{st['holds_w']:6d}] | "
            f"{st['iv_not_v']:3d} [{st['iv_not_v_w']:5d}] | {st['fail']:4d} [{st['fail_w']:6d}] | "
            f"{st['zsf']:4d} [{st['zsf_w']:6d}] | {st['cap']:4d} [{st['cap_w']:6d}] | "
            f"{st['relax']:4d} [{st['relax_w']:6d}] | {st['route']:4d} [{st['route_w']:6d}]")
    log("")
    log("Covered (p,n):", covered)

    def key(r):
        return (r["p"], len(r["A"]), r["A"], r["C"])
    failures.sort(key=key)
    log("")
    log(f"STRICT-LEMMA FAILURES (orbit reps): {len(failures)}; smallest 25:")
    for r in failures[:25]:
        rw = r["rw"]
        rws = (f"relaxed witness d={rw['d']} Corder={rw['corder']} P={rw['P']} R={rw['R']} F={rw['F']}"
               if rw else "relaxed FAILS")
        fr = r["route"]
        frs = f"full route d={fr['d']} Corder={fr['corder']} Bord={fr['Bord']} Aord={fr['Aord']}" if fr else "FULL ROUTE FAILS"
        log(f"  p={r['p']} A={r['A']} C={r['C']} k={r['k']} m={r['m']} "
            f"{'(i-iv) ok,(v) fails' if r['ivnotv'] else 'no (i-iv)'} maxzsf(B)={r['max_zsf']} "
            f"cap_ok={r['cap_ok']} cap_slack={r['cap_slack']}")
        log(f"      {rws}")
        log(f"      {frs}")
    # failure breakdown by k, m
    from collections import Counter
    log("")
    log("Strict failures by (p,k,m):", sorted(Counter((r['p'], r['k'], r['m']) for r in failures).items()))
    log("Strict failures with max zsf(B) < k+1:", sum(1 for r in failures if r['max_zsf'] < r['k'] + 1))
    log("")
    relaxed_fail.sort(key=key)
    log(f"RELAXED-LEMMA FAILURES: {len(relaxed_fail)}")
    for r in relaxed_fail[:25]:
        log(f"  p={r['p']} A={r['A']} C={r['C']} k={r['k']} m={r['m']} full_route={'ok' if r['route'] else 'FAILS'}")
    log(f"FULL-ROUTE (absorption, any B-ordering) FAILURES among strict failures: {len(route_fail)}")
    for r in sorted(route_fail, key=key)[:25]:
        log(f"  p={r['p']} A={r['A']} C={r['C']} k={r['k']} m={r['m']}")
    log(f"total time {time.time() - T0:.1f}s")
    log("Strict failures with B having zsf>=k+1 (so (ii)+(iv) not the obstruction alone):",
        sum(1 for r in failures if r['max_zsf'] >= r['k'] + 1))
    log("Strict failures by m (excluding m=0):", sorted(Counter(r['m'] for r in failures if r['m']).items()))
    with open(logfile, "w") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
