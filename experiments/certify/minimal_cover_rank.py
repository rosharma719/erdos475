"""Enumerate inclusion-minimal covering families of splits (small n) and record their rational rank (with all-ones row)."""
import itertools, sys, time, random
from pysat.solvers import Solver
import sympy
n=int(sys.argv[1]); cap=int(sys.argv[2])
splits=[frozenset(S) for r in range(2,n-1) for S in itertools.combinations(range(n),r) if 0 in S]
sid={S:i+1 for i,S in enumerate(splits)}
def canon(S):
    S=frozenset(S); return S if 0 in S else frozenset(range(n))-S
orders=[]
for perm in itertools.permutations(range(1,n)):
    if perm[0]>perm[-1]: continue
    order=(0,)+perm; cl=set()
    for L in range(2,n-1):
        for s in range(n): cl.add(sid[canon(order[(s+t)%n] for t in range(L))])
    orders.append(cl)
def covers(fam):
    ids={sid[S] for S in fam}
    return all(cl & ids for cl in orders)
def rank(fam):
    return sympy.Matrix([[1]*n]+[[1 if t in S else 0 for t in range(n)] for S in fam]).rank()
s=Solver(name='cadical195')
for cl in orders: s.add_clause(sorted(cl))
stats={}; full=[]; t0=time.time(); count=0
random.seed(0)
while count<cap and s.solve():
    m=s.get_model(); fam=[splits[v-1] for v in m if 0<v<=len(splits)]
    random.shuffle(fam)
    for S in list(fam):           # shrink to inclusion-minimal
        trial=[T for T in fam if T!=S]
        if covers(trial): fam=trial
    r=rank(fam); stats[r]=stats.get(r,0)+1; count+=1
    if r==n and len(full)<3: full.append(sorted(sorted(S) for S in fam))
    s.add_clause([-sid[S] for S in fam])   # block this minimal cover (and supersets)
print(f"n={n}: minimal covers found {count} ({'exhausted' if count<cap else 'capped'}); rank distribution {dict(sorted(stats.items()))} ({time.time()-t0:.0f}s)")
for f in full: print("  full-rank minimal cover:",f)
