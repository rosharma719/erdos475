"""Exact checks for Theorems 47-50 (bounded-width cycle merging)."""
import itertools, sys
from collections import Counter

def verts(seq):
    v=[0]
    for x in seq[:-1]: v.append(v[-1]+x)
    return v
def bw_ok(seq,A):
    v=verts(seq); P=max(A); N=-min(A)
    return sorted(seq)==sorted(A) and sum(seq)==0 and len(set(v))==len(v) and max(v)-min(v)<=P+N-1

def sweep2(X0,Xrem,Xend,Y0,Yrem,Yend,forbX,forbY):
    """two descending paths; advance the higher one; avoid other's current endpoint, other's start/end, reserved."""
    x,y=X0,Y0; Xr=sorted(Xrem); Yr=sorted(Yrem); px=[];py=[]
    Xv={X0}; Yv={Y0}
    while Xr or Yr:
        doX = bool(Xr) and (not Yr or x>=y)
        cur,rem,end,forb,mine,other = (x,Xr,Xend,forbX,Xv,Yv) if doX else (y,Yr,Yend,forbY,Yv,Xv)
        ch=None
        for e in sorted(set(rem),reverse=True):
            nh=cur-e
            if len(rem)==1:
                if nh==end and nh not in other: ch=e
                break
            if nh<=end or nh in other or nh in forb or nh==(Yend if doX else Xend): continue
            ch=e; break
        if ch is None: return None
        rem.remove(ch)
        if doX: x-=ch; px.append(ch); Xv.add(x)
        else: y-=ch; py.append(ch); Yv.add(y)
    return px,py

def lemma471(F,U,G,V,b):
    """cycle 0 -F-> F -X-> b -G-> G+b -(-b)-> G -Y-> 0"""
    r=G+b
    res=sweep2(F,[u for u in U if u!=b],b,G,list(V),0,{r},{r})
    if res is None: return None
    px,py=res
    return [F]+[-e for e in px]+[G,-b]+[-e for e in py]

def has_proper_zero(A):
    n=len(A)
    for k in range(1,n):
        for S in itertools.combinations(A,k):
            if sum(S)==0: return True
    return False

def balance_walk(A):
    pos=sorted([x for x in A if x>0]); neg=sorted([x for x in A if x<0],reverse=True)
    h=0; seq=[]
    while pos or neg:
        x = pos.pop() if (h<0 and pos) or not neg else neg.pop()
        seq.append(x); h+=x
    return seq

def thm47(P,Q,B):
    A=[P,Q]+[-b for b in B]; N=max(B)
    if Q<N:
        # P,Q then negatives avoiding height P
        h=P+Q; rem=sorted(B); seq=[P,Q]
        while rem:
            ch=None
            for b in sorted(rem,reverse=True):
                if len(rem)>1 and h-b==P: continue
                ch=b; break
            rem.remove(ch); h-=ch; seq.append(-ch)
        return seq
    # Q>=N
    # find partition S (sum P), R (sum Q)
    part=None
    for k in range(1,len(B)):
        for S in itertools.combinations(B,k):
            if sum(S)==P: part=(list(S),[b for b in B if b not in S]); break
        if part: break
    if part is None: return balance_walk(A)
    S,R=part
    if len(R)>=2 or Q>N or True:
        pass
    # Subcase A: |R|>=2 ... choose b in R with b != P-Q; apply F=Q,U=R,G=P,V=S
    cands=[]
    for b in R:
        if b<Q and b<P and Q!=b+P and P not in [u for u in R if u!=b]:
            cands.append(('A',lemma471(Q,R,P,S,b)))
    for a in S:
        if a<P and a<Q and P!=a+Q and Q not in [u for u in S if u!=a]:
            cands.append(('B',lemma471(P,S,Q,R,a)))
    for tag,c in cands:
        if c is not None and bw_ok(c,A): return c
    return None

