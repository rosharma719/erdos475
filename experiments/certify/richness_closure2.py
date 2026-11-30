"""P+ closure with merges allowing up to two adjacent swaps (any rotations, either order)."""
import sys,time
exec(open('richness.py').read().split("mode=sys.argv[1]")[0])
def swaps(s):
    n=len(s)
    for i in range(n):
        t=s[:]; j=(i+1)%n; t[i],t[j]=t[j],t[i]; yield t
def merge_ok(b,c,A,z):
    for X,Y in ((b,c),(c,b)):
        for i in range(len(X)):
            for j in range(len(Y)):
                s=X[i:]+X[:i]+Y[j:]+Y[:j]
                for t in swaps(s):
                    if okz(t,A,z): return True
                    for u in swaps(t):
                        if okz(u,A,z): return True
    return False
M=int(sys.argv[1])
for m in range(2,M+1):
    t=time.time(); n=good=0; bad=[]
    for A in balanced_sets(m):
        A=list(A); sp=list(zero_splits(A))
        if not sp: continue
        n+=1; allz=True
        for z in sorted(set(a for a in A if a>0)):
            if not any(not adversary_wins(*[fam(X)[0] for X in (B,C)],A,z) for B,C in sp): allz=False; bad.append((A,z)); break
        good+=allz
    print("closure2",m,"splittable",n,"closed",good,"fails",bad[:6],f"{time.time()-t:.1f}s",flush=True)
