# BW would imply: every zero-sum subset of Z_n \ {0} has a cyclic ordering with distinct partial sums.
# Falsification check of that consequence for composite and prime n.
import sys
def seq(A,n):
    L=list(A); k=len(L); seen={0}
    def dfs(v,mask,c):
        if c==k-1:
            return True   # last edge returns to 0 automatically (zero sum)
        for i in range(k):
            if mask>>i&1: continue
            nv=(v+L[i])%n
            if nv in seen: continue
            seen.add(nv)
            if dfs(nv,mask|1<<i,c+1): return True
            seen.discard(nv)
        return False
    return dfs(0,0,0)
for n in range(3,int(sys.argv[1])+1):
    bad=[];cnt=0
    for mask in range(1,1<<(n-1)):
        A=[i+1 for i in range(n-1) if mask>>i&1]
        if len(A)<2 or sum(A)%n: continue
        cnt+=1
        if not seq(A,n): bad.append(A)
    print(n,"zero-sum sets",cnt,"non-sequenceable",len(bad),bad[:3],flush=True)
