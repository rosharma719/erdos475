"""Inverse-free sign-balancing conjecture: every balanced inverse-free set of distinct nonzero integers has a
simple cyclic ordering following the rule: h<0 -> take a positive label, h>=0 -> take a negative label."""
import sys, time
sys.setrecursionlimit(10000)
def sets(m):
    # magnitudes 1..m-1 in {0,+,-}, m positive; balanced
    out=[]; cur=[m]
    tot=lambda k: k*(k+1)//2
    def rec(k,s):
        if k==0:
            if s==0: out.append(cur[:])
            return
        if abs(s)>tot(k): return
        rec(k-1,s)
        cur.append(k); rec(k-1,s+k); cur.pop()
        cur.append(-k); rec(k-1,s-k); cur.pop()
    rec(m-1,m); return out
def signbal(A):
    pos=sorted([a for a in A if a>0]); neg=sorted([a for a in A if a<0]); n=len(A)
    seen={0}
    def dfs(h,up,un,c):
        if c==n: return h==0
        L,used = (pos,up) if h<0 else (neg,un)
        for i,x in enumerate(L):
            if used>>i&1: continue
            nh=h+x
            if c==n-1: return nh==0
            if nh==0 or nh in seen: continue
            seen.add(nh)
            r = dfs(nh,up|1<<i,un,c+1) if h<0 else dfs(nh,up,un|1<<i,c+1)
            seen.discard(nh)
            if r: return True
        return False
    return dfs(0,0,0,0)
M=int(sys.argv[1]); tot=0
for m in range(int(sys.argv[2]) if len(sys.argv)>2 else 3,M+1):
    t=time.time(); S=sets(m); f=[A for A in S if not signbal(A)]; tot+=len(S)
    print(m,"inverse-free balanced sets",len(S),"failures",len(f),f[:3],f"{time.time()-t:.1f}s",flush=True)
print("total",tot)
