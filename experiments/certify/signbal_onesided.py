import sys,itertools,time
exec(open('invfree_signbal.py').read().split('M=int(sys.argv[1])')[0])
def exists_U(U,vo):
    # DFS over U order with fixed V order
    a=len(U); b=len(vo); n=a+b
    seen={0}
    def dfs(i,j,h,used):
        if i+j==n-1:
            return True
        if h<0:
            for k in range(a):
                if used>>k&1: continue
                nh=h+U[k]
                if nh==0 or nh in seen: continue
                seen.add(nh)
                if dfs(i+1,j,nh,used|1<<k): seen.discard(nh); return True
                seen.discard(nh)
            return False
        else:
            if j>=b: return False
            nh=h-vo[j]
            if (i+j<n-1 and nh==0) or nh in seen: return False
            seen.add(nh); r=dfs(i,j+1,nh,used); seen.discard(nh); return r
    return dfs(0,0,0,0)
M=int(sys.argv[1])
for m in range(3,M+1):
    S=sets(m); res={}
    for name,key in (('V asc',lambda V:sorted(V)),('V desc',lambda V:sorted(V,reverse=True))):
        fails=[A for A in S if not exists_U([a for a in A if a>0],key([-a for a in A if a<0]))]
        res[name]=len(fails)
    # and symmetric: U fixed sorted (reflect set)
    for name,key in (('U asc',lambda V:sorted(V)),('U desc',lambda V:sorted(V,reverse=True))):
        fails=[A for A in S if not exists_U([-a for a in A if a<0],key([a for a in A if a>0]))]
        res[name+'(reflected)']=len(fails)
    print(m,len(S),res,flush=True)
