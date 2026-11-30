import sys, time
exec(open('richness.py').read().split("mode=sys.argv[1]")[0])
def key2(c): return (c[0],c[-1])   # (edge out of min vertex, edge into min vertex)
def fam2(L):
    cs=cycles(L,W_(L),3000); F={}
    for c in cs: F.setdefault(key2(c),[]).append(c)
    return F,len(cs)<3000
def keys_needed(A):
    return [(x,y) for x in set(A) if x>0 for y in set(A) if y<0 and x!=-y]
def okkey(s,A,k):
    v=[0]
    for e in s[:-1]: v.append(v[-1]+e)
    if len(set(v))!=len(v) or max(v)-min(v)>W_(A): return False
    i=v.index(min(v)); r=s[i:]+s[:i]; return (r[0],r[-1])==k
mode=sys.argv[1]; M=int(sys.argv[2])
for m in range(2,M+1):
    t=time.time(); n=f=0; bad=[]
    for A in balanced_sets(m):
        A=list(A); F,full=fam2(A)
        for k in keys_needed(A):
            n+=1
            if k not in F:
                f+=1
                if len(bad)<4: bad.append((A,k))
    print("P+- exist",m,"(set,key) pairs",n,"missing",f,bad,f"{time.time()-t:.1f}s",flush=True)
