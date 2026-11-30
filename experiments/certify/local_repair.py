import itertools, sys
exec(open('local_absorb.py').read().split('P=int(sys.argv[1])')[0])
def is_simple(s,p):
    v=verts(s,p); return len(set(v))==len(v)
def absorbs(s,C,p):
    v=verts(s,p); Vs=set(v); edges=[(v[i],v[(i+1)%len(v)]) for i in range(len(v))]
    return local_ok(Vs,edges,C,p)
for p in (11,13):
    bad=0; adj_fix=0; anyswap_fix=0; nofix=[]
    for n in range(5,10):
        for A in itertools.combinations(range(1,p),n):
            if sum(A)%p: continue
            zs=[S for k in range(1,n) for S in itertools.combinations(A,k) if sum(S)%p==0]
            if not zs: continue
            k=min(len(S) for S in zs)
            for C in [S for S in zs if len(S)==k]:
                B=[x for x in A if x not in C]
                if len(B)<3: continue
                for s in simple_orders(B,p):
                    if absorbs(s,list(C),p): continue
                    bad+=1; m=len(s)
                    nb_adj=[s[:i]+(s[i+1],s[i])+s[i+2:] for i in range(m-1)]+[(s[-1],)+s[1:-1]+(s[0],)]
                    if any(is_simple(t,p) and absorbs(t,list(C),p) for t in nb_adj): adj_fix+=1; continue
                    nb_any=[]
                    for i in range(m):
                        for j in range(i+1,m):
                            t=list(s); t[i],t[j]=t[j],t[i]; nb_any.append(tuple(t))
                    if any(is_simple(t,p) and absorbs(t,list(C),p) for t in nb_any): anyswap_fix+=1
                    else: nofix.append((A,C,s))
    print(f"p={p}: failing simple B-orders {bad}; fixed by one adjacent (cyclic) swap {adj_fix}; by one arbitrary swap {anyswap_fix}; not fixed {len(nofix)} {nofix[:2]}",flush=True)
