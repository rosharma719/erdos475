import itertools, sympy
from math import gcd
def valid_cycle(seq,p):
    v=[0]; s=0
    for a in seq[:-1]: s=(s+a)%p; v.append(s)
    return len(set(v))==len(seq) and (s+seq[-1])%p==0
def canon(seq):
    n=len(seq); return min(tuple(seq[i:]+seq[:i]) for i in range(n))
def sym_cycle(A,p,a):
    """A=-A, connecting pair {a,-a}: scale so a -> h, build cycle, scale back"""
    h=(p-1)//2; lam=h*pow(a,p-2,p)%p
    B=sorted({(lam*x)%p for x in A})
    reps=sorted({min(x,p-x) for x in B if x not in (h,p-h)},reverse=True)   # d_1>...>d_m in [1,h-1]
    P=[d if i%2==0 else -d for i,d in enumerate(reps)]
    seq=P+[h]+[-x for x in reversed(P)]+[-h]
    inv=pow(lam,p-2,p)
    return [(x*inv)%p for x in seq]
bad=0; tot=0; cnt_bad=0
for p in sympy.primerange(5,32):
    h=(p-1)//2
    for r in range(1,h+1):
        for S in itertools.combinations(range(1,h+1),r):
            A=set(S)|{p-x for x in S}; n=len(A); tot+=1
            cycles=set()
            for a in S:
                c=sym_cycle(A,p,a)
                if sorted(x%p for x in c)!=sorted(A) or not valid_cycle(c,p): bad+=1
                cycles.add(canon(c)); cycles.add(canon(c[::-1]))
            if n>=6 and len(cycles)<n: cnt_bad+=1
print(f"symmetric sets A=-A, primes 5..31: {tot} sets; invalid constructed cycles: {bad}; sets with n>=6 and fewer than n distinct directed cycles: {cnt_bad}")
# coset construction
bad2=0; tot2=0; low=0
for p in sympy.primerange(5,32):
    g=sympy.primitive_root(p)
    for q in sympy.divisors(p-1):
        if q<2 or q==p-1: continue
        H=sorted({pow(g,(p-1)//q*i,p) for i in range(q)})
        gens=[pow(g,(p-1)//q*i,p) for i in range(q) if gcd(i,q)==1]
        for c in range(1,p):
            cH=sorted({(c*x)%p for x in H})
            if cH==H or cH==sorted({(-x)%p for x in H}): continue
            tot2+=1; found=set()
            for lam in gens:
                for b in cH:
                    seq=[]
                    for i in range(q): seq+=[pow(lam,i,p),(pow(lam,i,p)*b)%p]
                    if valid_cycle(seq,p): found.add(canon(seq)); break
            if not found: bad2+=1
            if len(found)<sympy.totient(q): low+=1
print(f"coset unions H u cH (cH != +-H), primes 5..31: {tot2} cases; no cycle found: {bad2}; fewer than phi(q) cycles: {low}")
