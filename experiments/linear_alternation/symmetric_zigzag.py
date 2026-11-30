"""A = -A in F_p^x. Zig-zag ordering d1,d2,-d1,d3,-d2,...,d_r,-d_{r-1},-d_r has partial sums
d1, d1+d2, d2, d2+d3, ..., d_r, 0.  Search representatives + order so all are distinct (and nonzero except last)."""
import sys, itertools, sympy
sys.setrecursionlimit(10000)
def find(p,pairs):
    r=len(pairs)
    if r==1: return [pairs[0]]   # d, -d : sums d, 0 fine
    reps=[]
    # backtracking over sequence of (pair index, sign)
    best=None
    used=[False]*r
    seq=[]; sums=set()
    def ok_final(seq):
        vals=[seq[0]]
        for i in range(1,len(seq)):
            vals+= [(seq[i-1]+seq[i])%p, seq[i]]
        return len(set(vals))==len(vals) and 0 not in vals
    def rec():
        if len(seq)==r:
            return ok_final(seq)
        for i in range(r):
            if used[i]: continue
            for s in (1,-1):
                d=(s*pairs[i])%p
                # quick partial check
                cand=seq+[d]
                vals=[cand[0]]
                for k in range(1,len(cand)): vals+= [(cand[k-1]+cand[k])%p, cand[k]]
                # all chosen reps and sums distinct, nonzero; sums must also avoid unchosen pairs' both signs? not needed yet but sums must avoid final reps: check later
                if len(set(vals))<len(vals) or 0 in vals: continue
                used[i]=True; seq.append(d)
                if rec(): return True
                used[i]=False; seq.pop()
        return False
    return seq[:] if rec() else None
fails=[]; tot=0
for p in sympy.primerange(int(sys.argv[2]) if len(sys.argv)>2 else 5,int(sys.argv[1])+1):
    h=(p-1)//2
    for r in range(1,h+1):
        for S in itertools.combinations(range(1,h+1),r):
            tot+=1
            if find(p,list(S)) is None: fails.append((p,S))
    print(f"p={p}: cumulative sets {tot}, failures so far {len(fails)} {fails[-3:] if fails else ''}",flush=True)
