import sys
sys.argv=['x','101']
src=open('ann_check.py').read().split("def run(m,B):")[0]
exec(src)
def check(m,I):
    red,basis=setup(m)
    one={tuple([0]*m):1}
    def mono(S):
        e=[0]*m
        for i in S: e[i]=1
        return {tuple(e):1}
    P=mono(I); Q=mono([i for i in range(m) if i not in I])
    dQ=m-len(I); ok=True
    for d in range(m*(m-1)//2+1):
        mons=basis.get(d,[])
        if not mons: continue
        ker=len(mons)-rank([mul({mo:1},P,red) for mo in mons])
        ide=rank([mul({mo:1},Q,red) for mo in basis.get(d-dQ,[])]) if d>=dQ else 0
        if ker!=ide: ok=False
    print(f"m={m}, I={[i+1 for i in I]}: Ann(prod_I x_i) = (prod_complement x_i) in all degrees mod {p}: {ok}")
for m in (4,5,6):
    for I in ([0],[0,1],[1,2],[0,m-1]):
        check(m,I)
