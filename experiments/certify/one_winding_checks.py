import itertools, random, sympy
from math import comb, log
from sympy.polys.matrices import DomainMatrix
from sympy import GF, QQ
def mu_formula(x,p):
    r=sorted(v%p for v in x); j=sum(r)//p
    return sum(r[:len(r)-j])
def mu_brute(x,p):
    n=len(x); best=None
    for t in itertools.product((-1,0,1),repeat=n):   # z_i = r_i - p t_i, t_i in {-1,0,1} (wider than needed)
        z=[(v%p)-p*ti for v,ti in zip(x,t)]
        if sum(z)!=0: continue
        T=sum(v for v in z if v>0)
        best=T if best is None else min(best,T)
    return best
random.seed(1); bad=0; tot=0
for p in (7,11,13):
    for _ in range(200):
        n=random.randint(3,7); x=[random.randrange(p) for _ in range(n-1)]; x.append((-sum(x))%p)
        tot+=1; bad+= mu_formula(x,p)!=mu_brute(x,p)
print(f"Theorem 31 canonical lift: {tot} random vectors, mismatches vs brute force: {bad}")
p=17; A=[3,4,6,9,10,11,12,14,16]; print("sum mod 17:",sum(A)%p)
mus=[(lam,mu_formula([lam*a for a in A],p)) for lam in range(1,p)]; m=min(v for _,v in mus)
print("min over dilations of mu:",m,"attained at",[l for l,v in mus if v==m])
o=[11,4,9,6,12,14,16,10,3]; v=[0];s=0
for x in o[:-1]: s=(s+x)%p; v.append(s)
print("ordering vertices",v,"distinct:",len(set(v))==9,"same set:",sorted(o)==sorted(A))
for p in (11,13):
    A=list(range(1,p)); n=len(A); rows=[[1]*n]
    for r in range(2,n-1):
        for S in itertools.combinations(range(n),r):
            if sum(A[i] for i in S)%p==0: rows.append([1 if i in S else 0 for i in range(n)])
    M=sympy.Matrix(rows)
    rq=DomainMatrix.from_Matrix(M).convert_to(QQ).rank(); rp=DomainMatrix.from_Matrix(M).convert_to(GF(p)).rank()
    print(f"p={p}: F_p^x zero-sum family rank over Q {rq}/{n}, over F_p {rp} (kernel dim {n-rp}); mu = {min(mu_formula([l*a for a in A],p) for l in range(1,p))} vs (p^2-1)/8 = {(p*p-1)//8}")
n,p=16,17; val=comb(p+n-1,n-1)-n+1; import math
print("simplex packing n=16,p=17: r <=", n-1-math.ceil(math.log(val)/math.log(p)))
