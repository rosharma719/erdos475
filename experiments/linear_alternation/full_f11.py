import itertools
from collision_decomp import G_B1
p=11; A=list(range(1,11)); G,B1=G_B1(A,p)
M=0
for i,j in itertools.combinations(range(10),2):
    rest=[A[k] for k in range(10) if k not in (i,j)]+[(A[i]+A[j])%p]
    if rest[-1]==0: continue      # merged edge 0: cycle invalid (repeated vertex)
    M+=G_B1(rest,p)[0]
print(f"F_11^x: G={G} B1={B1} M={M}; n/2*G+B1 = {5*G+B1}")
