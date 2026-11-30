import itertools, random, sys, time
from math import factorial
exec(open('merger_variants.py').read().split('M=int(sys.argv[1])')[0])   # balanced_sets
def rule_ok(h,a): return (a>0 and h<0) or (a<0 and h>=0)
def phase_cycles(labels,lo,hi,count=False,limit=None):
    """embedded simple cycles in the phase graph on [lo,hi] using exactly `labels`; each cycle counted once (rooted at min vertex)."""
    L=list(labels); n=len(L); out=[]
    for s in range(lo,hi+1):
        seen={s}; seq=[]
        def dfs(h,mask,c):
            if c==n: 
                if h==s: out.append((s,tuple(seq)))
                return
            for i in range(n):
                if mask>>i&1: continue
                a=L[i]
                if not rule_ok(h,a): continue
                nh=h+a
                if c==n-1:
                    if nh==s: seq.append(a); dfs(nh,mask|1<<i,c+1); seq.pop()
                    continue
                if nh<=s or nh>hi or nh in seen: continue
                seen.add(nh); seq.append(a); dfs(nh,mask|1<<i,c+1); seq.pop(); seen.discard(nh)
        dfs(s,0,0)
        if limit and len(out)>=limit: break
    return out
def vset(c):
    s,seq=c; v=[s]
    for a in seq[:-1]: v.append(v[-1]+a)
    return set(v)
def closed_walks(A,lo,hi):
    """embedded cyclic closed walks using every label once (vertices may repeat), via sequences/n"""
    n=len(A); cnt=0
    for s in range(lo,hi+1):
        for perm in itertools.permutations(A):
            h=s; ok=True
            for a in perm:
                if not rule_ok(h,a): ok=False; break
                h+=a
                if not lo<=h<=hi: ok=False; break
            if ok and h==s: cnt+=1
    return cnt//n
def set_partitions(lst):
    if not lst: yield []; return
    first=lst[0]
    for k in range(len(lst)):
        for comb in itertools.combinations(lst[1:],k):
            block=[first]+list(comb); rest=[x for x in lst[1:] if x not in comb]
            for p in set_partitions(rest): yield [block]+p
def kappa(k,adj):
    # (-1)^{k-1} * sum over partitions of {0..k-1} into independent sets of (-1)^{|P|-1}(|P|-1)!
    tot=0
    for P in set_partitions(list(range(k))):
        if all(not adj[i][j] for B in P for i in B for j in B if i<j):
            tot+=(-1)**(len(P)-1)*factorial(len(P)-1)
    return (-1)**(k-1)*tot
def cluster_sum(A,lo,hi):
    tot=0
    for P in set_partitions(sorted(A)):
        if len(P)<2 or any(sum(B)!=0 for B in P): continue
        fam=[phase_cycles(B,lo,hi) for B in P]
        if any(not f for f in fam): continue
        for choice in itertools.product(*fam):
            vs=[vset(c) for c in choice]; k=len(vs)
            adj=[[bool(vs[i]&vs[j]) for j in range(k)] for i in range(k)]
            tot+=kappa(k,adj)
    return tot
# (b),(c): identity checks on small sets
print("set | W formula | W brute | S | cluster sum | W==S+D")
bad=0; tested=0
for m in range(2,5):
    for A in balanced_sets(m):
        A=list(A)
        if len(A)>7: continue
        P=max(A); N=-min(A); lo,hi=-N,P-1
        U=[a for a in A if a>0]; T=sum(U); r=len(U); s=len(A)-r
        Wf=T*factorial(r-1)*factorial(s-1); Wb=closed_walks(A,lo,hi)
        S=len(phase_cycles(A,lo,hi)); D=cluster_sum(A,lo,hi)
        tested+=1; ok=(Wf==Wb==S+D); bad+= not ok
        if len(A)<=6 or not ok: print(sorted(A),Wf,Wb,S,D,ok)
print("identity tests",tested,"failures",bad)
# (a) S_asym: strict rule, any start, non-symmetric sets
M=int(sys.argv[1])
for m in range(2,M+1):
    t=time.time(); n=f=0; ex=[]
    for A in balanced_sets(m):
        if set(A)=={-x for x in A}: continue
        n+=1
        if not phase_cycles(list(A),-max(-x for x in A),max(A)-1,limit=1): f+=1; ex.append(A)
    print(f"S_asym m={m}: non-symmetric {n}, no strict-rule simple cycle: {f} {ex[:3]} ({time.time()-t:.0f}s)",flush=True)
