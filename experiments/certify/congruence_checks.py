"""Checks: Theorem 92, Corollary 85.1 (random), the 64-element prime-field example, Theorems 86-87 (random graphs)."""
import itertools, random
from sympy import isprime
exec(open('phase_checks.py').read().split('random.seed(5)')[0])          # phase_walk, collisions
exec(open('merging_checks.py').read().split('print("== Theorem 47')[0])  # thm47, bw_ok, verts
exec(open('merger_variants.py').read().split('M=int(sys.argv[1])')[0])   # balanced_sets
# Theorem 92
print("Thm92: V=(1,2,3,4,6), U=(7,9): collision-free doubled phases",[t for t in range(1,32,2) if collisions(phase_walk([7,9],[1,2,3,4,6],t))==0])
print("       V=(1,2,3,6,4): collision-free doubled phases",[t for t in range(1,32,2) if collisions(phase_walk([7,9],[1,2,3,6,4],t))==0])
s=[7,-4,-1,9,-2,-3,-6]; v=verts(s); print("       stated ordering vertices",v,"distinct",len(set(v))==7)
# BW cycle finder for compressed sets
def bw_cycle(A):
    P=max(A); N=-min(A); W=P+N-1; L=list(A); n=len(L); seen={0}; out=[]
    def dfs(v,mask,c):
        if c==n: return v==0
        for i in range(n):
            if mask>>i&1: continue
            nv=v+L[i]
            if c==n-1:
                if nv==0: out.append(L[i]); return True
                continue
            if nv<=0 or nv>W or nv in seen: continue
            seen.add(nv); out.append(L[i])
            if dfs(nv,mask|1<<i,c+1): return True
            seen.discard(nv); out.pop()
        return False
    return out if dfs(0,0,0) else None
def alt_path(E):
    r=sorted(E,reverse=True); return [x if i%2==0 else -x for i,x in enumerate(r)]
def expand(Cseq,d,X,Y):
    """Theorem 85: replace the first edge c of the scaled cycle by X, c, reversed(-Y)."""
    c=d*Cseq[0]; rest=[d*x for x in Cseq[1:]]
    return X+[c]+[-e for e in reversed(Y)]+rest
# Corollary 85.1 random tests
random.seed(3); tests=fails=0
sets=[list(A) for m in range(2,7) for A in balanced_sets(m)]
for _ in range(1500):
    C=random.choice(sets); d=random.randint(2,9)
    E=random.sample(range(1,d),random.randint(1,d-1))
    A=[d*x for x in C]+E+[-e for e in E]
    cs=bw_cycle(C); P=alt_path(E)
    seq=expand(cs,d,P,P); tests+=1
    if not bw_ok(seq,A): fails+=1
print("Cor 85.1 random tests",tests,"failures",fails)
# 64-element example
d=17; core=thm47(233,232,list(range(1,31))); E=list(range(1,17))
A=[d*x for x in [233,232]+[-b for b in range(1,31)]]+E+[-e for e in E]
seq=expand(core,d,alt_path(E),alt_path(E)); v=verts(seq); p=4481
print("64-element example: n",len(A),"valid integer BW",bw_ok(seq,A),"width",max(v)-min(v),"distinct mod p",len({x%p for x in v})==64,"p prime",isprime(p),"labels distinct mod p",len({a%p for a in A})==64)
# Theorems 86-87 on random multigraphs
def feasible_brute(edges,F):
    for ch in itertools.product((0,1),repeat=len(edges)):
        used=[e[c] for e,c in zip(edges,ch)]
        if len(set(used))==len(used) and not set(used)&F: return True
    return len(edges)==0 and True
def comps(nv,edges):
    par=list(range(nv))
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for a,b in edges: par[f(a)]=f(b)
    return f
def cap_ok(nv,edges,F):
    f=comps(nv,edges); V={};E={};O={}
    for x in range(nv): V[f(x)]=V.get(f(x),0)+1; O[f(x)]=O.get(f(x),0)+(x in F)
    for a,b in edges: E[f(a)]=E.get(f(a),0)+1
    return all(E.get(k,0)+O[k]<=V[k] for k in V)
bad86=0; bad87=0
for _ in range(3000):
    nv=random.randint(2,6); edges=[(random.randrange(nv),random.randrange(nv)) for _ in range(random.randint(1,6))]
    F=set(random.sample(range(nv),random.randint(0,2)))
    if cap_ok(nv,edges,F)!=feasible_brute(edges,F): bad86+=1
    # greedy max core vs brute max
    sel=[]
    for e in edges:
        if cap_ok(nv,sel+[e],set()): sel.append(e)
    best=max(k for k in range(len(edges)+1) if any(cap_ok(nv,list(S),set()) for S in itertools.combinations(edges,k)))
    if len(sel)!=best: bad87+=1
print("Thm86 component-capacity: 3000 random multigraphs, mismatches",bad86,"; Thm87 greedy maximum core mismatches",bad87)
