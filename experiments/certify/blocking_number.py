"""Blocking number beta(B,d): min |F| (F avoids 0,d) hitting the vertex set of every simple ordering of B that starts with d.
Exhaustive for small p; compares beta with m=|B| and with the minimum atom size k of the ambient structure."""
import itertools, sys, time
from collections import Counter
def simple_vsets(B,d,p):
    rest=[x for x in B if x!=d]; out=set()
    for perm in itertools.permutations(rest):
        s=(d,)+perm; v=0; seen={0}; ok=True
        for x in s[:-1]:
            v=(v+x)%p
            if v in seen: ok=False; break
            seen.add(v)
        if ok: out.add(frozenset(seen-{0,d%p}))
    return list(out)
def min_hitting(sets,universe):
    if not sets: return 0
    for f in range(1,len(universe)+1):
        for F in itertools.combinations(universe,f):
            Fs=set(F)
            if all(S&Fs for S in sets): return f
    return None
for p in (11,13):
    t0=time.time(); stats=Counter(); worst={}
    for m in range(3,8):
        for B in itertools.combinations(range(1,p),m):
            if sum(B)%p: continue
            for d in B:
                vs=simple_vsets(B,d,p)
                if not vs: stats['no simple order from d']+=1; continue
                U=sorted(set().union(*vs))
                b=min_hitting(vs,U)
                stats[(m,b)]+=1
                worst[m]=min(worst.get(m,99),b)
    print(f"p={p}: min beta by m: {dict(sorted(worst.items()))}; distribution (m,beta)->count: {dict(sorted((k,v) for k,v in stats.items() if isinstance(k,tuple)))}; other: {stats['no simple order from d']} ({time.time()-t0:.0f}s)",flush=True)
