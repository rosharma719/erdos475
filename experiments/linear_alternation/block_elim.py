import itertools, random
from fractions import Fraction
from math import comb
random.seed(2)
def c_formula(m,b): return 0 if (m%2==0 and b%2==1) else comb(m//2,b//2)
def c_integral(m,b):
    a=[Fraction(random.randint(-50,50),random.randint(1,7)) for _ in range(m)]
    while len(set(a))<m: a=[Fraction(random.randint(-50,50),random.randint(1,7)) for _ in range(m)]
    tot=Fraction(0)
    for I in itertools.combinations(range(m),b):
        J=[j for j in range(m) if j not in I]; t=Fraction(1)
        for i in I:
            for j in J: t*=(a[i]+a[j])/(a[i]-a[j])
        tot+=t
    return tot
bad=[]
for m in range(2,11):
    for b in range(1,m):
        ci=c_integral(m,b)
        if ci!=c_formula(m,b): bad.append((m,b,ci,c_formula(m,b)))
print("integration formula = binomial formula for 2<=m<=10, all b:", not bad, bad[:3])
# direct coinvariant check: P_{U,V} = c * prod_{U} x_i^{m-b}, U = last b variables
import sys
sys.argv=['x','4']
exec(open('coinv_content.py').read().split("t0=time.time()")[0].replace("m=int(sys.argv[1])","m=M"),globals()) if False else None
from functools import lru_cache
from itertools import combinations_with_replacement
for M in (4,5,6):
    src=open('coinv_content.py').read().split("t0=time.time()")[0].replace("m=int(sys.argv[1])","m=%d"%M)
    g={}; exec(src,g)
    for b in range(1,M):
        U=list(range(M-b,M)); V=list(range(M-b))
        P={tuple([0]*M):1}
        for i in U:
            for j in V: P=g['mul_linear'](P,[i,j])
        target=tuple([0]*(M-b)+[M-b]*b)
        ok = set(P)<= {target}
        print(f"m={M} b={b}: normal form of P_UV = {P.get(target,0)} * x_U^(m-b) (only that term: {ok}); formula {c_formula(M,b)}")
