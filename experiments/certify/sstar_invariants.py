"""Candidate inductive strengthenings of S* (relaxed rule R0: h<0 -> +, h>0 -> -, h=0 either; simple; width<=P+N-1).
I1: every unmatched x can be the first edge.  I2: every label can be the first edge.  I3: every unmatched x can be the last edge."""
import sys,time
exec(open('merger_variants.py').read().split('M=int(sys.argv[1])')[0])
def r0(A,first=None,last=None):
    L=list(A); n=len(L); P=max(A); N=-min(A); W=P+N-1; seen={0}
    def ok(h,x): return not ((h<0 and x<0) or (h>0 and x>0))
    def dfs(h,mask,c,lo,hi):
        if c==n: return h==0
        for i in range(n):
            if mask>>i&1: continue
            x=L[i]
            if not ok(h,x): continue
            if c==0 and first is not None and x!=first: continue
            if c==n-1 and last is not None and x!=last: continue
            if c<n-1 and last is not None and x==last: continue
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
    t=time.time(); n=0; f1=[];f2=[];f3=[]
    for A in balanced_sets(m):
        S=set(A)
        if S=={-x for x in A}: continue
        n+=1; un=[x for x in A if -x not in S]
        for x in un:
            if not r0(A,first=x): f1.append((A,x)); break
        for x in A:
            if not r0(A,first=x): f2.append((A,x)); break
        for x in un:
            if not r0(A,last=x): f3.append((A,x)); break
    print(m,"non-symmetric",n,"| I1 fails",len(f1),f1[:2],"| I2 fails",len(f2),f2[:2],"| I3 fails",len(f3),f3[:2],f"{time.time()-t:.1f}s",flush=True)
