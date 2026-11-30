import random, math, itertools
random.seed(5); viol=0; n=0; worst=0
for p in (31,61,101):
    for r in range(1,13):
        for _ in range(20):
            d=[random.randint(1,p-1) for _ in range(r)]; c=random.randrange(p)
            # exact Pr(c + sum xi_j d_j = 0)
            dist={0:1}
            for dj in d:
                new={}
                for s,v in dist.items():
                    new[s]=new.get(s,0)+v; new[(s+dj)%p]=new.get((s+dj)%p,0)+v
                dist=new
            pr=dist.get((-c)%p,0)/2**r
            bound=1/p+math.sqrt(2/(math.pi*r)); n+=1
            viol+= pr>bound+1e-12; worst=max(worst,pr/bound)
print(f"cases {n}; violations {viol}; max Pr/bound {worst:.3f}")
