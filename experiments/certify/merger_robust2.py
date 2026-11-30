"""Robust merge with up to two adjacent transpositions: for some split, EVERY pair of BW cycles of the parts
(own widths) merges into a BW cycle of A by concatenation at any rotations + <=2 adjacent swaps anywhere."""
import sys, time
exec(open('merger_variants.py').read().split('M=int(sys.argv[1])')[0])
def okA(s,W):
    v=[0]
    for x in s[:-1]: v.append(v[-1]+x)
    return len(set(v))==len(v) and max(v)-min(v)<=W
def swaps(s):
    n=len(s)
    for i in range(n):
        t=s[:]; j=(i+1)%n; t[i],t[j]=t[j],t[i]; yield t
def merge2(b,c,W):
    for i in range(len(b)):
        br=b[i:]+b[:i]
        for j in range(len(c)):
            s=br+c[j:]+c[:j]
            for t in swaps(s):
                if okA(t,W): return True
                for u in swaps(t):
                    if okA(u,W): return True
    return False
M=int(sys.argv[1])
for m in range(2,M+1):
    t0=time.time(); n=good=0; bad=[]
    for A in balanced_sets(m):
        sp=list(zero_splits(A))
        if not sp: continue
        n+=1; W=max(A)-min(A)-1; hit=False
        for B,C in sp:
            cb=cycles(B,max(B)-min(B)-1); cc=cycles(C,max(C)-min(C)-1)
            if all(merge2(b,c,W) for b in cb for c in cc): hit=True; break
        good+=hit
        if not hit: bad.append(A)
    print(m,"splittable",n,"robust 2-swap merge ok",good,"fails",bad[:4],f"{time.time()-t0:.1f}s",flush=True)
