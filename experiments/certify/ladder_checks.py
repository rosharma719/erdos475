"""Exact checks of the alternating block ladder report (Theorems 39-46, BW conjecture)."""
import itertools, sys, time, random
from collections import Counter

def valid_mod(seq,p):
    s=0; seen=set()
    for x in seq:
        s%=p
        if s in seen: return False
        seen.add(s); s+=x
    return s%p==0
def int_vertices(seq):
    v=[0]
    for x in seq[:-1]: v.append(v[-1]+x)
    return v

def ladder(blocks):
    """Theorem 39. blocks: lists of distinct nonzero ints, each with both signs, total sum 0,
    last block has a singleton sign side. Returns cyclic label sequence."""
    if sum(sum(b) for b in blocks)!=0: raise ValueError
    last=blocks[-1]; neg=1
    if sum(1 for x in last if x<0)!=1:             # negate everything so last has one negative
        blocks=[[-x for x in b] for b in blocks]; last=blocks[-1]; neg=-1
    X=[]; Y=[]   # X: original labels; Y: edges = negated labels
    up=True
    for b in blocks[:-1]:
        pos=sorted([x for x in b if x>0],reverse=True); ng=sorted([x for x in b if x<0])
        if up: X+=pos; Y+=[-x for x in ng]
        else:  X+=ng;  Y+=[-x for x in pos]
        up=not up
    # after processing, paths end at max if last processed block ascended (i.e. up is now False)
    if up and blocks[:-1]:  # ended at minima: exchange and negate edge sequences
        X,Y=[-e for e in Y],[-e for e in X]
    d=-[x for x in last if x<0][0]; us=sorted(x for x in last if x>0)  # largest last
    seq=X+us+[-e for e in reversed(Y)]+[-d]
    return [neg*x for x in seq]

def centered(a,p):
    a%=p; return a if a<=p//2 else a-p

def thm_main(A,p):
    """|C(A)|<=4 construction."""
    S=set(A); C=[a for a in A if (-a)%p not in S]
    if len(C)==0: lam=1
    elif len(C)==3: lam=pow(C[0],-1,p)
    elif len(C)==4: lam=pow((C[0]+C[1])%p,-1,p)
    else: return None
    B=[centered(lam*a,p) for a in A]; Bs=set(B)
    Cc=[x for x in B if -x not in Bs]
    pairs=sorted({abs(x) for x in B if -x in Bs})
    blocks=[[r,-r] for r in pairs]
    if len(Cc)==3:
        key=max(abs(x) for x in Cc)-1   # t
        blocks.append(sorted(Cc))
        blocks.sort(key=lambda b: max(abs(x) for x in b))
    elif len(Cc)==4:
        c0=[centered(lam*C[0],p),centered(lam*C[1],p)]; c1=[x for x in Cc if x not in c0]
        assert sum(c0)==1 and sum(c1)==-1, (c0,c1)
        blocks+= [c0,c1]; blocks.sort(key=lambda b: max(abs(x) for x in b))
    seq=ladder(blocks)
    return [(x*pow(lam,-1,p))%p for x in seq]

print("== main theorem |C(A)|<=4: exhaustive structural enumeration ==")
for p in (5,7,11,13,17,19,23):
    m=p//2; t0=time.time(); cnt=Counter(); fail=0
    elems=list(range(1,p))
    # cores: subsets of size 0,3,4 with zero sum and no inverse pair
    cores=[()]
    for k in (3,4):
        for c in itertools.combinations(elems,k):
            if sum(c)%p==0 and all((-x)%p not in c for x in c): cores.append(c)
    for c in cores:
        used={min(x,p-x) for x in c}; free=[r for r in range(1,m+1) if r not in used]
        for k in range(len(free)+1):
            for P in itertools.combinations(free,k):
                A=list(c)+[r for r in P]+[p-r for r in P]
                if len(A)<2: continue
                seq=thm_main(A,p)
                ok=seq is not None and Counter(seq)==Counter(A) and valid_mod(seq,p)
                cnt[len(c)]+=1; fail+= not ok
    print(p,dict(cnt),"failures",fail,f"{time.time()-t0:.1f}s",flush=True)

print("== Theorem 41 example r=29, p=1009 ==")
r=29; p=1009; M=[r+1]
for j in range(1,r+1): M.append(M[-1]+j+1)
blocks=[[j,M[j-1]+1,-M[j]] for j in range(1,r+1)]
A=[x for b in blocks for x in b]
print("n",len(A),"distinct",len(set(A))==len(A),"inverse pairs",sum(1 for x in A if x>0 and -x in A),"sum",sum(A))
seq=ladder(blocks); v=int_vertices(seq)
print("integer simple",len(set(v))==len(v),"width",max(v)-min(v),"valid mod p",valid_mod(seq,p))
def canon_mass(x,p):
    rr=sorted(v%p for v in x); j=sum(rr)//p; return sum(rr[:len(rr)-j])
print("min canonical mass over dilations",min(canon_mass([l*a for a in A],p) for l in range(1,p)))

print("== random Theorem 39 instances ==")
random.seed(3); bad=0; tests=0
for _ in range(3000):
    # build random dominance-satisfying blocks, rebalance with final singleton block
    blocks=[]; prevM=0; cur=1; used=set()
    for i in range(random.randint(1,6)):
        k=random.randint(1,3); l=random.randint(1,3)
        base=prevM+1
        pos=random.sample(range(base,base+6),k); ng=random.sample(range(base,base+6),l)
        blk=pos+[-x for x in ng]; blocks.append(blk); prevM=max(sum(pos),sum(ng))
    s=sum(sum(b) for b in blocks)
    # final block: positives > prevM, single negative
    us=random.sample(range(prevM+1,prevM+8),random.randint(1,3)); d=sum(us)+s
    if d<=prevM: continue
    blocks.append(us+[-d]); A=[x for b in blocks for x in b]
    if len(set(A))!=len(A): continue
    tests+=1; seq=ladder(blocks); v=int_vertices(seq)
    Ms=[max(sum(x for x in b if x>0),-sum(x for x in b if x<0)) for b in blocks]
    if not (len(set(v))==len(v) and sorted(seq)==sorted(A) and max(v)-min(v)<=Ms[-1]+Ms[-2] if len(Ms)>1 else True): bad+=1
print("tests",tests,"failures",bad)
