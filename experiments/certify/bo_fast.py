"""R(n) with fast exact forcing test: rank mod P=2^61-1 (exact: all relevant minors are tiny binary determinants)."""
import itertools, sys, time
from pysat.solvers import Glucose4
n=int(sys.argv[1]); Kmax=int(sys.argv[2]); P=(1<<61)-1
splits=[frozenset(S) for r in range(2,n-1) for S in itertools.combinations(range(n),r) if 0 in S]
sid={S:i+1 for i,S in enumerate(splits)}
def canon(S):
    S=frozenset(S); return S if 0 in S else frozenset(range(n))-S
clauses=[]
for perm in itertools.permutations(range(1,n)):
    if perm[0]>perm[-1]: continue
    order=(0,)+perm; cl=set()
    for L in range(2,n-1):
        for s in range(n): cl.add(sid[canon(order[(s+t)%n] for t in range(L))])
    clauses.append(sorted(cl))
def rank(rows):
    M=[r[:] for r in rows]; rk=0
    for c in range(n):
        piv=next((i for i in range(rk,len(M)) if M[i][c]%P),None)
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]; inv=pow(M[rk][c],P-2,P)
        for i in range(len(M)):
            if i!=rk and M[i][c]%P:
                f=M[i][c]*inv%P; M[i]=[(a-f*b)%P for a,b in zip(M[i],M[rk])]
        rk+=1
    return rk
BAD=[[1 if j==i else 0 for j in range(n)] for i in range(n)]+[[1 if t==i else (P-1 if t==j else 0) for t in range(n)] for i,j in itertools.combinations(range(n),2)]
vec={S:[1 if t in S else 0 for t in range(n)] for S in splits}
ONES=[1]*n
def forces(fam):
    # signature shortcut: a coordinate can appear in a forced vector only if its signature class is a singleton
    sig={}
    for t in range(n): sig.setdefault(tuple(t in S for S in fam),[]).append(t)
    singles=[c[0] for c in sig.values() if len(c)==1]
    if not singles: return False
    rows=[ONES]+[vec[S] for S in fam]; r=rank(rows)
    for i in singles:
        if rank(rows+[BAD[i]])==r: return True
    for i,j in itertools.combinations(sorted(singles),2):
        v=[0]*n; v[i]=1; v[j]=P-1
        if rank(rows+[v])==r: return True
    return False
witness=[]; wsets=set(); t0=time.time()
for K in range(1,Kmax+1):
    new=0
    for fam in itertools.combinations(splits,K):
        fs=set(fam)
        if K>1 and any(frozenset(sub) in wsets for k2 in range(2,K) for sub in itertools.combinations(fam,k2)): continue
        if forces(fam): witness.append(fam); wsets.add(frozenset(fam)); new+=1
    s=Glucose4()
    for c in clauses: s.add_clause(c)
    for w in witness: s.add_clause([-sid[S] for S in w])
    sat=s.solve()
    print(f"n={n} K={K}: minimal forcing witnesses of size K: {new}; covering clauses {len(clauses)}; SAT: {sat} ({time.time()-t0:.0f}s)",flush=True)
    if not sat: break
