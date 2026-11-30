"""Richness invariant P+: for every positive x in A there is a BW cycle (width <= maxA-minA-1)
whose minimum vertex is followed by the edge x.  Tests: (1) existence; (2) adversarial merge closure."""
import sys, time, itertools
exec(open('merger_variants.py').read().split('M=int(sys.argv[1])')[0])
def W_(L): return max(L)-min(L)-1
def first_cycle(L,x):
    """DFS for BW cycle starting at min vertex 0 with first edge x"""
    W=W_(L); rest=list(L); rest.remove(x); n=len(rest); seen={0,x}
    if x>W: return False
    def dfs(v,mask,c):
        if c==n-1:
            i=[k for k in range(n) if not mask>>k&1][0]; return v+rest[i]==0
        for i in range(n):
            if mask>>i&1: continue
            nv=v+rest[i]
            if nv<=0 or nv>W or nv in seen: continue
            seen.add(nv)
            if dfs(nv,mask|1<<i,c+1): return True
            seen.discard(nv)
        return False
    return dfs(x,0,0) if n>0 else x==0
def okz(s,A,z):
    v=[0]
    for e in s[:-1]: v.append(v[-1]+e)
    if len(set(v))!=len(v) or max(v)-min(v)>W_(A): return False
    i=v.index(min(v)); return s[i]==z
def merge_ok(b,c,A,z):
    for X,Y in ((b,c),(c,b)):
        for i in range(len(X)):
            br=X[i:]+X[:i]
            for j in range(len(Y)):
                cr=Y[j:]+Y[:j]
                if okz(br[:-1]+[cr[0],br[-1]]+cr[1:],A,z): return True
    return False
def fam(L):
    cs=cycles(L,W_(L),2000)
    F={}
    for c in cs: F.setdefault(c[0],[]).append(c)
    return F,len(cs)<2000
def adversary_wins(FB,FC,A,z):
    xs=sorted(FB); ys=sorted(FC)
    good={}  # (x,i)->set of (y,j) good
    for x in xs:
        for i,s in enumerate(FB[x]):
            good[(x,i)]={(y,j) for y in ys for j,t in enumerate(FC[y]) if merge_ok(s,t,A,z)}
    # adversary picks one sigma per x and one tau per y with no good pair
    def rec(k,banned):
        if k==len(xs):
            return all(any((y,j) not in banned for j in range(len(FC[y]))) for y in ys)
        x=xs[k]
        for i in range(len(FB[x])):
            nb=banned|good[(x,i)]
            if all(any((y,j) not in nb for j in range(len(FC[y]))) for y in ys) and rec(k+1,nb): return True
        return False
    return rec(0,frozenset())
mode=sys.argv[1]; M=int(sys.argv[2])
for m in range(2,M+1):
    t=time.time()
    if mode=='exist':
        n=f=0; bad=[]
        for A in balanced_sets(m):
            for x in set(a for a in A if a>0):
                n+=1
                if not first_cycle(list(A),x): f+=1; bad.append((A,x)) if len(bad)<4 else None
        print("exist",m,"(set,x) pairs",n,"no cycle with x out of min:",f,bad,f"{time.time()-t:.1f}s",flush=True)
    else:
        n=good=0; bad=[]; trunc=0
        for A in balanced_sets(m):
            A=list(A); sp=list(zero_splits(A))
            if not sp: continue
            n+=1; allz=True
            for z in sorted(set(a for a in A if a>0)):
                zok=False
                for B,C in sp:
                    FB,fb=fam(B); FC,fc=fam(C); trunc+= not(fb and fc)
                    if not adversary_wins(FB,FC,A,z): zok=True; break
                if not zok: allz=False; bad.append((A,z)); break
            good+=allz
        print("closure",m,"splittable",n,"closed",good,"fails",bad[:4],"truncated fams",trunc,f"{time.time()-t:.1f}s",flush=True)
