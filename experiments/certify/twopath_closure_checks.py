import itertools, sys, time
def pathverts(start,order):
    v=[start]
    for e in order: v.append(v[-1]+e)
    return v
def exists_disjoint(a,E,c,F):
    PF=[set(pathverts(c,o)) for o in itertools.permutations(F)]
    for oe in itertools.permutations(E):
        VX=set(pathverts(a,oe))
        if any(not (VX&s) for s in PF): return True
    return False
def predicted(a,E,c,F):
    b=a+sum(E); d=c+sum(F)
    if b>d: a,E,c,F,b,d=c,F,a,E,d,b     # rename so that b<d
    return not (set(F)=={a-c,b-c} and c<a<b<d)
t0=time.time(); tot=mis=exc=0
for E in (s for k in range(1,5) for s in itertools.combinations(range(1,9),k)):
    for F in (s for k in range(1,5) for s in itertools.combinations([x for x in range(1,9) if x not in E],k)):
        a=0; b=sum(E)
        for c in range(-sum(F),b+1):
            d=c+sum(F)
            if len({a,b,c,d})<4: continue
            tot+=1; pr=predicted(a,E,c,F); ex=exists_disjoint(a,E,c,F)
            exc+= not pr; mis+= pr!=ex
print(f"Thm107: {tot} endpoint configurations (|E|,|F|<=4, magnitudes<=8), predicted exceptions {exc}, mismatches vs brute force {mis}, {time.time()-t0:.0f}s")
# three-path counterexample
E1,E2,E3=(3,5),(1,6),(2,4); ok=False
for o1 in itertools.permutations(E1):
    for o2 in itertools.permutations(E2):
        for o3 in itertools.permutations(E3):
            S=[set(pathverts(0,o1)),set(pathverts(3,o2)),set(pathverts(5,o3))]
            if not (S[0]&S[1] or S[0]&S[2] or S[1]&S[2]): ok=True
print("three-path example has a disjoint construction:",ok)
s=[1,6,-3,-2,7,-4,-5]; v=pathverts(0,s[:-1]); print("7-element ordering vertices",v,"distinct",len(set(v))==7,"width",max(v)-min(v))
# Theorem 110 statement check by BW search
exec(open('merging_checks.py').read().split('print("== Theorem 47')[0])
exec(open('merging_checks.py').read().split('print("== Theorem 48: separable merging, all balanced sets max <= 8 ==")')[1].split('def subsums')[0].replace('sys.path.insert(0,\'.\')',''))
cnt=bad=0; t0=time.time()
for k in range(1,9):
    for Vs in itertools.combinations(range(1,13),k):
        T=sum(Vs)-1
        for Q in range(2,T):
            P=T-Q
            if P<=Q or Q in Vs and False: continue
            A=[1,Q,P]+[-v for v in Vs]
            if len(set(A))<len(A): continue
            cnt+=1
            c=bw_cycle(A)
            if c is None or not bw_ok(c,A): bad+=1
print(f"Thm110 statement: {cnt} sets {{1,Q,P}} u -V with V in {{1..12}}, |V|<=8: BW failures {bad} ({time.time()-t0:.0f}s)")
