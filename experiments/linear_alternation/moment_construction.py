import itertools, random
from math import comb
p=100003; random.seed(1)
def sidon(k):
    while True:
        Y=random.sample(range(p),k)
        diffs=[(a-b)%p for a in Y for b in Y if a!=b]
        if len(set(diffs))==len(diffs): return Y
def build(Y,parity):
    k=len(Y); used=set((a-b)%p for a in Y for b in Y)   # differences already used (incl. 0)
    X=[]
    for r in range(1,k+1):
        if r%2!=parity: continue
        for E in itertools.combinations(Y,r):
            while True:
                c=random.randrange(p); cp=[(e+c)%p for e in E]
                if set(cp)&set(X): continue
                newd=set((x-y)%p for x in cp for y in Y)
                # aligning translation c appears |E| times; others must be fresh and distinct
                others=[(x-y)%p for x in cp for y in Y if (x-y)%p!=c]
                if c in used or len(set(others))!=len(others) or set(others)&used or c in others: continue
                used|=newd; X+=cp; break
    return X
def stats(X,Y,d):
    r=[0]*p
    Ys=Y
    cnt={}
    for x in X:
        for y in Ys: t=(x-y)%p; cnt[t]=cnt.get(t,0)+1
    F=[sum(comb(v,j) for v in cnt.values()) for j in range(1,d+1)]
    single=sum(1 for v in cnt.values() if v==1)
    return len(X),F,single
for k in (3,4):
    d=k-1; Y=sidon(k)
    e=stats(build(Y,0),Y,d); o=stats(build(Y,1),Y,d)
    print(f"k={k}: even |X|,F_1..F_d,singletons = {e};  odd = {o};  predicted F_j(j>=2) = {[comb(k,j)*2**(k-j-1) for j in range(2,d+1)]}")
