"""Theorem 66 (as used in Theorems 75-76): for m distinct positive integers B with total M and 0<t<M,
q_B(t) = Pr(a uniform random ordering of B has a prefix of sum t) <= min(1, 27/m).
Exact formula: q_B(t) = sum over subsets S with sum t of 1/C(m,|S|) (distinct same-sum subsets cannot both be prefixes)."""
import itertools, sys, random
from fractions import Fraction as Fr
from math import comb
import numpy as np

def q_all_float(B):
    """float DP: N[k][s] = #k-subsets with sum s; returns array q[s]"""
    m=len(B); M=sum(B)
    N=np.zeros((m+1,M+1)); N[0,0]=1.0
    for a in B:
        N[1:,a:]+=N[:-1,:M+1-a].copy()
    w=np.array([1.0/comb(m,k) for k in range(m+1)])
    return (w[:,None]*N).sum(axis=0), M

def q_exact(B,t):
    m=len(B); M=sum(B)
    # exact DP with Python ints over (k,s) for s<=t
    N=[[0]*(t+1) for _ in range(m+1)]; N[0][0]=1
    for a in B:
        for k in range(m,0,-1):
            row=N[k]; prev=N[k-1]
            for s in range(t,a-1,-1):
                if prev[s-a]: row[s]+=prev[s-a]
    return sum(Fr(N[k][t],comb(m,k)) for k in range(1,m+1))

# 1. small exhaustive: all m-subsets of [1..n]
worst=(0,None,None)
for n in range(2,17):
    for m in range(1,n+1):
        for B in itertools.combinations(range(1,n+1),m):
            q,M=q_all_float(list(B))
            if M<2: continue
            t=int(np.argmax(q[1:M]))+1; r=q[t]*m
            if r>worst[0]: worst=(r,B,t)
print("exhaustive m-subsets of [1..n], n<=16: max m*q =",round(worst[0],4),"at",worst[1],"t =",worst[2])

# 2. B = {1..m}: growth of max_t q
print("B = {1..m}:")
first=None
for m in (10,20,40,60,74,80,100,150,200,300):
    q,M=q_all_float(list(range(1,m+1)))
    t=int(np.argmax(q[1:M]))+1
    flag = q[t]>27/m
    if flag and first is None: first=m
    print(f"  m={m}: max_t q = {q[t]:.5f} at t={t} (M={M}); 27/m = {27/m:.5f}; sqrt(m)*q = {q[t]*m**0.5:.4f}; violates: {flag}")
# 3. exact rational confirmation of the {1..m} values at small m
for m in (10,20,30):
    q,M=q_all_float(list(range(1,m+1))); t=int(np.argmax(q[1:M]))+1
    qe=q_exact(list(range(1,m+1)),t); print(f"exact {{1..{m}}} t={t}: q={qe} = {float(qe):.6f}, m*q={float(qe*m):.4f}")
# 4. adversarial local search maximizing m*max_t q
random.seed(4); best=(0,None,None)
for m in (6,8,10,12,15,20,25,30):
    for restart in range(6):
        B=sorted(random.sample(range(1,4*m),m))
        def score(B):
            q,M=q_all_float(B); t=int(np.argmax(q[1:M]))+1; return q[t]*len(B),t
        cur,t=score(B)
        for it in range(400):
            C=B[:]; i=random.randrange(m); x=random.randint(1,4*m)
            if x in C: continue
            C[i]=x; C.sort(); sc,tt=score(C)
            if sc>=cur: B,cur,t=C,sc,tt
        if cur>best[0]: best=(cur,B,t)
    print(f"m={m}: best m*q so far {best[0]:.4f}",flush=True)
print("adversarial search: max m*q =",round(best[0],4),"at",best[1],"t =",best[2])
# 5. asymptotics of the extremal case B={1..m}, t=m (DP truncated at s<=t; float, normalised per k)
from math import lgamma, exp
for m in (300,1000,3000,10000):
    t=m; K=int((2*t)**0.5)+2
    N=np.zeros((K+1,t+1)); N[0,0]=1.0
    for a in range(1,m+1):
        if a>t: break
        N[1:,a:]+=N[:-1,:t+1-a].copy()
    q=sum(N[k,t]*exp(lgamma(k+1)+lgamma(m-k+1)-lgamma(m+1)) for k in range(1,K+1))
    print(f"B={{1..{m}}}, t=m: m*q = {m*q:.5f}")
