import itertools, random
from collision_decomp import G_B1
def W(B,p):
    c=0; hit0=0
    for perm in itertools.permutations(B):
        s=0; ps=[]
        for a in perm: s=(s+a)%p; ps.append(s)
        if len(set(ps))==len(ps):
            c+=1; hit0+= (0 in ps)
    return c,hit0
def M(A,p):
    tot=0
    for i,j in itertools.combinations(range(len(A)),2):
        rest=[A[k] for k in range(len(A)) if k not in (i,j)]+[(A[i]+A[j])%p]
        if rest[-1]==0: continue
        tot+=G_B1(rest,p)[0]
    return tot
random.seed(2); ok=True; n=0
for p in (11,13):
    for m in (5,6,7):
        sets=[list(c) for c in itertools.combinations(range(1,p),m) if sum(c)%p==0]
        random.shuffle(sets)
        for A in sets[:3]:
            lhs=2*M(A,p); rhs=sum(W([x for x in A if x!=a],p)[0] for a in A); n+=1; ok&=(lhs==rhs)
print(f"2M(A) = sum_a W(A minus a) on {n} sets: {ok}")
p=11; B=list(range(2,11)); w,h=W(B,p)
print(f"F_11^x, a=1: W(B)={w}, valid orderings hitting 0: {h}, avoiding 0: {w-h}")
print("pairs in B summing to 0:",[(x,y) for x,y in itertools.combinations(B,2) if (x+y)%p==0])
A=list(range(1,11)); print("sum_a W(A\\a) =",sum(W([x for x in A if x!=a],p)[0] for a in A),"; 2*M(F_11^x) =",2*26120)
