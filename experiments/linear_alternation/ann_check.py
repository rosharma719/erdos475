"""Check Ann(P_B) = (Q_B) [m even] / (v Q_B) [m odd] in C_m mod p, P_B = prod_{i in B}(x_i+v), Q_B complementary over i<m, v=x_m."""
import sys, itertools
from functools import lru_cache
from itertools import combinations_with_replacement
p=int(sys.argv[1]) if len(sys.argv)>1 else 101
def setup(m):
    def hmon(k,start):
        out=[]
        for c in combinations_with_replacement(range(start,m),k):
            e=[0]*m
            for v in c: e[v]+=1
            out.append(tuple(e))
        return out
    HC={}
    @lru_cache(maxsize=None)
    def red(mono):
        for k in range(m):
            if mono[k]>=k+1:
                base=list(mono); base[k]-=k+1; res={}
                for j in range(k+1):
                    for e in HC.setdefault((k+1-j,k+1),hmon(k+1-j,k+1)):
                        nm=[a+b for a,b in zip(base,e)]; nm[k]+=j
                        for kk,vv in red(tuple(nm)).items(): res[kk]=(res.get(kk,0)-vv)%p
                return {a:b for a,b in res.items() if b}
        return {mono:1}
    basis={}
    for a in itertools.product(*[range(k+1) for k in range(m)]):
        basis.setdefault(sum(a),[]).append(tuple(a))
    return red,basis
def mul(P,Q,red):
    out={}
    for a,c in P.items():
        for b,d in Q.items():
            for kk,vv in red(tuple(x+y for x,y in zip(a,b))).items(): out[kk]=(out.get(kk,0)+c*d*vv)%p
    return {k:v for k,v in out.items() if v}
def rank(rows):
    rows=[dict(r) for r in rows if r]; rk=0; piv={}
    for r in rows:
        r=dict(r)
        while r:
            k=max(r)
            if k in piv:
                pr=piv[k]; f=r[k]*pow(pr[k],p-2,p)%p
                for kk,vv in pr.items():
                    r[kk]=(r.get(kk,0)-f*vv)%p
                    if r[kk]==0: del r[kk]
            else:
                piv[k]=r; rk+=1; break
    return rk
def run(m,B):
    red,basis=setup(m); v=m-1   # variable index of x_m ... in this reduction x_1 is most constrained; use v = last variable
    def lin(i): 
        e=[0]*m; e[i]=1; f=[0]*m; f[v]=1; return {tuple(e):1,tuple(f):1}
    one={tuple([0]*m):1}
    PB=one
    for i in B: PB=mul(PB,lin(i),red)
    QB=one
    for i in range(m-1):
        if i not in B: QB=mul(QB,lin(i),red)
    if m%2==1:
        e=[0]*m; e[v]=1; QB=mul(QB,{tuple(e):1},red)
    dP=len(B); dQ=sum(1 for i in range(m-1) if i not in B)+(m%2)
    ok=True
    maxdeg=m*(m-1)//2
    for d in range(maxdeg+1):
        mons=basis.get(d,[])
        if not mons: continue
        imgs=[mul({mo:1},PB,red) for mo in mons]
        ker=len(mons)-rank(imgs)
        ideal=rank([mul({mo:1},QB,red) for mo in basis.get(d-dQ,[])]) if d>=dQ else 0
        if ker!=ideal: ok=False; print(f"   m={m} B={B} degree {d}: dim ker {ker} vs dim (Q) {ideal}")
    print(f"m={m}, B={B}: Ann(P_B) = ({'v' if m%2 else ''}Q_B) in every degree mod {p}: {ok}",flush=True)
for m in (4,5,6):
    for B in ([0],[0,1],[1,2]):
        if max(B)<m-1: run(m,B)
