import itertools, sys, time
from functools import lru_cache
def pathverts(es):
    v=[0]
    for e in es: v.append(v[-1]+e)
    return v
# example p=1009
p=1009; H={-12,-9,4,7,10}; m=(p-1)//2
X=[12,-11,9,-8,6,-5,8,-7,5]; Y=[10,-3,4,1,-11,3,2,-1,-2,6]
D=[x for x in range(-12,13) if x and x not in H]
vx=pathverts(X); vy=pathverts(Y)
print("example core: |D|",len(D),"sum",sum(D),"X,Y partition D:",sorted(X+[-e for e in Y])==sorted(D),
      "X simple",len(set(vx))==len(vx),"Y simple",len(set(vy))==len(vy),"ends",vx[-1],vy[-1],"in [0,12]",min(vx+vy)>=0 and max(vx+vy)<=12)
# dense-core extension: reverse+exchange so paths end at their common minimum, then ladder pairs 13..m, last pair closes
def extend(X,Y,rs):
    # reversed paths: X' = reverse of Y with original-sign labels? build directly: paths P1 (labels) and P2 (negated labels), common start 0, common end e
    e=pathverts(X)[-1]
    P1=[-x for x in reversed(Y)]   # from e back to 0 along Y, as labels: Y edges are negated labels; reversed traversal uses original labels
    P2=[-x for x in reversed(X)]   # negated labels of X reversed
    # P1 uses labels (original signs of Y's labels), P2 edges are negations of X's labels; both go e->0, i.e. relative: start 0 end -e (min of combined? both in [0-e,12-e])
    up=True
    for r in rs[:-1]:
        step=r if up else -r
        P1.append(step); P2.append(step)   # P1 label step; P2 edge step = label -step
        up=not up
    r=rs[-1]
    # P1, P2 end at common vertex z which is an extreme; close: P1, then +-r jump, P2 backward translated, then -+r
    z=pathverts(P1)[-1]; ext_is_max = z==max(pathverts(P1)+pathverts(P2))
    s= r if not ext_is_max else -r   # jump away from the occupied range
    s = r if ext_is_max is False else -r
    seq=P1+[s]+[-e for e in reversed(P2)]+[-s]
    return seq
rs=list(range(13,m+1))
seq=extend(X,Y,rs)
A=sorted(D+[r for r in rs]+[-r for r in rs])
v=pathverts(seq[:-1])
print("full set: n",len(A),"multiset ok",sorted(seq)==A,"sum",sum(seq),"integer simple",len(set(v))==len(v),"width",max(v)-min(v),"simple mod p",len({x%p for x in v})==len(v),"n=p-1-|H|",len(A)==p-1-len(H))
def radius(H,lam):
    return max(abs(((lam*h)%p+p//2)%p-p//2) for h in H)
print("min hole radius over all dilations:",min(radius(H,l) for l in range(1,p)))
# Theorem 117 partial: exhaustive R-representations for dense cores, R small
def rep(Dset,R):
    L=sorted(Dset,key=abs,reverse=True); n=len(L)
    @lru_cache(None)
    def f(rem,x,y,Xm,Ym):
        if rem==0: return x==y
        for i in range(n):
            if not rem>>i&1: continue
            a=L[i]; nx=x+a
            if 0<=nx<=R and not Xm>>nx&1 and f(rem&~(1<<i),nx,y,Xm|1<<nx,Ym): return True
            ny=y-a
            if 0<=ny<=R and not Ym>>ny&1 and f(rem&~(1<<i),x,ny,Xm,Ym|1<<ny): return True
        return False
    r=f((1<<n)-1,0,0,1,1); f.cache_clear(); return r
Rmax=int(sys.argv[1])
for R in range(1,Rmax+1):
    t=time.time(); allx=[x for x in range(-R,R+1) if x and x!=R]; c=fails=0
    for k in range(0,min(10,len(allx)+1)+1):   # holes among the 2R-1 non-R labels (R present)
        for Hs in itertools.combinations(allx,k):
            Dset=[R]+[x for x in allx if x not in Hs]
            if sum(Dset)!=0: continue
            c+=1
            if not rep(Dset,R): fails+=1
    print(f"R={R}: normalized balanced cores with <=10 holes {c}, failures {fails} ({time.time()-t:.0f}s)",flush=True)
