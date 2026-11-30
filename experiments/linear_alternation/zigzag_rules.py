import itertools, sympy
def valid(seq,p):
    vals=[seq[0]%p]
    for i in range(1,len(seq)): vals+= [(seq[i-1]+seq[i])%p, seq[i]%p]
    return len(set(vals))==len(vals) and 0 not in vals
def rules(ds):
    ds=sorted(ds); r=len(ds)
    out={}
    out['inc_pos']=ds
    out['dec_pos']=ds[::-1]
    out['inc_alt']=[d if i%2==0 else -d for i,d in enumerate(ds)]
    inter=[]; lo,hi=0,r-1
    while lo<=hi:
        inter.append(ds[hi]); 
        if lo!=hi: inter.append(ds[lo])
        lo+=1; hi-=1
    out['hi_lo_pos']=inter
    out['hi_lo_alt']=[d if i%2==0 else -d for i,d in enumerate(inter)]
    odd=ds[0::2]; even=ds[1::2]
    out['odd_inc_even_dec']=odd+even[::-1]
    out['odd_inc_even_dec_neg']=odd+[-d for d in even[::-1]]
    return out
stats={}
for p in sympy.primerange(5,32):
    h=(p-1)//2
    for r in range(2,h+1):
        for S in itertools.combinations(range(1,h+1),r):
            for name,seq in rules(S).items():
                st=stats.setdefault(name,[0,0]); st[1]+=1
                if not valid(seq,p): st[0]+=1
for k,(f,t) in stats.items(): print(f"{k:24s} failures {f}/{t}")
