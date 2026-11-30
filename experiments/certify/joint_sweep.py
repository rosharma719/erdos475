"""Option 1: k-run joint greedy sweep (generalized Lemma 47.1) for sets with exactly k positive labels.
Cycle shape: 0 -P1-> h1 -run1-> e1 -P2-> h2 -run2-> e2 ... -Pk-> hk -runk-> 0 (=e_k).
Sweep: advance the run with the highest current endpoint; take its largest remaining edge whose landing
height is not another run's current endpoint, start h_j or end e_j (and not its own end unless last edge)."""
import itertools, sys, time
exec(open('merger_variants.py').read().split('M=int(sys.argv[1])')[0])
def bw_ok(seq,A):
    v=[0]
    for x in seq[:-1]: v.append(v[-1]+x)
    return len(set(v))==len(v) and max(v)-min(v)<=max(A)-min(A)-1
def sweep(order,runs):
    k=len(order); e=[0]*k; h=[0]*k
    # endpoints: e_k=0 ; h_i = e_{i-1}+P_i with e_0 = 0 ; e_i = h_i - sum(run_i)
    prev=0
    for i in range(k):
        h[i]=prev+order[i]; e[i]=h[i]-sum(runs[i]); prev=e[i]
    if prev!=0: return None
    pts=set(h)|set(e)
    if len(set(h))<k or len(set(e))<k: return None
    cur=h[:]; rem=[sorted(r,reverse=True) for r in runs]; path=[[] for _ in range(k)]
    visited=set()
    for i in range(k): visited.add(h[i]); visited.add(e[i])
    while any(rem):
        i=max((j for j in range(k) if rem[j]),key=lambda j:cur[j])
        forb=({cur[j] for j in range(k) if j!=i}|set(h)|set(e))-{e[i]}
        ch=None
        for b in rem[i]:
            nh=cur[i]-b
            if len(rem[i])==1:
                if nh==e[i]: ch=b
                break
            if nh<=e[i] or nh in forb or nh in visited: continue
            ch=b; break
        if ch is None: return None
        rem[i].remove(ch); cur[i]-=ch; path[i].append(ch); visited.add(cur[i])
    seq=[]
    for i in range(k): seq+= [order[i]]+[-b for b in path[i]]
    return seq
def try_set(A):
    pos=[a for a in A if a>0]; neg=[-a for a in A if a<0]; k=len(pos)
    for order in itertools.permutations(pos):
        for assign in itertools.product(range(k),repeat=len(neg)):
            runs=[[neg[t] for t in range(len(neg)) if assign[t]==i] for i in range(k)]
            s=sweep(list(order),runs)
            if s is not None and bw_ok(s,A): return s
    return None
K=int(sys.argv[1]); M=int(sys.argv[2])
for m in range(3,M+1):
    t=time.time(); n=good=0; bad=[]
    for A in balanced_sets(m):
        A=list(A)
        if sum(1 for a in A if a>0)!=K: continue
        n+=1
        if try_set(A): good+=1
        else: bad.append(A)
    print(f"k={K} m={m} sets {n} sweep succeeds {good} fails {len(bad)} eg {bad[:4]} {time.time()-t:.1f}s",flush=True)
