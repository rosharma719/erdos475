import sys
exec(open('signbal_onesided.py').read().split('\nM=int(sys.argv[1])\nfor')[0])
M=int(sys.argv[1])
for m in range(3,M+1):
    S=sets(m); allfail=[]
    for A in S:
        U=[a for a in A if a>0]; V=[-a for a in A if a<0]
        if exists_U(U,sorted(V,reverse=True)) or exists_U(U,sorted(V)) or exists_U(V,sorted(U)) or exists_U(V,sorted(U,reverse=True)): continue
        allfail.append(A)
    print(m,len(S),"fail all four one-sided sorted options:",len(allfail),allfail[:3],flush=True)
