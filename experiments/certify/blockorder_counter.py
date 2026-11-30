import itertools
def valid_any(blocks,p):
    # any cyclic block order (fix first block) and orientation giving distinct cyclic vertices
    first,rest=blocks[0],blocks[1:]
    for order in itertools.permutations(rest):
        bl=[first]+list(order)
        for flips in itertools.product((0,1),repeat=len(bl)):
            seq=[]
            for (a,b),f in zip(bl,flips): seq+= [b,a] if f else [a,b]
            v=[0]; s=0
            for x in seq[:-1]: s=(s+x)%p; v.append(s)
            if len(set(v))==len(v): return True
    return False
def dense(p):
    k=(p-7)//2; E=((-1)%p,(-(k-2))%p)
    def cls(a,b): return min((a-b)%p,(b-a)%p)
    pairs=[]
    for x in range(2,(p+1)//2+1):
        a,b=x%p,(1-x)%p
        if a==b or 0 in (a,b) or a in E or b in E or cls(a,b)==cls(*E): continue
        pairs.append((a,b))
        if len(pairs)==k-1: break
    blocks=pairs+[E]; els=[x for bl in blocks for x in bl]
    assert len(set(els))==2*k and 0 not in els and sum(els)%p==0
    assert len({cls(*bl) for bl in blocks})==k
    return blocks
for p in (17,19,23):
    bl=dense(p); print(f"p={p}: dense construction, {len(bl)} blocks, some valid block order+orientation: {valid_any(bl,p)}")
B=[(-2,5),(1,-3),(4,-7),(6,-4)]
fails=all(not valid_any([(a%p,b%p) for a,b in B],p) for p in [q for q in range(23,102) if all(q%d for d in range(2,q))])
print("8-element example fails in every block order for all primes 23..101:",fails)
seq=[-2,5,1,4,-3,-4,-7,6]; s=0; ps=[]
for x in seq: s+=x; ps.append(s)
print("its valid ordering partial sums (integers):",ps, "distinct:",len(set(ps))==8)
p=101; a,b=3,10; A=[a,-a,b,-b]
iso=True
for perm in itertools.permutations(A):
    def ok(q):
        v=[0];t=0
        for x in q[:-1]: t=(t+x)%p; v.append(t)
        return len(set(v))==4
    if ok(perm):
        for i in range(4):
            q=list(perm); j=(i+1)%4; q[i],q[j]=q[j],q[i]
            if ok(q): iso=False
print("{a,-a,b,-b}: every valid cyclic order isolated under adjacent swaps:",iso)
