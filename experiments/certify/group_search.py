"""Search zero-sum subsets of (Z_q)^k \\ {0} for ones with no valid cyclic ordering (falsification test for bounded obstruction)."""
import itertools, random, sys, time
def add(a,b,q): return tuple((x+y)%q for x,y in zip(a,b))
def has_cycle(A,q,k):
    zero=tuple([0]*k); A=list(A); first=A[0]; rest=A[1:]
    def dfs(cur,used,rem):
        if len(rem)==1: return add(cur,rem[0],q)==zero
        for i,a in enumerate(rem):
            s=add(cur,a,q)
            if s in used or s==zero: continue
            if dfs(s,used|{s},rem[:i]+rem[i+1:]): return True
        return False
    return dfs(first,{zero,first},rest)
random.seed(1)
for q,k,sizes,samples in [(3,2,range(3,9),None),(3,3,range(3,12),4000),(3,4,range(4,13),3000),(5,2,range(3,14),3000),(7,2,range(3,12),2000)]:
    elems=[e for e in itertools.product(range(q),repeat=k) if any(e)]
    zero=tuple([0]*k); found=None; tested=0
    for n in sizes:
        if samples is None:
            cands=(c for c in itertools.combinations(elems,n))
        else:
            def gen():
                for _ in range(samples):
                    S=random.sample(elems,n-1); last=tuple((-sum(x[i] for x in S))%q for i in range(k))
                    if any(last) and last not in S: yield tuple(S)+(last,)
            cands=gen()
        for A in cands:
            s=tuple(sum(x[i] for x in A)%q for i in range(k))
            if s!=zero: continue
            tested+=1
            if not has_cycle(A,q,k): found=A; break
        if found: break
    print(f"Z_{q}^{k}: zero-sum sets tested {tested}; non-rearrangeable example: {found}",flush=True)
