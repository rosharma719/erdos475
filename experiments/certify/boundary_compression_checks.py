"""Independent exact checks of the two-ended boundary compression report (Theorems 33-38)."""
import itertools, random, sys, time, math
from collections import Counter

def valid_mod(seq,p):
    s=0; seen=set()
    for x in seq:
        if s in seen: return False
        seen.add(s); s=(s+x)%p
    return s==0 and len(seen)==len(seq)

def canon(x,p):
    r=sorted(v%p for v in x); j=sum(r)//p
    U=r[:len(r)-j]; W=[p-v for v in r[len(r)-j:]]
    return U,W,sum(U)

def pair33(U,W,T,k):
    cu,cw=Counter(U),Counter(W)
    for a in set(U):
        for b in set(W):
            if a<=k or b<=k or a==b or a+b==T: continue
            D=T-a-b; cu[a]-=1; cw[b]-=1
            ok = cu[D]<=0 and cw[D]<=0
            cu[a]+=1; cw[b]+=1
            if ok: return a,b
    return None

def sweep(arms,forbid_fn):
    """arms: list of dicts {h, rem(list), target}. Advance lower unfinished arm; avoid forbidden heights.
    forbid_fn(i, arms) -> set of forbidden heights for arm i (excluding its own target on last step)."""
    paths=[[],[]]
    while any(ar['rem'] for ar in arms):
        live=[i for i in (0,1) if arms[i]['rem']]
        i=min(live,key=lambda i:arms[i]['h'])
        ar=arms[i]; F=forbid_fn(i,arms)
        choice=None
        for e in sorted(set(ar['rem'])):
            nh=ar['h']+e
            if len(ar['rem'])>1 and (nh in F or nh==ar['target']): continue
            if len(ar['rem'])==1 and nh!=ar['target']: continue
            choice=e; break
        if choice is None: return None
        ar['rem'].remove(choice); ar['h']+=choice; paths[i].append(choice)
    return paths

def one_switch(U,W,T,a,b):
    q=a+b
    arms=[dict(h=a,rem=[u for u in U],target=T),dict(h=b,rem=[w for w in W],target=T)]
    arms[0]['rem'].remove(a); arms[1]['rem'].remove(b)
    P=sweep(arms,lambda i,ar:{ar[1-i]['h'],q})
    if P is None: return None
    edges=[a]+P[0]+[-w for w in reversed(P[1])]+[-b]
    return edges[1:-1]+[edges[0],edges[-1]]          # switch at height 0

def two_switch(U,W,T,a,b,c,d):
    F,G,q,r=T-c,T-d,a+b,T-c-d
    Ur=list(U); Wr=list(W)
    for v,L in ((a,Ur),(c,Ur),(b,Wr),(d,Wr)): L.remove(v)
    arms=[dict(h=a,rem=Ur,target=F),dict(h=b,rem=Wr,target=G)]
    tg=[F,G]
    P=sweep(arms,lambda i,ar:{ar[1-i]['h'],tg[1-i],q,r})
    if P is None: return None
    edges=[a]+P[0]+[c,-d]+[-w for w in reversed(P[1])]+[-b]
    k=edges.index(c); edges[k],edges[k+1]=edges[k+1],edges[k]   # switch at height T
    return edges[1:-1]+[edges[0],edges[-1]]

def sig3(E):
    return {sum(S) for t in range(4) for S in itertools.combinations(E,t)}

def cond38(U,W,T,a,b,c,d,p):
    F,G,q,r=T-c,T-d,a+b,T-c-d
    if a==b or F==G or a==G or b==F or q==r or {q,r}&{a,b,F,G}: return False
    Up=list(U); Wp=list(W); Up.remove(a); Up.remove(c); Wp.remove(b); Wp.remove(d)
    if {F-G,F-q,F-r}&sig3(Up) or {G-F,G-q,G-r}&sig3(Wp): return False
    return max(F,G,q)-min(a,b,r)<p

def find38(U,W,T,p):
    for a,c in itertools.permutations(U,2):
        for b,d in itertools.permutations(W,2):
            if cond38(U,W,T,a,b,c,d,p): return a,b,c,d
    return None

print("== 24-element example ==")
p=151; U=[1,2,7,11,12,13,14,18,19,26,29,30]; W=[5,6,8,11,12,16,17,18,19,20,24,26]
A=[u%p for u in U]+[(-w)%p for w in W]
print("sums",sum(U),sum(W),"n",len(A),"distinct nonzero",len(set(A))==24 and 0 not in A,"sum mod p",sum(A)%p)
mus=[]; one=0
for lam in range(1,p):
    Uc,Wc,T=canon([lam*x for x in A],p); mus.append(T)
    if p<=T<2*p and pair33(Uc,Wc,T,T-p): one+=1
