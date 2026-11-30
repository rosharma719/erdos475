"""Check C_m = R_m[v]/(v^2+Sv+T), R_m = Z[x_1..x_r]/(h_3..h_m), r=m-2, via: content of (S A_m F_{m-1}, S B_m F_{m-1}) in R_m equals gamma_m."""
import sys, time, math
from functools import lru_cache, reduce
from itertools import combinations_with_replacement
m=int(sys.argv[1]); r=m-2
def hm(k,start):
    out=[]
    for c in combinations_with_replacement(range(start,r),k):
        e=[0]*r
        for v in c: e[v]+=1
        out.append(tuple(e))
    return out
HC={}
@lru_cache(maxsize=None)
def red(mono):   # Groebner basis h_{2+i}(x_i..x_r), i=1..r (0-based i: leading x_i^{i+3})
    for i in range(r):
        b=i+3
        if mono[i]>=b:
            base=list(mono); base[i]-=b; res={}
            for t in range(b):   # x_i^b = -sum_{t<b} x_i^t h_{b-t}(x_{i+1}..x_r)
                for e in HC.setdefault((b-t,i+1),hm(b-t,i+1)):
                    nm=[a+c for a,c in zip(base,e)]; nm[i]+=t
                    for kk,vv in red(tuple(nm)).items(): res[kk]=res.get(kk,0)-vv
            return {k:v for k,v in res.items() if v}
    return {mono:1}
def add(P,Q,s=1):
    o=dict(P)
    for k,v in Q.items(): o[k]=o.get(k,0)+s*v
    return {k:v for k,v in o.items() if v}
def mul(P,Q):
    out={}
    for a,c in P.items():
        for b,d in Q.items():
            for kk,vv in red(tuple(x+y for x,y in zip(a,b))).items(): out[kk]=out.get(kk,0)+c*d*vv
    return {k:v for k,v in out.items() if v}
def lin(idx):
    out={}
    for i in idx:
        e=[0]*r; e[i]=1; out[tuple(e)]=1
    return out
one={tuple([0]*r):1}
S=lin(range(r)); T={}
for c in combinations_with_replacement(range(r),2):
    e=[0]*r
    for v in c: e[v]+=1
    T[tuple(e)]=T.get(tuple(e),0)+1
# F_{m-1}: intervals 1<=i<j<=m-2, (i,j)!=(1,m-2), variables x_1..x_{m-2}=x_1..x_r
F=one
for i in range(1,m-1):
    for j in range(i+1,m-1):
        if (i,j)==(1,m-2): continue
        F=mul(F,lin(range(i-1,j)))
A,B=one,{}
for i in range(1,r):
    Ei=lin(range(i))
    A,B=add(mul(Ei,A),mul(T,B),-1), add(A,mul(add(Ei,S,-1),B))
X=mul(mul(S,A),F); Y=mul(mul(S,B),F)
g=reduce(math.gcd,[abs(v) for v in list(X.values())+list(Y.values())],0)
print(f"m={m}: content of (S A F_(m-1), S B F_(m-1)) in R_m = {g}; terms {len(X)}+{len(Y)}")
