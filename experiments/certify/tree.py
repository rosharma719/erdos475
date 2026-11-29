"""Torsion-correct certification of Graham's conjecture for zero-sum sets of fixed size n.
Coordinates a_1..a_{n-1}; a_0 = -(a_1+...+a_{n-1}).  Rows: 0/1 vectors of zero-sum cyclic intervals (complement if interval contains index 0).
Tree: at node L (list of rows), if a 'bad' vector (forcing a_i=0, a_i=a_j, a_0=0, a_0=a_i) lies in span_Q(L) the node closes, except at primes
dividing the denominators of every closing certificate.  Otherwise pick a cyclic order none of whose proper intervals lies in span_Q(L) and branch
on its intervals (any counterexample makes one vanish; valid at every prime).  Output: union of exceptional primes over all leaves."""
import sys, itertools, random, time
from fractions import Fraction
from math import gcd
from functools import reduce
import sympy
n=int(sys.argv[1]); k=n-1
def rref(rows):
    M=[list(map(Fraction,r)) for r in rows]; piv=[]; R=[]
    for r in M:
        r=r[:]
        for (c,pr) in zip(piv,R):
            if r[c]!=0:
                f=r[c]; r=[a-f*b for a,b in zip(r,pr)]
        nz=next((i for i,x in enumerate(r) if x!=0),None)
        if nz is None: continue
        f=r[nz]; r=[x/f for x in r]
        # eliminate from previous
        R=[[a-pr2[nz]*b for a,b in zip(pr2,r)] if pr2[nz]!=0 else pr2 for pr2 in R]
        R.append(r); piv.append(nz)
    order=sorted(range(len(piv)),key=lambda i:piv[i])
    return [piv[i] for i in order],[R[i] for i in order]
def in_span(piv,R,v):
    r=list(map(Fraction,v))
    for c,pr in zip(piv,R):
        if r[c]!=0:
            f=r[c]; r=[a-f*b for a,b in zip(r,pr)]
    return all(x==0 for x in r)
def bad_vectors():
    out=[]
    for i in range(k):
        e=[0]*k; e[i]=1; out.append(tuple(e))
    for i,j in itertools.combinations(range(k),2):
        e=[0]*k; e[i]=1; e[j]=-1; out.append(tuple(e))
    out.append(tuple([1]*k))                       # a_0 = 0
    for i in range(k):
        e=[1]*k; e[i]=2; out.append(tuple(e))       # a_0 = a_i  <=> sum + a_i = 0
    return out
BAD=bad_vectors()
def certificate_primes(rows,v):
    """primes p such that v may fail to be in span_Fp(rows): primes dividing denominators of a rational solution using an independent row subset,
    refined by trying several subsets (intersection)."""
    M=sympy.Matrix(rows).T  # k x r
    best=None
    idx=list(range(len(rows)))
    tries=[idx]+[random.sample(idx,len(idx)) for _ in range(3)]
    for order in tries:
        sel=[]; 
        for i in order:
            cand=sel+[i]
            if sympy.Matrix([rows[j] for j in cand]).rank()==len(cand): sel=cand
        A=sympy.Matrix([rows[j] for j in sel]).T
        sol=A.solve_least_squares(sympy.Matrix(v)) if A.shape[0]!=A.shape[1] else A.solve(sympy.Matrix(v))
        den=reduce(lambda a,b:a*b//gcd(a,b),[int(sympy.fraction(x)[1]) for x in sol],1)
        ps=set(sympy.primefactors(den))
        best=ps if best is None else best&ps
        if not best: break
    return best
def intervals(order):
    rows=set()
    for L in range(2,n-1):
        for s in range(n):
            idxs=[order[(s+t)%n] for t in range(L)]
            if 0 in idxs: idxs=[i for i in range(n) if i not in idxs]
            r=[0]*k
            for i in idxs: r[i-1]=1
            rows.add(tuple(r))
    return rows
def avoiding_order(piv,R,tries=4000):
    idx=list(range(1,n))
    # DFS with pruning on linear intervals, then check cyclic wrap intervals
    best=None
    def ok_seq(seq):
        # check intervals fully inside seq (no wrap) of length 2..n-2 not containing index 0 issue handled by complement
        L=len(seq)
        for a in range(L):
            for b in range(a+2,L+1):
                if b-a>n-2: continue
                if b==L and a<=L-2:
                    idxs=seq[a:b]
                    if 0 in idxs: idxs=[i for i in range(n) if i not in idxs]
                    r=[0]*k
                    for i in idxs: r[i-1]=1
                    if in_span(piv,R,r): return False
        return True
    found=None
    def dfs(seq,rem):
        nonlocal found
        if found: return
        if not rem:
            if all(not in_span(piv,R,r) for r in intervals(seq)): found=seq[:]
            return
        cand=list(rem); random.shuffle(cand)
        for x in cand:
            seq.append(x)
            if ok_seq(seq): dfs(seq,rem-{x})
            seq.pop()
            if found: return
    dfs([0],set(idx))
    return found
memo={}
stats={'nodes':0,'leaves':0,'stuck':0}
exceptional={}
def node(rows):
    piv,R=rref(rows) if rows else ([],[])
    key=tuple(tuple(r) for r in R)
    if key in memo: return
    memo[key]=True; stats['nodes']+=1
    closing=[v for v in BAD if in_span(piv,R,v)]
    if closing:
        stats['leaves']+=1
        basis=[tuple(int(x) for x in r) for r in rows]
        ex=None
        for v in closing:
            ps=certificate_primes([list(r) for r in rows],list(v))
            ex=ps if ex is None else ex&ps
            if not ex: break
        for p in ex: exceptional[p]=exceptional.get(p,0)+1
        return
    order=avoiding_order(piv,R)
    if order is None:
        stats['stuck']+=1; print("STUCK node (no avoiding order) rows:",rows,flush=True); return
    for r in sorted(intervals(order)):
        node(rows+[list(r)])
t0=time.time(); random.seed(1)
node([])
print(f"n={n}: nodes {stats['nodes']}, leaves {stats['leaves']}, stuck {stats['stuck']}, exceptional primes (prime: #leaves) {dict(sorted(exceptional.items()))}  ({time.time()-t0:.0f}s)")
