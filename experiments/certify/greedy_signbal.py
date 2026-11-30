"""Deterministic greedy sign balancing on inverse-free sets: at h<0 take a positive, at h>=0 a negative,
choosing by a fixed rule among labels that do not create a repeated vertex (no backtracking)."""
import sys,time
exec(open('invfree_signbal.py').read().split("M=int(sys.argv[1])")[0])
def greedy(A,rule):
    pos=sorted(a for a in A if a>0); neg=sorted((a for a in A if a<0),reverse=True)  # neg by magnitude asc
    h=0; seen={0}; n=len(A)
    for c in range(n):
        L=pos if h<0 else neg
        cands=[x for x in L if (c==n-1 and h+x==0) or (c<n-1 and h+x!=0 and h+x not in seen)]
        if not cands: return False
        x = rule(cands,h)
        L.remove(x); h+=x; seen.add(h)
    return h==0
rules={'largest':lambda c,h:max(c,key=abs),'smallest':lambda c,h:min(c,key=abs),
       'closest-to-0':lambda c,h:min(c,key=lambda x:abs(h+x))}
M=int(sys.argv[1])
for m in range(3,M+1):
    S=sets(m); out=[]
    for name,r in rules.items():
        f=sum(not greedy(A,r) for A in S); out.append(f"{name}:{f}")
    print(m,len(S),"failures by rule",out,flush=True)
