import itertools, random, pickle, sys
from fractions import Fraction
from math import gcd, prod
from functools import reduce
import sympy
K=pickle.load(open('kappa_cache.pkl','rb'))
def sgn(p):
    s=1
    for i in range(len(p)):
        for j in range(i+1,len(p)):
            if p[i]>p[j]: s=-s
    return s
def f_res(x):   # residual cycle polynomial (intervals 2<=i<j<=m, (i,j)!=(2,m)), 1-based on tuple x
    m=len(x); r=1
    for i in range(2,m+1):
        for j in range(i+1,m+1):
            if (i,j)==(2,m): continue
            r*=sum(x[k-1] for k in range(i,j+1))
    return r
def P(m,k):
    random.seed(7)
    pts=random.sample(range(-60,60),m)
    while 0 in pts: pts=random.sample(range(-60,60),m)
    D=prod(pts[j]-pts[i] for i in range(m) for j in range(i+1,m))
    ts=list(range(m+1)); vals=[0]*(m+1)
    for p in itertools.permutations(range(m)):
        x=[pts[q] for q in p]; s=sgn(p); fv=f_res(x)
        if fv==0: continue
        for ti,t in enumerate(ts):
            vals[ti]+=s*fv*prod(x[i]+t*x[(i+k)%m] for i in range(m))
    T=sympy.symbols('t')
    poly=sympy.interpolate([(t,sympy.Rational(v,D*m)) for t,v in zip(ts,vals)],T)
    return sympy.Poly(sympy.expand(poly),T)
for m in (range(3,int(sys.argv[1])+1) if __name__=="__main__" else []):
    Pk=P(m,1); c=Pk.all_coeffs()[::-1]
    cont=reduce(gcd,[int(abs(x)) for x in c if x!=0],0)
    lin=c[1] if len(c)>1 else 0
    print(f"m={m}: P_m,1 coeffs (t^0..) {c}; content {cont}; [t]P = {lin} vs kappa_(m-1,1) = {K[m-1][0] if m-1>=3 else '-'}",flush=True)
