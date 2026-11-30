"""Checks for Theorems A/B (characteristic obstruction, sparse relation criterion)."""
import itertools, random
from fractions import Fraction as Fr
from math import comb, factorial
import sympy
from sympy.polys.matrices import DomainMatrix
from sympy import GF, QQ
# Theorem B: Bonferroni lower bound for P(no adjacent inverse pair) with a maximum matching, vs exact probability
def bonf(n):
    m=n//2
    return 1-Fr(2*m,n-1)+Fr(4*comb(m,2),(n-1)*(n-2))-Fr(8*comb(m,3),(n-1)*(n-2)*(n-3))
def exact_no_adjacent(n):
    # labels 0..n-1, pairs (0,1),(2,3),...; cyclic orders with 0 fixed first
    m=n//2; pairs={frozenset((2*i,2*i+1)) for i in range(m)}; good=tot=0
    for perm in itertools.permutations(range(1,n)):
        s=(0,)+perm; tot+=1
        if not any(frozenset((s[i],s[(i+1)%n])) in pairs for i in range(n)): good+=1
    return Fr(good,tot)
print("Thm B: n | Bonferroni bound | closed form (even n) | exact (n<=9) | >= 1/4")
for n in range(6,21):
    b=bonf(n); cf=Fr(2*n*n-11*n+18,6*(n-1)*(n-3)) if n%2==0 else None
    ex=exact_no_adjacent(n) if n<=9 else None
    print(n,float(b),None if cf is None else (cf==b),None if ex is None else float(ex),b>=Fr(1,4))
# Theorem A consequence: is s <= n-2 always? compute s = rank_Fp of zero-sum incidence matrix for random zero-sum sets
random.seed(1); worst={}
for p in (11,13,17,19):
    for _ in range(300):
        n=random.randint(4,9)
        A=random.sample(range(1,p),n-1); last=(-sum(A))%p
        if last==0 or last in A: continue
        A.append(last)
        rows=[[1 if i in S else 0 for i in range(n)] for k in range(1,n+1) for S in itertools.combinations(range(n),k) if sum(A[i] for i in S)%p==0]
        M=DomainMatrix.from_Matrix(sympy.Matrix(rows))
        r=M.convert_to(QQ).rank(); s=M.convert_to(GF(p)).rank()
        worst[(n)]=max(worst.get(n,(0,0)),(s,r))
        if s>n-2: print("s = n-1 example:",p,A,"r",r,"s",s); break
print("max (s, r) by n:",dict(sorted(worst.items())))
