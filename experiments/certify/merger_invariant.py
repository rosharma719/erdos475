"""Search for an induction-friendly invariant H: (1) every balanced set has an H-cycle;
(2) for every set with a zero-sum split, some split B|C is such that ANY H-cycles of B and C merge
(one adjacent switch, any rotations, either order) into an H-cycle of A."""
import sys, time
exec(open('merger_variants.py').read().split('M=int(sys.argv[1])')[0])
def verts(s):
    v=[0]
    for x in s[:-1]: v.append(v[-1]+x)
    return v
def Hcheck(name,s,A):
    v=verts(s); W=max(A)-min(A)-1
    if len(set(v))!=len(v) or max(v)-min(v)>W: return False
    i=v.index(min(v)); r=s[i:]+s[:i]           # rotate to min vertex
    if name=='BW': return True
    if name=='H1': return r[0]==max(A)          # edge out of min vertex is the global max label
    if name=='H2': return r[0]==max(A) or r[-1]==min(A)   # max or min label touches min vertex
    if name=='H3':                                # both extremes of A touch extreme vertices
        j=v.index(max(v)); r2=s[j:]+s[:j]
        return (r[0]==max(A) or r[-1]==min(A)) and (r2[0]==min(A) or r2[-1]==max(A))
def Hcycles(name,L,cap=300):
    W=max(L)-min(L)-1
    return [c for c in cycles(L,W,cap) if Hcheck(name,c,L)]
def merges(b,c,A,name):
    for i in range(len(b)):
        br=b[i:]+b[:i]
        for j in range(len(c)):
            cr=c[j:]+c[:j]
            if Hcheck(name,br[:-1]+[cr[0],br[-1]]+cr[1:],A): return True
    return False
name=sys.argv[1]; M=int(sys.argv[2])
for m in range(2,M+1):
    t=time.time(); n=ex=rob=0; noex=[]; norob=[]
    for A in balanced_sets(m):
        A=list(A)
        if not Hcycles(name,A,1): noex.append(A); continue
        ex+=1
        sp=list(zero_splits(A))
        if not sp: continue
        n+=1; hit=False
        for B,C in sp:
            cb=Hcycles(name,B); cc=Hcycles(name,C)
            if not cb or not cc: continue
            if all(merges(b,c,A,name) or merges(c,b,A,name) for b in cb for c in cc): hit=True; break
        if hit: rob+=1
        else: norob.append(A)
    print(name,m,"H exists fails:",len(noex),noex[:2],"| splittable",n,"robust-merge ok",rob,"fails eg",norob[:3],f"{time.time()-t:.1f}s",flush=True)
