import sys,time
exec(open('relaxed_rule.py').read().split('\nM=int(sys.argv[1])')[0])
M=int(sys.argv[1]); m0=int(sys.argv[2])
for m in range(m0,M+1):
    t=time.time(); n=0; f=[]
    for A in balanced_sets(m):
        if set(A)=={-x for x in A}: continue   # symmetric: covered by the ladder
        n+=1
        if not relaxed(A): f.append(A)
    print(m,"non-symmetric sets",n,"R0 failures",len(f),f[:3],f"{time.time()-t:.1f}s",flush=True)
