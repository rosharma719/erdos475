import itertools, random
from math import factorial
def vert_profile(seq,p):
    v=[0]; s=0
    for a in seq[:-1]: s=(s+a)%p; v.append(s)
    return v
def G_B1(edges,p):   # edges: list (multiset, labelled); cyclic orderings up to rotation
    m=len(edges); G=0; B1=0
    for perm in itertools.permutations(range(m)):
        if perm[0]!=0: continue      # fix rotation: first label = 0
        v=vert_profile([edges[i] for i in perm],p)
        d=len(set(v))
        if d==m: G+=1
        elif d==m-1: B1+=1
    return G,B1
def merger_identity(A,p):
    m=len(A); G,B1=G_B1(A,p); rhs=0
    for i,j in itertools.combinations(range(m),2):
        rest=[A[k] for k in range(m) if k not in (i,j)]+[(A[i]+A[j])%p]
        rhs+=G_B1(rest,p)[0]
    return m*G+2*B1==2*rhs, (G,B1,rhs)
random.seed(4)
ok=True; n=0
for p in (7,11,13):
    for m in (4,5,6):
        for _ in range(6):
            while True:
                A=random.sample(range(1,p),m-1); last=(-sum(A))%p
                if last!=0 and last not in A: A.append(last); break
            res,info=merger_identity(A,p); n+=1; ok&=res
print(f"merger identity (1) on {n} random zero-sum sets (p=7,11,13; m=4,5,6): {ok}")
# determinant coefficient (5)
def set_partitions(lst):
    if not lst: yield []; return
    first=lst[0]
    for rest in set_partitions(lst[1:]):
        for i in range(len(rest)):
            yield rest[:i]+[[first]+rest[i]]+rest[i+1:]
        yield [[first]]+rest
def coeff_direct(A,p):
    tot=0
    for starts in itertools.product(range(p),repeat=len(A)):
        src=set(starts); tgt=set((u+a)%p for u,a in zip(starts,A))
        if len(src)<len(A) or len(tgt)<len(A) or src!=tgt: continue
        nxt={u:(u+a)%p for u,a in zip(starts,A)}; seen=set(); cyc=0
        for u in nxt:
            if u in seen: continue
            cyc+=1; w=u
            while w not in seen: seen.add(w); w=nxt[w]
        tot+=(-1)**cyc
    return tot
def coeff_formula(A,p):
    tot=0
    for P in set_partitions(list(A)):
        if all(sum(S)%p==0 for S in P):
            t=(-p)**len(P)
            for S in P: t*=factorial(len(S)-1)
            tot+=t
    return tot
ok5=True
for p,A in [(7,[1,6,2,5]),(7,[1,2,4]),(7,[3,4]),(11,[1,10,2,9]),(11,[1,2,8]),(7,[1,2,3,5,3]) ]:
    if len(set(A))<len(A): continue
    cd,cf=coeff_direct(A,p),coeff_formula(A,p); ok5&=(cd==cf)
    print(f"  p={p} A={A}: direct {cd}, formula {cf}")
print("formula (5) matches direct cycle-cover count:",ok5)
p=11; A=[1,10,2,9]; print("A={1,-1,2,-2}, p=11: G =",G_B1(A,p)[0])
A=[1,2,3,4,5,7]; print("p=11, A={1,2,3,4,5,7}: G =",G_B1(A,p)[0])
