"""Theorem 185 test: if no partition of C (k>=3) into 3 nonempty blocks with all block sums in V-V, then C absorbs
into the fixed simple complement cycle (some root/ordering of C, edge, internal cut). Random instances."""
import itertools, random
def verts(s,p):
    v=[0]
    for x in s[:-1]: v.append((v[-1]+x)%p)
    return v
def absorbs(C,V,edges,p):
    k=len(C); Vs=set(V)
    for co in itertools.permutations(C):
        w=[];s=0
        for x in co[:-1]: s=(s+x)%p; w.append(s)
        for y,z in edges:
            for j in range(1,k):
                if all((y+w[i-1])%p not in Vs for i in range(1,j+1)) and all((z+w[i-1])%p not in Vs for i in range(j,k)): return True
    return False
def three_partitions(C):
    k=len(C)
    for labels in itertools.product(range(3),repeat=k):
        if labels[0]!=0 or len(set(labels))<3: continue
        yield [[C[i] for i in range(k) if labels[i]==b] for b in range(3)]
random.seed(5); tested=hyp=fail=0
for _ in range(4000):
    p=random.choice([29,31,37,41,43,47,53]); k=random.choice([3,4,5])
    C=random.sample(range(1,p),k-1); l=(-sum(C))%p
    if l==0 or l in C: continue
    C.append(l)
    m=random.randint(4,9)
    B=random.sample([x for x in range(1,p) if x not in C],m-1); lb=(-sum(B))%p
    if lb==0 or lb in B or lb in C: continue
    B.append(lb); A=C+B
    if any(sum(S)%p==0 for r in range(1,k) for S in itertools.combinations(A,r)): continue
    # random simple ordering of B
    for _t in range(30):
        random.shuffle(B); V=verts(B,p)
        if len(set(V))==m: break
    else: continue
    tested+=1
    D={(x-y)%p for x in V for y in V if x!=y}
    if any(all(sum(b)%p in D for b in part) for part in three_partitions(C)): continue
    hyp+=1
    edges=[(V[i],V[(i+1)%m]) for i in range(m)]
    if not absorbs(C,V,edges,p): fail+=1; print("FAIL",p,C,B)
print("instances",tested,"with no active 3-partition",hyp,"absorption failures",fail)
