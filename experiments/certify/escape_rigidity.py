"""For zero-sum A, admissible pair (a,b) (c=a+b not in A u {0}), compressed set B: enumerate valid cyclic orders of B with edge c first (0 -> c).
Blocked: a and b both occupied.  One-step escape: reversing a contiguous block (length >= 2) of the remaining edges gives a valid cycle not containing a or b."""
import itertools, random, sys
from collections import Counter
def verts(edges,p):
    v=[0]; s=0
    for e in edges[:-1]: s=(s+e)%p; v.append(s)
    return v
def analyse(A,p):
    res=Counter()
    for a,b in itertools.combinations(A,2):
        c=(a+b)%p
        if c==0 or c in A: continue
        rest=[x for x in A if x not in (a,b)]
        any_escape_pair=False
        for perm in itertools.permutations(rest):
            E=[c]+list(perm); V=verts(E,p)
            if len(set(V))<len(V): continue
            res['valid']+=1
            Vs=set(V)
            if a not in Vs or b not in Vs:
                res['directly liftable']+=1; any_escape_pair=True; continue
            res['blocked']+=1
            esc=False; m=len(perm)
            for i in range(m):
                for j in range(i+2,m+1):
                    E2=[c]+list(perm[:i])+list(perm[i:j][::-1])+list(perm[j:])
                    V2=verts(E2,p)
                    if len(set(V2))==len(V2) and (a not in V2 or b not in V2): esc=True; break
                if esc: break
            res['blocked, one-reversal escape' if esc else 'blocked, RIGID']+=1
        res['pairs']+=1; res['pairs with a directly liftable cycle']+=any_escape_pair
    return res
if __name__=="__main__":
    random.seed(3)
    for p,n,cnt in [(11,5,15),(11,6,15),(13,6,10),(13,7,6),(17,7,4)]:
        sets=[c for c in itertools.combinations(range(1,p),n) if sum(c)%p==0]
        random.shuffle(sets); tot=Counter()
        for A in sets[:cnt]: tot+=analyse(list(A),p)
        print(f"p={p} n={n} ({min(cnt,len(sets))} sets): {dict(tot)}",flush=True)
