import sys, itertools, time
from functools import lru_cache
def balanced_sets(m):
    others=list(range(1,m))+[-x for x in range(1,m+1)]
    for k in range(len(others)+1):
        for S in itertools.combinations(others,k):
            if sum(S)+m==0: yield (m,)+S
def bw(A):
    P=max(A); N=-min(A); W=P+N-1; L=list(A); n=len(L)
    sys.setrecursionlimit(10000)
    seen={0}
    def dfs(v,mask,cnt):
        if cnt==n: return v==0
        tried=set()
        for i in range(n):
            if mask>>i&1: continue
            nv=v+L[i]
            if nv in tried: continue
            tried.add(nv)
            if cnt==n-1:
                if nv==0: return True
                continue
            if nv<=0 or nv>W or nv in seen: continue
            seen.add(nv)
            if dfs(nv,mask|1<<i,cnt+1): return True
            seen.discard(nv)
        return False
    return dfs(0,0,0)
def twopath(A,W,anystart=False):
    L=list(A); n=len(L)
    starts=range(0,W+1) if anystart else [0]
    for s0 in starts:
        @lru_cache(None)
        def f(rem,x,y,Xm,Ym):
            if rem==0: return x==y
            for i in range(n):
                if not rem>>i&1: continue
                nx=x+L[i]
                if 0<=nx<=W and not Xm>>nx&1 and f(rem&~(1<<i),nx,y,Xm|1<<nx,Ym): return True
                ny=y-L[i]
                if 0<=ny<=W and not Ym>>ny&1 and f(rem&~(1<<i),x,ny,Xm,Ym|1<<ny): return True
            return False
        if f((1<<n)-1,s0,s0,1<<s0,1<<s0): return True
    return False
mode=sys.argv[1]; M=int(sys.argv[2])
if mode=='tp':
    D=(-6,-5,-4,7,8)
    print("Thm44: D two-path at width 8, start 0:",twopath(D,8),"; any common start in [0,8]:",twopath(D,8,True))
    for k in (9,10,11):
        E=D+tuple(range(9,k+1))+tuple(-x for x in range(9,k+1))
        print(f"Thm45: D+-(9..{k}) two-path at width {k}:",twopath(E,k))
    for m in range(1,M+1):
        t=time.time(); c=f=0; ex=[]
        for A in balanced_sets(m):
            c+=1
            if not twopath(A,m): f+=1; ex.append(A) if len(ex)<5 else None
        print(m,"sets",c,"two-path failures at width m:",f,ex[:5],f"{time.time()-t:.1f}s",flush=True)
else:
    for m in range(int(sys.argv[3]) if len(sys.argv)>3 else 2,M+1):
        t=time.time(); c=f=0
        for A in balanced_sets(m):
            c+=1
            if not bw(A): f+=1; print("BW counterexample",A)
        print(m,"sets",c,"BW counterexamples",f,f"{time.time()-t:.1f}s",flush=True)
