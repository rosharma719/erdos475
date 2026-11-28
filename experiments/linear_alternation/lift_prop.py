import itertools, sympy
from sympy.polys.matrices import DomainMatrix
from sympy import GF, QQ
p=11; A=list(range(1,11)); k=len(A)
rows=[]
for r in range(1,k):
    for S in itertools.combinations(range(k),r):
        if sum(A[i] for i in S)%p==0:
            rows.append([1 if i in S else 0 for i in range(k)])
M=sympy.Matrix(rows)
print("zero-sum proper subsets:",len(rows))
print("rank over Q:",DomainMatrix.from_Matrix(M).convert_to(QQ).rank()," rank over F_11:",DomainMatrix.from_Matrix(M).convert_to(GF(p)).rank())
# ordering 2^0..2^9
o=[pow(2,j,p) for j in range(10)]; ps=[sum(o[:i+1])%p for i in range(10)]
print("ordering",o,"partial sums",ps,"distinct:",len(set(ps))==10)
print("rank-9 Bezout:",186239*366468+15655*(-4359670))