print("min canonical mass over dilations",min(mus),"; dilations with T<p:",sum(t<p for t in mus),"; one-switch-qualifying dilations:",one)
Uc,Wc,T=canon(A,p); print("canonical lift at lambda=1 equals (U,W):",sorted(Uc)==sorted(U) and sorted(Wc)==sorted(W),"T",T)
print("Theorem 38 conditions for (29,26,7,6):",cond38(U,W,182,29,26,7,6,p))
seq=[-26,1,2,11,13,12,14,18,19,26,30,-6,7,-24,-20,-19,-18,-17,-16,-12,-11,-8,-5,29]
v=list(itertools.accumulate([0]+seq[:-1]))
print("stated ordering: multiset ok",Counter(seq)==Counter(U+[-w for w in W]),"int vertices distinct",len(set(v))==24,
      "range",min(v),max(v),"valid mod p",valid_mod(seq,p))
o=two_switch(U,W,182,29,26,7,6); print("my two-switch construction valid mod p:",o is not None and valid_mod(o,p))

print("== Lemma 34.1 brute force (4-sets, sums <= T, T <= 34) ==")
bad=0
for T in range(10,35):
    for A4 in itertools.combinations(range(1,T),4):
        if sum(A4)>T: continue
        for B4 in itertools.combinations(range(1,T),4):
            if sum(B4)>T: continue
            vals={x+y for x in A4 for y in B4 if x!=y and 2*(x+y)<=T}
            if len(vals)<3: bad+=1
print("weak-form violations (needs 3 distinct sums <= T/2):",bad)

print("== Theorem 34 random multisets ==")
random.seed(7); bad=tests=0
for _ in range(20000):
    p=random.choice([29,31,37,41,43]); k=random.randrange(0,p//3); T=p+k
    def arm():
        if p-k-1<4: return None
        big=random.sample(range(k+1,p),4)
        rest=T-sum(big)
        if rest<0: return None
        L=big[:]
        while rest>0:
            x=random.randint(1,min(rest,p-1)); L.append(x); rest-=x
        return L
    U=arm(); W=arm()
    if U is None or W is None: continue
    tests+=1
    if pair33(U,W,T,k) is None: bad+=1
print("tests",tests,"no Theorem-33 pair:",bad)

print("== exhaustive canonical audit (every zero-sum subset of F_p^x, dilation 1) ==")
for p in [int(a) for a in sys.argv[1:]] or [11,13,17,19]:
    t0=time.time(); st=Counter()
    for mask in range(1,1<<(p-1)):
        S=[i+1 for i in range(p-1) if mask>>i&1]
        if len(S)<3 or sum(S)%p: continue
        U,W,T=canon(S,p)
        if not (p<=T<2*p): continue
        n=len(S); k=T-p; st['band T in [p,2p)']+=1
        Up=[u for u in U if u>k]; Wp=[w for w in W if w>k]
        pr=pair33(U,W,T,k)
        if pr:
            st['thm33 pair']+=1
            o=one_switch(U,W,T,*pr)
            if o is None or not valid_mod(o,p): st['CONSTRUCTION FAILURE']+=1
        else:
            pr2=find38(U,W,T,p) if n<=16 else None
            if pr2:
                st['no 33 pair, thm38 anchors']+=1
                o=two_switch(U,W,T,*pr2)
                if o is None or not valid_mod(o,p): st['38 CONSTRUCTION FAILURE']+=1
            else: st['neither']+=1
        h35=len(Up)>=3 and len(Wp)>=3
        h36=(len(Up)>=5 and len(Wp)>=2) or (len(Wp)>=5 and len(Up)>=2)
        h37=n>max(2*k+6,k*(k+1)//2)
        for name,h in (('35',h35),('36',h36),('37',h37)):
            if h:
                st['hyp'+name]+=1
                if pr is None and n!=6: st['VIOLATION '+name]+=1
    print(p,dict(st),f"{time.time()-t0:.1f}s",flush=True)

print("== Theorem 37 band endpoints ==")
for n in (23,50,100,200,500,1000):
    K=max(k for k in range(0,n) if n>max(2*k+6,k*(k+1)//2)); print(n,"excluded p..p+%d"%K)
