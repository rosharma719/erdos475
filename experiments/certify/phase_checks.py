"""Exact checks of movable-phase rectification (Theorems 58-64). Phases are half-integers; work in doubled units."""
import itertools, random, sys
from fractions import Fraction as Fr
exec(open('merger_variants.py').read().split('M=int(sys.argv[1])')[0])   # balanced_sets
def bounds(order):
    c=[0]
    for x in order: c.append(c[-1]+x)
    return c  # c[0]=0..c[k]=T
def phase_walk(uo,vo,th2):
    """th2 = 2*theta (odd). Returns list of doubled heights over the n cells of one revolution, and the edge sequence."""
    T=sum(uo); P=[2*x for x in bounds(uo)[:-1]]; Q=[(2*x+th2)%(2*T) for x in bounds(vo)[:-1]]
    ev=sorted([(p,'u') for p in P]+[(q,'v') for q in Q])
    def nxt(L,x):
        c=[y for y in L if y>x]; return min(c) if c else min(L)+2*T
    hs=[]; seq=[]
    for x,t in ev:
        hs.append(nxt(P,x)-nxt(Q,x))
    return hs
def collisions(hs):
    from collections import Counter
    return sum(c*(c-1)//2 for c in Counter(hs).values())
def splits_arcs(uo,vo):
    """compatible splits (identified with complement) -> forbidden doubled-phase arcs per Theorem 59 (two conventions)."""
    T=sum(uo); Ub=bounds(uo)[:-1]; Vb=bounds(vo)[:-1]; a=len(uo); b=len(vo)
    def prevcell(order,i): return order[i-1]   # cell ending at boundary i (cyclic)
    out=[]
    for i,i2 in itertools.permutations(range(a),2):
        mu=(Ub[i2]-Ub[i])%T
        for j,j2 in itertools.permutations(range(b),2):
            if (Vb[j2]-Vb[j])%T!=mu: continue
            key=frozenset([(i,i2,j,j2),(i2,i,j2,j)])
            if key in [k for k,_ in out]: continue
            w=min(prevcell(uo,i),prevcell(uo,i2))+min(prevcell(vo,j),prevcell(vo,j2))
            out.append((key,(Ub[i]-Vb[j],min(prevcell(uo,i),prevcell(uo,i2)),min(prevcell(vo,j),prevcell(vo,j2)),w)))
    return out
random.seed(5); tot=0; badsum=0; badarc=0; widthbad=0
for m in range(2,8):
    for A in balanced_sets(m):
        U=[a for a in A if a>0]; V=[-a for a in A if a<0]; T=sum(U); P=max(U); N=max(V)
        for _ in range(3):
            uo=U[:]; vo=V[:]; random.shuffle(uo); random.shuffle(vo)
            arcs=splits_arcs(uo,vo)
            S=0
            for th2 in range(1,2*T,2):
                hs=phase_walk(uo,vo,th2); tot+=1
                if max(hs)-min(hs)>2*(P+N-1): widthbad+=1
                c=collisions(hs); S+=c
                # per-phase prediction: theta in (d-mu_u, d+mu_v) mod T  (theta = th2/2)
                pred=0
                for _,(d,mu,mv,w) in arcs:
                    x=(Fr(th2,2)-(d-mu))%T
                    if 0<x<mu+mv: pred+=1
                if pred!=c: badarc+=1
            if S!=sum(w for _,(d,mu,mv,w) in arcs): badsum+=1
print("phase checks",tot,"width violations",widthbad,"per-phase formula mismatches",badarc,"order pairs with sum-formula mismatch",badsum)
# examples
def find_phase(uo,vo):
    T=sum(uo); return [th2 for th2 in range(1,2*T,2) if collisions(phase_walk(uo,vo,th2))==0]
def verts(s):
    v=[0]
    for x in s[:-1]: v.append(v[-1]+x)
    return v
for s,A in (((1,5,-2,8,-3,-4,-5),[1,5,8,-2,-3,-4,-5]),((8,-4,-6,3,-2,7,-1,-5),[8,3,7,-4,-6,-2,-5,-1])):
    v=verts(list(s)); print(s,"vertices",v,"distinct",len(set(v))==len(v),"width",max(v)-min(v),"W",max(A)-min(A)-1)
print("Thm64 fixed orders U=(8,3,7) V=(4,6,2,5,1): collision-free phases",find_phase([8,3,7],[4,6,2,5,1]))
print("              V'=(4,6,2,1,5): collision-free phases",find_phase([8,3,7],[4,6,2,1,5]))
# Theorem 60 expectation for U={1,5,8},V={2,3,4,5}: exact average over all circular orders and phases
def expect(U,V):
    T=sum(U); tot=0; cnt=0
    for uo in itertools.permutations(U):
        for vo in itertools.permutations(V):
            for th2 in range(1,2*T,2):
                tot+=collisions(phase_walk(list(uo),list(vo),th2)); cnt+=1
    return Fr(tot,cnt)
print("exact E[collisions] U={1,5,8},V={2,3,4,5}:",expect([1,5,8],[2,3,4,5]))
print("exact E[collisions] U={3,4,7},V={1,2,5,6}:",expect([3,4,7],[1,2,5,6]))
