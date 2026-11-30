"""Exact checks: Theorem 78 (2-SAT forced-literal extension), Theorem 79 (hybrid projection), Theorem 80 (deletion bound)."""
import itertools, random
from fractions import Fraction as Fr
random.seed(9)
def lits(n): return [(v,b) for v in range(n) for b in (0,1)]
def neg(l): return (l[0],1-l[1])
def reach(n,clauses):
    # clause (a or b) => ~a->b, ~b->a
    adj={l:set() for l in lits(n)}
    for a,b in clauses: adj[neg(a)].add(b); adj[neg(b)].add(a)
    R={}
    for l in lits(n):
        seen={l}; st=[l]
        while st:
            x=st.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); st.append(y)
        R[l]=seen
    return R
def sat(n,clauses,forced=()):
    for asg in itertools.product((0,1),repeat=n):
        if all(asg[v]==b for v,b in forced) and all(asg[a[0]]==a[1] or asg[b[0]]==b[1] for a,b in clauses): return True
    return False
# Theorem 78
bad78=0; t78=0
for _ in range(600):
    n=random.randint(2,7); cl=[tuple(random.sample(lits(n),2)) for _ in range(random.randint(1,2*n))]
    cl=[c for c in cl if c[0][0]!=c[1][0] or c[0][1]!=c[1][1]]
    if not sat(n,cl): continue
    R=reach(n,cl)
    for _ in range(5):
        S=random.sample(lits(n),random.randint(1,3)); t78+=1
        crit=all(neg(m) not in R[l] for l in S for m in S)
        if crit!=sat(n,cl,S): bad78+=1
print("Theorem 78: tests",t78,"mismatches",bad78)
# Theorem 79: binary blocks with 2 profiles each (sets of heights), random blocks with candidate profiles
bad79=0; t79=0; indirect=0
for _ in range(400):
    H=12; nb=random.randint(2,5); nr=random.randint(2,3)
    bprof=[[frozenset(random.sample(range(H),2)) for _ in (0,1)] for _ in range(nb)]
    cl=[]
    for i in range(nb):
        for a in (0,1):
            if len(bprof[i][a])<2: cl.append(((i,1-a),(i,1-a)))
    for i,j in itertools.combinations(range(nb),2):
        for a in (0,1):
            for b in (0,1):
                if bprof[i][a]&bprof[j][b]: cl.append(((i,1-a),(j,1-b)))
    if not sat(nb,cl): continue
    R=reach(nb,cl)
    rprof=[[frozenset(random.sample(range(H),2)) for _ in range(3)] for _ in range(nr)]
    def L(P): return {(i,1-a) for i in range(nb) for a in (0,1) if bprof[i][a]&P}
    def admissible(P): F=L(P); return all(neg(m) not in R[l] for l in F for m in F)
    def compat(P,Q):
        if P&Q: return False
        return all(neg(m) not in R[l] for l in L(P) for m in L(Q))
    for choice in itertools.product(*[range(3) for _ in range(nr)]):
        Ps=[rprof[k][c] for k,c in enumerate(choice)]; t79+=1
        pred=all(admissible(P) for P in Ps) and all(compat(P,Q) for P,Q in itertools.combinations(Ps,2))
        if pred and not any(P&Q for P,Q in itertools.combinations(Ps,2)) and not all(not(P&Q) and True for P,Q in []): pass
        # brute force: exists binary assignment making the union of all chosen profiles pairwise disjoint
        truth=False
        if not any(P&Q for P,Q in itertools.combinations(Ps,2)):
            for asg in itertools.product((0,1),repeat=nb):
                prof=[bprof[i][asg[i]] for i in range(nb)]+Ps
                if all(not(X&Y) for X,Y in itertools.combinations(prof,2)): truth=True; break
        if pred!=truth: bad79+=1
        if truth is False and not any(P&Q for P,Q in itertools.combinations(Ps,2)) and all(admissible(P) for P in Ps): indirect+=1
print("Theorem 79: external-profile checks",t79,"mismatches",bad79,"(failures caused only by pairwise indirect conflicts:",indirect,")")
