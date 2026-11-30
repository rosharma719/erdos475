"""Independent implementation of Theorem 93 (strict median cut) + Theorem 94 sweep + final-pair reversal.
Doubled units so the median cut c is an integer."""
import itertools, sys, time
def verts(s):
    v=[0]
    for x in s[:-1]: v.append(v[-1]+x)
    return v
def bw_ok(seq,A):
    v=verts(seq); return sorted(seq)==sorted(A) and len(set(v))==len(v) and max(v)-min(v)<=max(A)-min(A)-1
def construct(U,V):
    m=len(U); w=sorted(U+V)
    if w[m-1]==w[m]: return 'tie'
    c2=w[m-1]+w[m]                      # 2c
    UH=[u for u in U if 2*u>c2]; UL=[u for u in U if 2*u<c2]
    VH=[v for v in V if 2*v>c2]; VL=[v for v in V if 2*v<c2]
    # path X: (+H from UH, -L from VL); path Y (own frame): (+H from VH, -L from UL)
    paths=[dict(t1=sorted(2*h-c2 for h in UH),t2=sorted(c2-2*l for l in VL),H=UH,L=VL),
           dict(t1=sorted(2*h-c2 for h in VH),t2=sorted(c2-2*l for l in UL),H=VH,L=UL)]
    D2=sum(paths[0]['t1'])+sum(paths[0]['t2']); assert D2==sum(paths[1]['t1'])+sum(paths[1]['t2'])
    st=[dict(h=0,typ=2,seq=[]) for _ in range(2)]   # typ = type of current endpoint (2=base)
    coll=0
    while any(paths[i]['t1'] or paths[i]['t2'] for i in (0,1)):
        live=[i for i in (0,1) if paths[i]['t1'] or paths[i]['t2']]
        i=min(live,key=lambda j:st[j]['h']); o=1-i; P=paths[i]; S=st[i]
        key='t1' if S['typ']==2 else 't2'; newtyp=1 if key=='t1' else 2
        opts=P[key]
        def bad(x):
            nh=S['h']+x
            return nh==st[o]['h'] and st[o]['typ']==newtyp and not (newtyp==2 and nh==D2)
        ch=[x for x in opts if not bad(x)]
        if not ch:
            if len(opts)==1 and key=='t1': ch=opts; coll+=1
            else: return None
        x=max(ch); opts.remove(x); S['h']+=x; S['typ']=newtyp; S['seq'].append(x)
    def edges(i):
        P=paths[i]; seq=st[i]['seq']; out=[]
        for k in range(0,len(seq),2):
            h=(seq[k]+c2)//2; l=(c2-seq[k+1])//2; out+=[h,-l]
        return out
    X=edges(0); Y=edges(1)
    cyc=X+[-e for e in reversed(Y)]
    A=U+[-v for v in V]
    if bw_ok(cyc,A): return ('ok',coll,0)
    # final-pair reversal on X or on Y
    X2=X[:-2]+[X[-1],X[-2]]; c=X2+[-e for e in reversed(Y)]
    if bw_ok(c,A): return ('ok',coll,1)
    Y2=Y[:-2]+[Y[-1],Y[-2]]; c=X+[-e for e in reversed(Y2)]
    if bw_ok(c,A): return ('ok',coll,1)
    return ('fail',coll,None)
N=int(sys.argv[1]); t0=time.time(); stats={}
for m in range(1,N//2+1):
    for U in itertools.combinations(range(1,N+1),m):
        for V in itertools.combinations(range(1,N+1),m):
            if sum(U)!=sum(V) or U>V: continue
            U_,V_=list(U),list(V); w=sorted(U_+V_)
            D2=sum(w[m:])-sum(w[:m])          # = 2D
            if w[m-1]==w[m]: stats['tie (skipped)']=stats.get('tie (skipped)',0)+1; continue
            L=max(0,(D2//2)-w[m]+1) if D2%2==0 else max(0,(D2+1)//2-w[m])
            # theorem needs D < w_{m+1}+L ; D = D2/2
            while not (D2 < 2*(w[m]+L)): L+=1
            Ut=[u+L for u in U_]; Vt=[v+L for v in V_]
            r=construct(Ut,Vt)
            k=('translated' if L else 'untranslated')+':'+(r[0] if r else 'sweep-stuck')+(':reversal' if r and r[0]=='ok' and r[2] else '')
            stats[k]=stats.get(k,0)+1
print("N =",N,stats,f"{time.time()-t0:.1f}s")
