"""Which switch-merger statements hold for balanced sets with a proper zero-sum split?"""
import itertools, sys, time
def balanced_sets(m):
    others=list(range(1,m))+[-x for x in range(1,m+1)]
    for k in range(len(others)+1):
        for S in itertools.combinations(others,k):
            if sum(S)+m==0: yield (m,)+S
def cycles(L,W,cap=400):
    """all simple cycles (as edge sequences starting at min vertex 0) of labels L within [0,W]"""
    n=len(L); out=[]; seen={0}; cur=[]
    def dfs(v,mask,c):
        if len(out)>=cap: return
        if c==n-1:
            i=[k for k in range(n) if not mask>>k&1][0]
            if v+L[i]==0: out.append(cur+[L[i]])
            return
        for i in range(n):
            if mask>>i&1: continue
            nv=v+L[i]
            if nv<=0 or nv>W or nv in seen: continue
            seen.add(nv); cur.append(L[i]); dfs(nv,mask|1<<i,c+1); cur.pop(); seen.discard(nv)
    if n==1: return []
    dfs(0,0,0); return out
def ok(seq,W):
    v=[0]
    for x in seq[:-1]: v.append(v[-1]+x)
    return len(set(v))==len(v) and max(v)-min(v)<=W
def can_merge(B,C,W):
    cb=cycles(B,W); cc=cycles(C,W)
    for b in cb:
        for i in range(len(b)):
            br=b[i:]+b[:i]
            for c in cc:
                for j in range(len(c)):
                    cr=c[j:]+c[:j]
                    if ok(br[:-1]+[cr[0],br[-1]]+cr[1:],W): return True
    return False
def zero_splits(A):
    A=list(A); n=len(A)
    for k in range(2,n-1):
        for B in itertools.combinations(A,k):
            if sum(B)==0 and A[0] in B:
                C=[x for x in A if x not in B]; yield list(B),C
def is_atom(B):
    return not any(sum(S)==0 for k in range(1,len(B)) for S in itertools.combinations(B,k))
M=int(sys.argv[1])
for m in range(2,M+1):
    t=time.time(); stats=dict(sets=0,V1=0,V2=0,V3=0); bad1=[]; bad2=[]; bad3=[]
    for A in balanced_sets(m):
        sp=list(zero_splits(A))
        if not sp: continue
        W=max(A)-min(A)-1; stats['sets']+=1
        res=[(B,C,can_merge(B,C,W)) for B,C in sp]
        atomres=[r for B,C,r in res if is_atom(B) or is_atom(C)]
        if any(r for *_,r in res): stats['V1']+=1
        else: bad1.append(A)
        if atomres and all(atomres): stats['V2']+=1
        else: bad2.append(A)
        if all(r for *_,r in res): stats['V3']+=1
        else: bad3.append(A)
    print(m,stats,"V1 fails:",bad1[:4],"| V2 fail eg:",bad2[:2],"| V3 fail eg:",bad3[:2],f"{time.time()-t:.1f}s",flush=True)
