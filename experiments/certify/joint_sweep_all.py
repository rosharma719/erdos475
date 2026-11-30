import sys,time
exec(open('joint_sweep.py').read().split("K=int(sys.argv[1])")[0])
M=int(sys.argv[1])
for m in range(2,M+1):
    t=time.time(); n=good=0; bad=[]
    for A in balanced_sets(m):
        A=list(A); n+=1
        # use the sign side with fewer labels as the "positive" side (reflect if needed)
        if sum(a>0 for a in A)>sum(a<0 for a in A): B=[-a for a in A]
        else: B=A
        if try_set(B): good+=1
        else: bad.append(A)
    print(f"all m={m} sets {n} sweep succeeds {good} fails {len(bad)} eg {bad[:4]} {time.time()-t:.1f}s",flush=True)
