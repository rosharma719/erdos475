import itertools, sympy, math
from sympy.polys.matrices import DomainMatrix
from sympy import GF, QQ
def ranks(A,p,root_deleted):
    n=len(A); rows=[]
    for k in range(1,n+1):
        for S in itertools.combinations(range(n),k):
            if sum(A[i] for i in S)%p: continue
            if root_deleted:
                if n-1 in S: continue
                rows.append([1 if i in S else 0 for i in range(n-1)])
            else: rows.append([1 if i in S else 0 for i in range(n)])
    M=DomainMatrix.from_Matrix(sympy.Matrix(rows))
    return M.convert_to(QQ).rank(), M.convert_to(GF(p)).rank()
for p,A in ((11,[9,4,7,5,3,8,6,2]),(13,[9,3,12,10,4,8,1,7,11]),(17,[6,8,12,9,11,7,13,4,15]),(19,[17,15,8,9,11,1,7,14,13]),(13,[1,2,3,4,5,6,7,11])):
    print(p,A,"full (r,s)",ranks(A,p,False),"root-deleted (r,s)",ranks(A,p,True),"n-2 =",len(A)-2)
s=[1,2,3,4,5,7,11,6]; v=[0]
for x in s[:-1]: v.append((v[-1]+x)%13)
print("ordering (1,2,3,4,5,7,11,6) mod 13 vertices",v,"distinct",len(set(v))==8)
for n in (10,20,40,80):
    print("n",n,"linear lower bound on s:",round(n/2-1+(n-1)*math.log(2)/math.log(n+1),2))
