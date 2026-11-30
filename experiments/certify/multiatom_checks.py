"""Checks for multi-atom absorption (Lemma 133-135, Theorem 136/137 end-to-end, array example)."""
import itertools, random
from functools import lru_cache
exec(open('two_atom_checks.py').read().split('# explicit instance')[0])
src=open('two_atom_checks.py').read()
exec('def is_ap'+src.split('def is_ap')[1].split('# Lemma 129 random test')[0])
exec('def min_zero_size'+src.split('def min_zero_size')[1].split('random.seed(7)')[0])
random.seed(11)
# Lemma 133 (pure combinatorics)
bad=0; tests=0
for _ in range(3000):
    t=random.randint(2,5); sizes=[random.randint(2,4) for _ in range(t)]
    labels=[(g,i) for g in range(t) for i in range(sizes[g])]
    pre=[(0,0)]+[(g,0) for g in range(1,t)]+[(0,1)]
    rest=[x for x in labels if x not in pre]; random.shuffle(rest); cyc=pre+rest; n=len(cyc)
    tests+=1
    for r in range(1,t):
        for U in itertools.combinations(range(t),r):
            mem=[x[0] in U for x in cyc]
            trans=sum(mem[i]!=mem[(i+1)%n] for i in range(n))
            if trans<=2: bad+=1
print("Lemma 133: random completions",tests,"proper group-unions appearing as intervals:",bad)
# Lemma 134
bad=0; tests=0
for _ in range(4000):
    p=random.choice([31,37,41,43,47]); k=random.randint(4,8)
    F=random.sample(range(p),k)
    if is_ap(F,p): continue
    H=random.sample([x for x in range(1,p)],random.randint(k-1,k))
    tests+=1
    hs=[h for h in range(p) if all((h+x)%p in F for x in H)]
    if len(hs)>1: bad+=1
print("Lemma 134: tests",tests,"with >1 deficient translate:",bad)
# Theorem 135 brute force
bad=0; tests=0
for _ in range(6000):
    p=random.choice([29,31,37,41]); k=random.randint(3,6)
    F=set(random.sample(range(p),k)); z=random.randrange(p); h=random.randrange(p)
    pool=list(range(1,p)); random.shuffle(pool)
    sE=random.randint(k,k+2); sG=random.randint(k,k+2)
    E=pool[:sE]; G=pool[sE:sE+sG]
    cond1 = len(E)+len(G)>=2*k+3
    cond2 = len(E)+len(G)>=2*k and not ((len(E)==k and is_ap(E,p)) or (len(G)==k and is_ap(G,p)))
    if not (cond1 or cond2): continue
    tests+=1
    ok=any(((h+x)%p not in F) and ((h+x+y)%p not in F) and ((h+x+y)%p!=z) for X,Y in ((E,G),(G,E)) for x in X for y in Y)
    if not ok: bad+=1
print("Theorem 135: tests",tests,"no valid two-step choice:",bad)
# array example
Arr=[1,3,-4,8,20,-28,-9,-23,32]
rows=[Arr[0:3],Arr[3:6],Arr[6:9]]; cols=[Arr[0::3],Arr[1::3],Arr[2::3]]
zs=[S for k in range(1,9) for S in itertools.combinations(Arr,k) if sum(S)==0]
classes=len({tuple(x in S for S in zs) for x in Arr})
print("array: rows/cols zero",[sum(r) for r in rows+cols],"distinct |x|",len({abs(x) for x in Arr})==9,"membership classes",classes)
# End-to-end Theorem 136/137 (Case I) on random instances
def rand_atom(p,size,avoid):
    while True:
        xs=random.sample([x for x in range(1,p) if x not in avoid],size-1); last=(-sum(xs))%p
        if last==0 or last in xs or last in avoid: continue
        S=xs+[last]
        if min_zero_size(S,p)==size: return S
def construct(C,groups,p):
    k=len(C); B=[x for g in groups for x in g]
    for G0i in range(len(groups)):
        G0=groups[G0i]; others=[g for i,g in enumerate(groups) if i!=G0i]
        for d in G0:
            order=build_C_order(C,d,p)
            if order is None: continue
            ws=[sum(order[:j])%p for j in range(1,k)]; F=set(ws)|{(ws[-1]+d)%p}
            # prefix search: d, one rep from each other group (any order), then e in G0\{d}; vertices avoid F
            def pref(h,used,rem_groups):
                if not rem_groups:
                    for e in G0:
                        if e==d or e in used: continue
                        nh=(h+e)%p
                        if nh in F: continue
                        yield used+[e], nh
                    return
                for gi,g in enumerate(rem_groups):
                    for x in g:
                        nh=(h+x)%p
                        if nh in F: continue
                        yield from pref(nh,used+[x],rem_groups[:gi]+rem_groups[gi+1:])
            for prefix,h in pref(d%p,[d],others):
                rem=frozenset(x for x in B if x not in prefix)
                @lru_cache(None)
                def comp(rem):
                    if not rem: return ()
                    hh=(-sum(rem))%p
                    for r in rem:
                        nh=(hh+r)%p
                        if len(rem)>1 and nh in F: continue
                        c=comp(rem-{r})
                        if c is not None: return (r,)+c
                    return None
                c=comp(rem)
                if c is None: continue
                seqB=prefix+list(c)
                return order[:-1]+[d,order[-1]]+seqB[1:]
    return None
tests=fails=0
for _ in range(400):
    p=random.choice([211,223,227,229,233]); k=3
    C=rand_atom(p,k,set()); groups=[]; used=set(C)
    for _ in range(random.randint(2,3)):
        g=rand_atom(p,random.randint(3,4),used); groups.append(g); used|=set(g)
    A=C+[x for g in groups for x in g]
    if min_zero_size(A,p)!=k: continue
    B=[x for g in groups for x in g]
    # B's zero-sum subsets must be exactly unions of groups
    okstruct=True
    for r in range(1,len(B)):
        for S in itertools.combinations(B,r):
            if sum(S)%p==0 and not all(set(g)<=set(S) or not set(g)&set(S) for g in groups): okstruct=False; break
        if not okstruct: break
    if not okstruct: continue
    tests+=1; seq=construct(C,groups,p)
    if seq is None: fails+=1; continue
    v=[0]
    for x in seq[:-1]: v.append((v[-1]+x)%p)
    if sorted(seq)!=sorted(A) or len(set(v))!=len(v) or sum(seq)%p: fails+=1
print("Theorem 136/137 end-to-end: instances",tests,"failures",fails)
