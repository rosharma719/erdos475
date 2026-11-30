"""Checks for minimum-atom absorption (Theorems 124-132)."""
import itertools, random, sys
from functools import lru_cache
from sympy import isprime
# explicit instance: infer p from the stated vertices
seq=[616159,354972,7296,812791,21576,9678,100746,108042,47916,920833]
p=616159+354972+7296+812791-791215
V=[0]
for x in seq[:-1]: V.append((V[-1]+x)%p)
print("instance: p",p,"prime",isprime(p),"sum",sum(seq)%p,"vertices",V,"distinct",len(set(V))==10)
C=[7296,21576,354972,616159]; B=[9678,47916,100746,108042,812791,920833]
print("  C sum",sum(C)%p,"B sum",sum(B)%p,"stated D_3 in B:",set([100746,108042,920833])<=set(B))
def is_ap(S,p):
    S=list(S); t=len(S)
    if t<=2: return True
    Sset=set(S)
    for a in S:
        for b in S:
            if a==b: continue
            dlt=(b-a)%p
            if {(a+i*dlt)%p for i in range(t)}==Sset: return True
    return False
# Lemma 129 random test
random.seed(3); bad=0; tests=0
for _ in range(3000):
    p0=random.choice([29,31,37,41,43,53]); t=random.randint(4,min(9,(p0-1)//2))
    S=random.sample(range(p0),t-1)
    if is_ap(S,p0): continue
    tests+=1
    comp=[z for z in range(p0) if z not in S and is_ap(S+[z],p0)]
    if len(comp)>1: bad+=1
print("Lemma 129: tests",tests,"sets with >1 progression completion",bad)
# construction test
def min_zero_size(A,p):
    n=len(A)
    for k in range(1,n+1):
        for S in itertools.combinations(A,k):
            if sum(S)%p==0: return k
def build_C_order(C,d,p):
    """backward construction: choose c_k, c_{k-1}=b (b != -2d, -d/2), then extend avoiding AP completions. Return order or None."""
    k=len(C); inv2=pow(2,-1,p)
    for ck in C:
        for b in C:
            if b==ck or b==(-2*d)%p or b==(-d*inv2)%p: continue
            suffix=[b,ck]  # c_{k-1}, c_k
            def W(suf):  # forbidden set for current suffix: w_j for j>=k-len(suf)... compute from suffix
                ws=[]; s=0
                for x in reversed(suf):  # w_{k-1} = -c_k, w_{k-2} = -c_k - c_{k-1}, ...
                    s=(s-x)%p; ws.append(s)
                return set(ws[:len(suf)]) | {(ws[0]+d)%p}
            ok=True
            while len(suffix)<k-1:
                cands=[x for x in C if x not in suffix]
                good=[x for x in cands if not is_ap(W([x]+suffix),p)]
                if not good: ok=False; break
                suffix=[good[0]]+suffix
            if not ok: continue
            rest=[x for x in C if x not in suffix]; order=rest+suffix
            Fs=[W(order[k-l:]) for l in range(3,k+1)]
            if any(is_ap(F,p) for F in Fs if len(F)>=3): continue
            return order
    return None
def find_B_order(B,d,F,p):
    R0=tuple(sorted(x for x in B if x!=d)); n=len(R0)
    @lru_cache(None)
    def ok(rem):  # rem: frozenset remaining; height determined
        if not rem: return True
        h=(-sum(rem))%p
        for r in rem:
            nh=(h+r)%p
            if len(rem)>1 and nh in F: continue
            if ok(rem-{r}): return True
        return False
    return ok(frozenset(R0))
random.seed(7); tests=fails=nobuild=0
for _ in range(20000):
    p0=random.choice([101,103,107,109,113,127,131,137,139,149])
    k=random.randint(3,6); m=random.randint(k,9)
    C=random.sample(range(1,p0),k-1); last=(-sum(C))%p0
    if last==0 or last in C: continue
    C.append(last)
    Bv=random.sample([x for x in range(1,p0) if x not in C],m-1); lb=(-sum(Bv))%p0
    if lb==0 or lb in Bv or lb in C: continue
    Bv.append(lb); A=C+Bv
    if min_zero_size(A,p0)!=k: continue
    if min_zero_size(C,p0)!=k: continue
    d=random.choice(Bv); order=build_C_order(C,d,p0)
    if order is None: nobuild+=1; continue
    ws=[sum(order[:j])%p0 for j in range(1,k)]; F=set(ws)|{(ws[-1]+d)%p0}
    tests+=1
    if not find_B_order(Bv,d,F,p0): fails+=1
print("absorption tests (random p~100-150, k=3..6, m=k..9; B arbitrary, need not be an atom):",tests,"no B-order avoiding F:",fails,"C-order construction failed:",nobuild)
