import itertools
from collections import Counter
from escape_rigidity import analyse
for p,n in [(11,8),(13,9),(13,10)]:
    sets=[c for c in itertools.combinations(range(1,p),n) if sum(c)%p==0 and 1 in c]
    tot=Counter(); rigid_examples=[]
    for A in sets[: (len(sets) if n<10 else 4)]:
        r=analyse(list(A),p); tot+=r
        if r['blocked, RIGID']: rigid_examples.append(A)
    print(f"p={p} n={n} ({len(sets)} normalized sets, ran {min(len(sets), len(sets) if n<10 else 4)}): {dict(tot)}; sets with rigid blocked cycles: {rigid_examples[:3]}",flush=True)
