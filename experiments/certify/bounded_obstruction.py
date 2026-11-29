"""Minimal witness size K_n: smallest K such that covering clauses + exclusion of all forcing subfamilies of size <= K is UNSAT (over Q)."""
import itertools, sys, time
from pysat.solvers import Glucose4
from fractions import Fraction
n=int(sys.argv[1]); Kmax=int(sys.argv[2]) if len(sys.argv)>2 else 6
# splits: subsets Z with 2<=|Z|<=n-2, canonical: contain element 0 (complement equivalent)
splits=[frozenset(S) for r in range(2,n-1) for S in itertools.combinations(range(n),r) if 0 in S]
sid={S:i+1 for i,S in enumerate(splits)}
def canon(S):
    S=frozenset(S); return S if 0 in S else frozenset(range(n))-S
clauses=[]
for perm in itertools.permutations(range(1,n)):
    if perm[0]>perm[-1]: continue           # reflection
    order=(0,)+perm; cl=set()
    for L in range(2,n-1):
        for s in range(n):
            cl.add(sid[canon(order[(s+t)%n] for t in range(L))])
    clauses.append(sorted(cl))
# forcing test over Q
def rank(rows):
    M=[list(map(Fraction,r)) for r in rows]; rk=0; cols=len(M[0]) if M else 0
    for c in range(cols):
        piv=next((i for i in range(rk,len(M)) if M[i][c]!=0),None)
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]
        for i in range(len(M)):
            if i!=rk and M[i][c]!=0:
                f=M[i][c]/M[rk][c]; M[i]=[a-f*b for a,b in zip(M[i],M[rk])]
        rk+=1
    return rk
BAD=[tuple(1 if j==i else 0 for j in range(n)) for i in range(n)]+[tuple(1 if t==i else (-1 if t==j else 0) for t in range(n)) for i,j in itertools.combinations(range(n),2)]
ONES=tuple([1]*n)
def forces(fam):
    rows=[ONES]+[tuple(1 if t in S else 0 for t in range(n)) for S in fam]
    r=rank(rows)
    return any(rank(rows+[v])==r for v in BAD)
witness=[]
t0=time.time()
for K in range(1,Kmax+1):
    new=0
    for fam in itertools.combinations(splits,K):
        if any(set(w)<=set(fam) for w in witness): continue
        if forces(fam): witness.append(fam); new+=1
    s=Glucose4()
    for c in clauses: s.add_clause(c)
    for w in witness: s.add_clause([-sid[S] for S in w])
    sat=s.solve()
    print(f"n={n} K={K}: minimal forcing witnesses of size K: {new}; total {len(witness)}; covering+exclusions SAT: {sat}  ({time.time()-t0:.0f}s)",flush=True)
    if not sat: break
