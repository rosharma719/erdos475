import sys, time
exec(open('merger_variants.py').read().split('M=int(sys.argv[1])')[0])
def pair_merge(b,c,W):
    for i in range(len(b)):
        br=b[i:]+b[:i]
        for j in range(len(c)):
            cr=c[j:]+c[:j]
            if ok(br[:-1]+[cr[0],br[-1]]+cr[1:],W): return True
    return False
def robust(B,C,W,cap=300):
    cb=cycles(B,W,cap); cc=cycles(C,W,cap)
    full = len(cb)<cap and len(cc)<cap
    return all(pair_merge(b,c,W) or pair_merge(c,b,W) for b in cb for c in cc), full
M=int(sys.argv[1])
for m in range(2,M+1):
    t=time.time(); n=good=part=0; bad=[]
    for A in balanced_sets(m):
        sp=list(zero_splits(A))
        if not sp: continue
        n+=1; W=max(A)-min(A)-1; hit=False; allfull=True
        for B,C in sp:
            r,full=robust(B,C,W); allfull&=full
            if r: hit=True; part+= not full; break
        if hit: good+=1
        else: bad.append(A)
    print(m,"sets",n,"V1' holds",good,"(of which cycle lists truncated:",part,") fails:",bad[:5],f"{time.time()-t:.1f}s",flush=True)
