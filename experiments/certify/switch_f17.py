import itertools
p=17
def run(blocks):
    ok=[]
    for flips in itertools.product((0,1),repeat=len(blocks)):
        seq=[]
        for (a,b),f in zip(blocks,flips): seq+= [b,a] if f else [a,b]
        v=[0]; s=0
        for x in seq[:-1]: s=(s+x)%p; v.append(s)
        if len(set(v))==len(v): ok.append((flips,v))
    return ok
B1=[(11,12),(6,8),(9,15),(1,4),(16,3)]
els=[x for b in B1 for x in b]
print("distinct:",len(set(els))==10,"sum:",sum(els)%p,"differences +-:",sorted({min((a-b)%p,(b-a)%p) for a,b in B1}))
print("original order: valid orientations",len(run(B1)),"of 32")
B2=[(11,12),(8,6),(15,9),(16,3),(1,4)]
r=run(B2); print("repaired order: valid orientations",len(r))
for f,v in r: print("  flips",f,"vertices",v)
