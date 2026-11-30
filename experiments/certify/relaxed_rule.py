"""Relaxed sign rule for ALL balanced sets (inverse pairs allowed): h<0 -> positive, h>0 -> negative,
h=0 -> either; cycle simple, width <= P+N-1. Also variant: tie level free only at the start."""
import sys,time,itertools
exec(open('merger_variants.py').read().split('M=int(sys.argv[1])')[0])
def relaxed(A,anyzero=True):
    L=list(A); n=len(L); P=max(A); N=-min(A); W=P+N-1; seen={0}
    def dfs(h,mask,c,lo,hi):
        if c==n: return h==0
        for i in range(n):
            if mask>>i&1: continue
            x=L[i]
            if h<0 and x<0: continue
            if h>0 and x>0: continue
            if h==0 and not anyzero and c>0: continue
            nh=h+x
            if c==n-1:
                if nh==0: return True
                continue
            if nh==0 or nh in seen: continue
            nlo=min(lo,nh); nhi=max(hi,nh)
            if nhi-nlo>W: continue
            seen.add(nh)
            if dfs(nh,mask|1<<i,c+1,nlo,nhi): seen.discard(nh); return True
            seen.discard(nh)
        return False
    return dfs(0,0,0,0,0)
M=int(sys.argv[1])
for m in range(2,M+1):
    t=time.time(); S=list(balanced_sets(m)); f=[A for A in S if not relaxed(A)]
    print(m,"sets",len(S),"relaxed-rule failures",len(f),f[:4],f"{time.time()-t:.1f}s",flush=True)
