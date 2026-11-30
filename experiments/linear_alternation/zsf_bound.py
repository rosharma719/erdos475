import itertools, random
from math import factorial
from collision_decomp import G_B1
def zero_sum_free(R,p):
    return all(sum(S)%p for r in range(1,len(R)+1) for S in itertools.combinations(R,r))
random.seed(9); checked=0; ok=True; ok3=True; minratio=1
for p in (11,13,17):
    for n in (4,5,6,7):
        sets=[list(c) for c in itertools.combinations(range(1,p),n) if sum(c)%p==0]
        random.shuffle(sets)
        for A in sets[:40]:
            pair=None
            for a,b in itertools.permutations(A,2):
                R=[x for x in A if x not in (a,b)]
                if zero_sum_free(R,p): pair=(a,b,R); break
            if not pair: continue
            a,b,R=pair; z=(-a)%p
            avoid=0
            for perm in itertools.permutations(R):
                s=0; hit=False
                for x in perm: s=(s+x)%p; hit|= (s==z)
                avoid+= not hit
            frac=avoid/factorial(len(R)); minratio=min(minratio,frac); ok3&= frac>=1/3
            G=G_B1(A,p)[0]; ok&= 3*G>=factorial(n-2); checked+=1
print(f"sets satisfying hypothesis checked: {checked}; G(A) >= (n-2)!/3 always: {ok}; >=1/3 of perms of R avoid z: {ok3} (min fraction {minratio:.3f})")
