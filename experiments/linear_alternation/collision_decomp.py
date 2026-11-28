import itertools, random, sys
def cycles(S,p):
    """valid directed cyclic orders up to rotation (first label fixed), with vertex sets"""
    S=list(S); n=len(S); out=[]
    for perm in itertools.permutations(range(1,n)):
        seq=[S[0]]+[S[i] for i in perm]
        v=[0]; s=0
        for a in seq[:-1]: s=(s+a)%p; v.append(s)
        if len(set(v))==n: out.append(frozenset(v))
    return out
def G_B1(A,p):
    n=len(A); G=B1=0
    for perm in itertools.permutations(range(1,n)):
        seq=[A[0]]+[A[i] for i in perm]; v=[0]; s=0
        for a in seq[:-1]: s=(s+a)%p; v.append(s)
        d=len(set(v)); G+= d==n; B1+= d==n-1
    return G,B1
def u(X,Y,p): return sum(1 for t in range(p) if len(X & {(y+t)%p for y in Y})==1)
def B1_formula(A,p):
    A=list(A); n=len(A); tot=0; seen=set()
    for r in range(1,n):
        for S in itertools.combinations(A,r):
            T=tuple(a for a in A if a not in S)
            key=frozenset([S,T])
            if key in seen or sum(S)%p or sum(T)%p: continue
            seen.add(key)
            CS=cycles(S,p); CT=cycles(T,p)
            for X in CS:
                for Y in CT: tot+=u(X,Y,p)
    return tot
random.seed(5); ok=True; n=0
tests=[(11,[1,2,3,4,5,7])]
for p in (11,13):
    for m in (5,6,7):
        sets=[list(c) for c in itertools.combinations(range(1,p),m) if sum(c)%p==0]
        random.shuffle(sets); tests+= [(p,A) for A in sets[:3]]
for p,A in tests:
    G,B1=G_B1(A,p); f=B1_formula(A,p); n+=1; ok&=(B1==f)
    print(f"p={p} A={A}: G={G} B1={B1} formula={f}",flush=True)
print("B_1 decomposition formula holds on all",n,"tests:",ok)
