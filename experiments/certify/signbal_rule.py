import sys
exec(open('signbal_onesided.py').read().split('\nM=int(sys.argv[1])\nfor')[0])
M=int(sys.argv[1])
for m in range(3,M+1):
    S=sets(m); cnt={}
    for A in S:
        U=[a for a in A if a>0]; V=[-a for a in A if a<0]
        # max |x| = m is always positive (normalisation); so "max side" = U
        opts={'Vdesc':exists_U(U,sorted(V,reverse=True)),'Vasc':exists_U(U,sorted(V)),
              'Udesc':exists_U(V,sorted(U,reverse=True)),'Uasc':exists_U(V,sorted(U))}
        for k,v in opts.items(): cnt[k]=cnt.get(k,0)+(not v)
        big = 'U' if len(U)>=len(V) else 'V'
        r1 = opts['Udesc'] or opts['Uasc'] if big=='U' else opts['Vdesc'] or opts['Vasc']   # sort the larger class
        r2 = opts['Udesc'] or opts['Uasc'] if big=='V' else opts['Vdesc'] or opts['Vasc']   # sort the smaller class
        r3 = opts['Vdesc'] or opts['Vasc']    # sort the class without the max element
        r4 = opts['Udesc'] or opts['Uasc']    # sort the class with the max element
        for k,v in (('sort-larger',r1),('sort-smaller',r2),('sort-nonmax-side',r3),('sort-max-side',r4)): cnt[k]=cnt.get(k,0)+(not v)
    print(m,len(S),"failures:",cnt,flush=True)
