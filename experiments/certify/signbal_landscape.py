"""Exchange landscape for inverse-free sign balancing.
State = (order of U, order of V). Walk: h<0 -> next u, else next v. Potential = n - #distinct vertices.
Question: is every non-solution state improvable by one adjacent swap in one sign order (no bad local minima)?
Variants of the move set: adjacent swaps; any transposition; also lexicographic first-collision potential."""
import sys, itertools, time
exec(open('invfree_signbal.py').read().split("M=int(sys.argv[1])")[0])
def walk(uo,vo):
    i=j=0; h=0; vs=[0]; a=len(uo); b=len(vo)
    while i+j<a+b-1:
        if h<0: h+=uo[i]; i+=1
        else: h-=vo[j]; j+=1
        vs.append(h)
    return vs
def pot(uo,vo):
    vs=walk(uo,vo); return len(vs)-len(set(vs))
def first_coll(uo,vo):
    vs=walk(uo,vo); seen=set()
    for k,x in enumerate(vs):
        if x in seen: return -k     # larger (later) first collision = better
        seen.add(x)
    return 1
def nbrs(o,mode):
    n=len(o)
    if mode=='adj':
        for i in range(n-1):
            t=list(o); t[i],t[i+1]=t[i+1],t[i]; yield tuple(t)
    else:
        for i in range(n):
            for j in range(i+1,n):
                t=list(o); t[i],t[j]=t[j],t[i]; yield tuple(t)
M=int(sys.argv[1]); mode=sys.argv[2]; P=sys.argv[3]
f = pot if P=='count' else (lambda u,v: -first_coll(u,v))
for m in range(3,M+1):
    t0=time.time(); S=sets(m); badsets=0; badstates=0; states=0; ex=None
    for A in S:
        U=[a for a in A if a>0]; V=[-a for a in A if a<0]
        if len(U)>6 or len(V)>6: continue
        bad=False
        for uo in itertools.permutations(U):
            for vo in itertools.permutations(V):
                p=f(uo,vo)
                sol = pot(uo,vo)==0
                if sol: continue
                states+=1
                if not (any(f(u2,vo)<p for u2 in nbrs(uo,mode)) or any(f(uo,v2)<p for v2 in nbrs(vo,mode))):
                    badstates+=1; bad=True
                    if ex is None: ex=(A,uo,vo,walk(uo,vo))
        badsets+=bad
    print(f"m={m} mode={mode} pot={P} sets {len(S)} non-solution states {states} bad local minima {badstates} sets with one {badsets} eg {ex} {time.time()-t0:.1f}s",flush=True)
