import itertools
p=11; o=[8,3,5,10,6,2,1,7,9,4]
def verts(seq):
    v=[0]; s=0
    for a in seq[:-1]: s=(s+a)%p; v.append(s)
    return v
def defect(seq): return len(seq)-len(set(verts(seq)))
print("sum mod 11:",sum(o)%p,"vertices:",verts(o),"defect:",defect(o))
hist={}
for i,j in itertools.combinations(range(10),2):
    s=o[:]; s[i],s[j]=s[j],s[i]; d=defect(s); hist[d]=hist.get(d,0)+1
print("defect after one transposition:",dict(sorted(hist.items())))
