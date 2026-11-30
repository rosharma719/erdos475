import sys,time
exec(open('signbal_onesided.py').read().split('\nM=int(sys.argv[1])\nfor')[0])
M=int(sys.argv[1]); m0=int(sys.argv[2])
for m in range(m0,M+1):
    t=time.time(); S=sets(m); fd=fa=fe=0; ex=[]
    for A in S:
        U=[a for a in A if a>0]; V=[-a for a in A if a<0]
        small,large = (V,U) if len(V)<=len(U) else (U,V)
        d=exists_U(large,sorted(small,reverse=True)); a_=exists_U(large,sorted(small))
        fd+= not d; fa+= not a_
        if not (d or a_): fe+=1; ex.append(A)
    print(m,len(S),"smaller class sorted: desc fails",fd,"asc fails",fa,"both fail",fe,ex[:3],f"{time.time()-t:.1f}s",flush=True)
