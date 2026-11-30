"""How far does median compression reach without translation? Strict-cut equal-size sets from {1..N}."""
import itertools, sys, time
exec(open('median_compression.py').read().split('N=int(sys.argv[1])')[0])
N=int(sys.argv[1]); t0=time.time()
st={'D<w':[0,0],'D>=w':[0,0]}; ex=[]
for m in range(1,N//2+1):
    for U in itertools.combinations(range(1,N+1),m):
        for V in itertools.combinations(range(1,N+1),m):
            if sum(U)!=sum(V) or U>V: continue
            w=sorted(U+V)
            if w[m-1]==w[m]: continue
            D2=sum(w[m:])-sum(w[:m]); k='D<w' if D2<2*w[m] else 'D>=w'
            r=construct(list(U),list(V)); ok= r is not None and r[0]=='ok'
            st[k][0]+=1; st[k][1]+=ok
            if not ok and len(ex)<4: ex.append((U,V,D2/2,w[m]))
print({k:f"{v[1]}/{v[0]} succeed" for k,v in st.items()},"examples of failure",ex,f"{time.time()-t0:.1f}s")
