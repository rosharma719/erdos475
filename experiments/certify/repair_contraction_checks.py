import itertools
def verts(s,p):
    v=[0]
    for x in s[:-1]: v.append((v[-1]+x)%p)
    return v
def simple(s,p):
    v=verts(s,p); return len(set(v))==len(v)
# p=43 repair example
p=43; a=[42,4,29,20,18,10,16,3,32,36,38,13,23,1,25,34]
print("p=43 sum",sum(a)%p,"vertices",verts(a,p))
r=[42,29,4,18,20,10,16,3,32,36,38,13,23,25,1,34]
print("repaired multiset ok",sorted(r)==sorted(a),"simple",simple(r,p),"vertices",verts(r,p))
def contraction_test(p,A,pairs):
    sums=[(x+y)%p for x,y in pairs]; used={x for pr in pairs for x in pr}
    B=sums+[x for x in A if x not in used]
    assert len(set(B))==len(B) and 0 not in B and sum(B)%p==0
    stats={'simple':0,'success':0}
    first=B[0]
    for perm in itertools.permutations(B[1:]):
        s=[first]+list(perm)
        if not simple(s,p): continue
        stats['simple']+=1
        ok=False
        for orient in itertools.product((0,1),repeat=len(pairs)):
            t=[]
            for x in s:
                if x in sums:
                    i=sums.index(x); a1,b1=pairs[i]
                    t+= [a1,b1] if orient[i]==0 else [b1,a1]
                else: t.append(x)
            if simple(t,p): ok=True; break
        stats['success']+=ok
    return sorted(B),stats
print("p=11:",contraction_test(11,list(range(1,11)),[(3,10),(5,7),(2,4),(1,6)]))
print("p=13:",contraction_test(13,[2,3,4,5,6,7,8,9,10,11],[(3,4),(5,9),(2,10),(7,11)]))
