import itertools
def seqable(A,p):
    A=list(A); n=len(A)
    # cyclic order starting with 1 (rotation), distinct vertices; DFS
    start=A.index(1) if 1 in A else 0
    rest=[a for i,a in enumerate(A) if i!=start]
    def dfs(cur,used,rem):
        if not rem: return True
        for i,a in enumerate(rem):
            s=(cur+a)%p
            if len(rem)==1: return s==0
            if s in used: continue
            if dfs(s,used|{s},rem[:i]+rem[i+1:]): return True
        return False
    return dfs(1,{0,1},rest)
for p in (11,13,17):
    tot=ok=0
    for c in itertools.combinations(range(2,p),7):
        A=(1,)+c
        if sum(A)%p: continue
        tot+=1; ok+=seqable(A,p)
    print(f"p={p}: zero-sum 8-sets containing 1: {tot}; with a valid cyclic ordering: {ok}")
