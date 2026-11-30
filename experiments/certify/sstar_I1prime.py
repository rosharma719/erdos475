import sys,time
exec(open('sstar_invariants.py').read().split('\nM=int(sys.argv[1])')[0])
M=int(sys.argv[1])
for m in range(int(sys.argv[2]) if len(sys.argv)>2 else 2,M+1):
    t=time.time(); n=0; f=[]; fpos=[]
    for A in balanced_sets(m):
        S=set(A)
        if S=={-x for x in A}: continue
        n+=1; un=[x for x in A if -x not in S]
        if not any(r0(A,first=x) for x in un): f.append(A)
        if not any(r0(A,first=x) for x in un if x>0) and not any(r0([-y for y in A],first=-x) for x in un if x<0): fpos.append(A)
    print(m,"non-symmetric",n,"I1' (some unmatched label first) fails",len(f),f[:3],f"{time.time()-t:.1f}s",flush=True)
