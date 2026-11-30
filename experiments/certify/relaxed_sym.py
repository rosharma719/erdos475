import sys,time
exec(open('relaxed_rule.py').read().split('\nM=int(sys.argv[1])')[0])
M=int(sys.argv[1])
for m in range(2,M+1):
    t=time.time(); f=[A for A in balanced_sets(m) if not relaxed(A)]
    nonsym=[A for A in f if set(A)!={-x for x in A}]
    print(m,"failures",len(f),"non-symmetric failures",len(nonsym),nonsym[:3],f"{time.time()-t:.1f}s",flush=True)
