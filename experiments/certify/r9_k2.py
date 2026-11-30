"""R(9) K=2 instance (pairs only) with strong solvers and lower-shadow packing cardinality constraints."""
import itertools, sys, time
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
exec(open('bo_fast.py').read().split("witness=[]")[0].replace("n=int(sys.argv[1]); Kmax=int(sys.argv[2])","n=9; Kmax=2"))
pool=IDPool(start_from=len(splits)+1)
pairs=[(sid[a],sid[b]) for a,b in itertools.combinations(splits,2) if forces((a,b))]
print("forcing pairs:",len(pairs),flush=True)
# lower-shadow packing: each k-set T is "used" by at most one oriented side X with T in B^-(X)
use={}
for S in splits:
    for X in (S, frozenset(range(n))-S):
        for T in [X]+[X-{i} for i in X]:
            use.setdefault(T,set()).add(sid[S])
card=[]
for T,vs in use.items():
    if len(vs)>1:
        enc=CardEnc.atmost(lits=sorted(vs),bound=1,vpool=pool,encoding=EncType.seqcounter); card+=enc.clauses
print("packing clauses:",len(card),flush=True)
name=sys.argv[1]
s=Solver(name=name)
for c in clauses: s.add_clause(c)
for a,b in pairs: s.add_clause([-a,-b])
for c in card: s.add_clause(c)
t0=time.time(); r=s.solve(); print(f"solver {name}: K=2 SAT={r} ({time.time()-t0:.0f}s)",flush=True)
if r:
    m=s.get_model(); fam=[splits[v-1] for v in m if 0<v<=len(splits)]
    print("covering pair-free family size",len(fam),flush=True)
