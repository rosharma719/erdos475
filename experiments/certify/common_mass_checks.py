"""Checks for the common-mass / renewal report (Theorems 65-70)."""
import itertools, random, math
from fractions import Fraction as Fr
from math import comb, gcd
from sympy import isprime
exec(open('phase_checks.py').read().split('random.seed(5)')[0])   # phase_walk, collisions, splits_arcs

# (a) injection inequality (3) and rank restriction (7), exact, all subsets E of [1..n], n<=13
viol3=viol7=checks=0; worst=Fr(0)
for n0 in range(2,14):
    for E in itertools.combinations(range(1,n0+1),n0) if False else []: pass
for N in range(2,14):
  for size in range(2,N+1):
    for E in itertools.combinations(range(1,N+1),size):
        if E[-1]!=N: continue
        n=len(E); rank={a:i+1 for i,a in enumerate(E)}; tot=sum(E)
        bysum={}
        for k in range(1,n):
            for S in itertools.combinations(E,k): bysum.setdefault(sum(S),[]).append(S)
        for t,Ss in bysum.items():
            if not 0<t<tot: continue
            checks+=1
            q=sum(Fr(1,comb(n,len(S))) for S in Ss); worst=max(worst,n*q)
            J=Fr(0)
            for S in Ss:
                k=len(S); Sset=set(S)
                L=sum(1 for a in S for c in E if c not in Sset and a<c); R=k*(n-k)-L
                G=Fr(L,k)+Fr(R,n-k); J+=G/comb(n,k)
                if G<Fr(n,6):
                    kk,ranks=(k,[rank[a] for a in S]) if k<=n/2 else (n-k,[rank[c] for c in E if c not in Sset])
                    if not (kk<n/6 and Fr(sum(r-1 for r in ranks),kk*(n-1))>=Fr(5,6)): viol7+=1
            if J>2*(1-q): viol3+=1
print(f"(a) targets checked {checks}; (3) violations {viol3}; rank-restriction (7) violations {viol7}; max n*q = {worst} = {float(worst):.4f}")

# (b) family A_m
for m in (12,24,36,48,60,3660):
    X=m*(m+1)//2; Y=(m+3)*(m+4)//2
    print(f"(b) m={m}: gcd(X,Y)={gcd(X,Y)}",end="")
    if m==3660:
        a=Y//6; b=X//6; r,s=m,m+3
        bound=Fr(729*(r+s)*5,2*r*s)
        print(f"; gcd(a,b)={gcd(a,b)}; first-moment bound {bound} = {float(bound):.4f}; P+N-1 = {a*m+b*(m+3)-1}; 8183599891 prime {isprime(8183599891)}")
    else: print()

# (c) reproduce the 7,323-element certificate by random circular orders + random half-integer phase
import numpy as np
m=3660; X=m*(m+1)//2; Y=(m+3)*(m+4)//2; a=Y//6; b=X//6
U=[a*i for i in range(1,m+1)]; V=[b*j for j in range(1,m+4)]; T=sum(U); assert T==sum(V)
def walk_fast(uo,vo,th2):
    # doubled units; positive boundaries P, negative boundaries Q (shifted), sweep events
    Pb=np.cumsum([0]+uo[:-1])*2; Qb=(np.cumsum([0]+vo[:-1])*2+th2)%(2*T)
    ev=np.concatenate([Pb,Qb]); ev.sort()
    Ps=np.sort(Pb); Qs=np.sort(Qb)
    def nxt(L,x):
        i=np.searchsorted(L,x,side='right'); out=np.where(i<len(L),L[np.minimum(i,len(L)-1)],L[0]+2*T); return out
    return nxt(Ps,ev)-nxt(Qs,ev)
random.seed(1); found=None
for att in range(1,41):
    uo=U[:]; vo=V[:]; random.shuffle(uo); random.shuffle(vo); th2=2*random.randrange(T)+1
    h=walk_fast(uo,vo,th2)
    if len(np.unique(h))==len(h): found=(att,int(h.max()-h.min())//2); break
print("(c) 7323-element set: collision-free phase walk found at attempt",found[0] if found else None,"width",found[1] if found else None,"<= P+N-1 =",a*m+b*(m+3)-1)

# (d) first-moment obstruction: exact E[C] over all circular orders and phases
U=[41,44,45,48,49,52]; V=[42,43,46,47,50,51]; T=sum(U)
tot=Fr(0); cnt=0
for pu in itertools.permutations(U[1:]):
    uo=[U[0]]+list(pu)
    for pv in itertools.permutations(V[1:]):
        vo=[V[0]]+list(pv)
        tot+=Fr(sum(w for _,(d,mu,mv,w) in splits_arcs(uo,vo)),T); cnt+=1
print("(d) exact E[collisions] =",tot/cnt)
s=[41,44,-42,45,-43,48,-46,49,-47,-50,52,-51]; v=[0]
for x in s[:-1]: v.append(v[-1]+x)
print("    ordering vertices",v,"distinct",len(set(v))==12,"width",max(v)-min(v),"W",52+51-1)
