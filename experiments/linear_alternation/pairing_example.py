import itertools
p=11; pairs=[(1,2),(6,10),(3,5),(8,9)]
def valid(seq):
    s=0; ps=[]
    for a in seq: s=(s+a)%p; ps.append(s)
    return len(set(ps))==len(ps)
good=0
for order in itertools.permutations(range(4)):
    for flips in itertools.product((0,1),repeat=4):
        seq=[]
        for i,f in zip(order,flips): seq+= list(pairs[i][::-1] if f else pairs[i])
        if valid(seq): good+=1
print("block orderings with pairs kept together that are valid:",good,"/ 384")
print("given ordering 1,2,3,10,5,8,6,9 valid:",valid([1,2,3,10,5,8,6,9]))
s=0;print("its partial sums:",[ (s:= (s+a)%p) for a in [1,2,3,10,5,8,6,9]])
