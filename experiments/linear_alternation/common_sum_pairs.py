import itertools, sympy
from sympy.polys.matrices import DomainMatrix
from sympy import GF, QQ
def construct(p,ds):
    ds=sorted(ds); odd=ds[0::2]; even=ds[1::2]
    seq=[]
    for d in odd: seq+= [(-d)%p,(1+d)%p]
    for d in reversed(even): seq+= [(1+d)%p,(-d)%p]
    return seq
def ok_incl0(seq,p):
    ps=[0]; s=0
    for a in seq: s=(s+a)%p; ps.append(s)
    return len(set(ps))==len(ps)
def ok_nonempty(seq,p):
    ps=[]; s=0
    for a in seq: s=(s+a)%p; ps.append(s)
    return len(set(ps))==len(ps)
bad=0; tot=0; badx=0; totx=0
for p in sympy.primerange(5,38):
    h=(p-1)//2
    params=list(range(1,h))
    for r in range(1,len(params)+1):
        for ds in itertools.combinations(params,r):
            seq=construct(p,ds); tot+=1
            if not ok_incl0(seq,p): bad+=1
            if p<=23:
                used=set(seq)
                for x in range(1,p):
                    if x in used: continue
                    totx+=1
                    if not ok_nonempty([x]+seq,p): badx+=1
print(f"paired sets, primes 5..37: {tot} parameter sets, failures (incl. initial 0) = {bad}")
print(f"with one unpaired element, primes 5..23: {totx} cases, failures = {badx}")
# F_23 example
p=23; ds=(1,2,3,5,7,8,10); seq=construct(p,ds)
ps=[0]; s=0
for a in seq: s=(s+a)%p; ps.append(s)
print("F_23 example partial sums:",ps)
A=sorted(set(seq)); k=len(A); rows=[]
for rr in range(1,k):
    for S in itertools.combinations(range(k),rr):
        if sum(A[i] for i in S)%p==0: rows.append([1 if i in S else 0 for i in range(k)])
M=sympy.Matrix(rows)
print("zero-sum rows",len(rows),"rank Q",DomainMatrix.from_Matrix(M).convert_to(QQ).rank(),"rank F_23",DomainMatrix.from_Matrix(M).convert_to(GF(p)).rank())
