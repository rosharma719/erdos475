import itertools, random
from fractions import Fraction as Fr
exec(open('phase_checks.py').read().split('random.seed(5)')[0])
def verts(s):
    v=[0]
    for x in s[:-1]: v.append(v[-1]+x)
    return v
s=[3,-5,8,-1,-4,-6,7,-2]; v=verts(s)
print("repaired Thm64 ordering: multiset",sorted(s)==sorted([8,3,7,-4,-6,-2,-5,-1]),"distinct",len(set(v))==len(v),"vertices",v,"width",max(v)-min(v),"<= 13")
# pair repair: U order (8,3 | 7) with block {8,3} orientable, V fixed (4,6,2,5,1): brute force orientations x phases
V=[4,6,2,5,1]; ok=[]
for uo in ([8,3,7],[3,8,7]):
    for th2 in range(1,36,2):
        if collisions(phase_walk(uo,V,th2))==0: ok.append((tuple(uo),th2/2))
print("pair-repair solutions (U order, phase):",ok)
# Theorem 66 sanity: q_B(t)=Pr(random permutation of B has a prefix of mass t) <= 27/m ?
def qmax(B):
    m=len(B); best=Fr(0)
    sums={}
    for k in range(1,m+1):
        for S in itertools.combinations(B,k):
            sums[sum(S)]=sums.get(sum(S),0)+Fr(1,1)/Fr(len(list(itertools.combinations(range(m),k))))
    for t,q in sums.items():
        if t<sum(B): best=max(best,q)
    return best
random.seed(2); worst=0
for m in range(2,13):
    for _ in range(60 if m<11 else 15):
        B=random.sample(range(1,3*m+1),m); r=qmax(B)*m
        worst=max(worst,r)
    B=list(range(1,m+1)); worst=max(worst,qmax(B)*m)
print("max over tested blocks of m * max_t q_B(t):",float(worst),"(claimed <= 27)")