print("== Theorem 47: exhaustive two-positive sets, max |x| <= M ==")
M=int(sys.argv[1]) if len(sys.argv)>1 else 22
tests=fail=0; failures=[]
for N in range(1,M+1):
    others=list(range(1,N))
    for k in range(len(others)+1):
        for Bs in itertools.combinations(others,k):
            B=list(Bs)+[N]; T=sum(B)
            for Q in range(1,T):
                P=T-Q
                if P<=Q or P>M: continue
                A=[P,Q]+[-b for b in B]
                tests+=1
                s=thm47(P,Q,B)
                if s is None or not bw_ok(s,A): fail+=1; failures.append((P,Q,B)) if len(failures)<5 else None
print("tests",tests,"failures",fail,failures)
A=[232,233]+[-i for i in range(1,31)]; s=thm47(233,232,list(range(1,31)))
v=verts(s); print("example {232,233,-1..-30}: valid",bw_ok(s,A),"width",max(v)-min(v),"mod 269 simple",len({x%269 for x in v})==len(v))

print("== Theorem 48: separable merging, all balanced sets max <= 8 ==")
sys.path.insert(0,'.')
def bw_cycle(A):
    P=max(A); N=-min(A); W=P+N-1; L=list(A); n=len(L); seen={0}; out=[]
    def dfs(v,mask,c):
        if c==n: return v==0
        tried=set()
        for i in range(n):
            if mask>>i&1 or v+L[i] in tried: continue
            nv=v+L[i]; tried.add(nv)
            if c==n-1:
                if nv==0: out.append(L[i]); return True
                continue
            if nv<=0 or nv>W or nv in seen: continue
            seen.add(nv); out.append(L[i])
            if dfs(nv,mask|1<<i,c+1): return True
            seen.discard(nv); out.pop()
        return False
    return out if dfs(0,0,0) else None
def subsums(S):
    s={0}
    for x in S: s|={y+x for y in s}
    return s
def balanced_sets(m):
    others=list(range(1,m))+[-x for x in range(1,m+1)]
    for k in range(len(others)+1):
        for S in itertools.combinations(others,k):
            if sum(S)+m==0: yield (m,)+S
parts=ok=0
for m in range(1,9):
    for A in balanced_sets(m):
        A=list(A); n=len(A)
        for k in range(1,n):
            for Bt in itertools.combinations(A,k):
                if sum(Bt) or A[0] not in Bt: continue   # unordered: B contains A[0]
                B=list(Bt); C=[x for x in A if x not in Bt]
                if subsums(B)&subsums(C)!={0}: continue
                parts+=1
                cb=bw_cycle(B); cc=bw_cycle(C)
                def rot(c):
                    v=verts(c); i=v.index(min(v)); return c[i:]+c[:i]
                cb=rot(cb); cc=rot(cc); done=False
                for X,Y in ((cb,cc),(cc,cb)):
                    m2=X[:-1]+[Y[0],X[-1]]+Y[1:]
                    if bw_ok(m2,A): done=True; break
                ok+=done
print("separable partitions",parts,"merged OK",ok)

print("== Theorem 50: single-arc insertion of +-1 into the F_11 cycle (3,9,4,8,2,7) ==")
p=11; cyc=[3,9,4,8,2,7]; good=0; total=0
for rot_ in range(6):
    c=cyc[rot_:]+cyc[:rot_]
    for i in range(len(c)+1):
        for j in range(i,len(c)+1):
            for x in (1,10):
                s=c[:i]+[x]+c[i:j]+[(-x)%p]+c[j:]
                total+=1
                vs=[0]
                for e in s[:-1]: vs.append((vs[-1]+e)%p)
                if len(set(vs))==len(vs): good+=1
print("insertions tried",total,"valid",good)
# but the full 8-element set is rearrangeable:
import itertools as it
S=cyc+[1,10]; found=None
for perm in it.permutations(S[1:]):
    s=[S[0]]+list(perm); vs=[0]
    for e in s[:-1]: vs.append((vs[-1]+e)%p)
    if len(set(vs))==8: found=s; break
print("full set {2,3,4,7,8,9,1,10} rearrangeable:",found)
