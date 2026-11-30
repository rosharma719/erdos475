"""Local non-saturation, combinatorial form. For zero-sum A in F_p with minimum atom C:
EXACT: exists simple cyclic ordering of B=A\\C, edge y->z, ordering of C and cut j with
       y+w_i not in V (1<=i<=j) and z+w_i not in V (j<=i<=k-1).
CONE-STYLE: same but every proper prefix avoids BOTH (y+w_i, z+w_i not in V) -- the certificate form of the cone theorem.
Also: does EVERY simple ordering of B admit exact local absorption somewhere? (fixed-V version)"""
import itertools, sys, time
def simple_orders(B,p):
    first=B[0]; out=[]
    for perm in itertools.permutations(B[1:]):
        s=(first,)+perm; v=0; seen={0}; ok=True
        for x in s[:-1]:
            v=(v+x)%p
            if v in seen: ok=False; break
            seen.add(v)
        if ok: out.append(s)
    return out
def verts(s,p):
    v=[0]
    for x in s[:-1]: v.append((v[-1]+x)%p)
    return v
def local_ok(Vs,edges,C,p,cone=False):
    k=len(C)
    for co in itertools.permutations(C):
        w=[];s=0
        for x in co[:-1]: s=(s+x)%p; w.append(s)
        for y,z in edges:
            if cone:
                if all((y+x)%p not in Vs and (z+x)%p not in Vs for x in w): return True
                continue
            for j in range(1,k):
                if all((y+w[i-1])%p not in Vs for i in range(1,j+1)) and all((z+w[i-1])%p not in Vs for i in range(j,k)):
                    return True
    return False
P=int(sys.argv[1]); NMAX=int(sys.argv[2])
for p in [q for q in (7,11,13,17,19) if q<=P]:
    t0=time.time(); inst=0; exact_fail=[]; cone_fail=0; fixedV_bad=0; fixedV_tot=0
    for n in range(5,NMAX+1):
        for A in itertools.combinations(range(1,p),n):
            if sum(A)%p: continue
            zs=[S for k in range(1,n) for S in itertools.combinations(A,k) if sum(S)%p==0]
            if not zs: continue
            k=min(len(S) for S in zs)
            for C in [S for S in zs if len(S)==k]:
                B=[x for x in A if x not in C]
                if len(B)<2: continue
                inst+=1; ords=simple_orders(B,p)
                ex=False; co=False
                for s in ords:
                    v=verts(s,p); Vs=set(v); edges=[(v[i],v[(i+1)%len(v)]) for i in range(len(v))]
                    e=local_ok(Vs,edges,list(C),p)
                    fixedV_tot+=1; fixedV_bad+= not e
                    ex|=e
                    if not co: co=local_ok(Vs,edges,list(C),p,cone=True)
                if not ex: exact_fail.append((A,C))
                cone_fail+= not co
    print(f"p={p}: (A,min atom) instances {inst}; EXACT local absorption fails {len(exact_fail)} {exact_fail[:3]}; cone-style certificate fails {cone_fail}; fixed simple B-orders with no local absorption {fixedV_bad}/{fixedV_tot} ({time.time()-t0:.0f}s)",flush=True)
