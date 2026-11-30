import itertools
def dims(m,patterns,sr,sf):
    # dimension of image of projector sum_g chi(g) g on span of patterns; chi(rot)=sr, chi(refl)=sf
    seen=set(); d=0
    for e in patterns:
        if e in seen: continue
        orb={}
        # dihedral group elements: rotations k, and reflection then rotation
        for k in range(m):
            r=e[k:]+e[:k]; orb.setdefault(r,[]).append(sr**k)
            f=tuple(reversed(e)); fr=f[k:]+f[:k]; orb.setdefault(fr,[]).append(sf*sr**k)
        seen|=set(orb)
        # projector of e nonzero iff stabilizer characters all 1  <=> coefficient of e itself sums nonzero
        if sum(orb[e])!=0: d+=1
    return d
for m in (11,12):
    bal=[]
    for e in itertools.product((0,1,2),repeat=m):
        if e.count(0)==e.count(2) and e!=tuple([1]*m): bal.append(e)
    binr=[e for e in itertools.product((0,1),repeat=m)]
    for sr in (1,-1):
        for sf in (1,-1):
            print(f"m={m} rot {sr:+d} refl {sf:+d}: balanced {dims(m,bal,sr,sf)}, binary {dims(m,binr,sr,sf)}",flush=True)
