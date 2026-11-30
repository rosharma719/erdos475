import itertools, sys, time
from sympy import isprime
def verts(s):
    v=[0]
    for x in s[:-1]: v.append(v[-1]+x)
    return v
def bw_ok(s,A):
    v=verts(s); return sorted(s)==sorted(A) and len(set(v))==len(v) and max(v)-min(v)<=max(A)-min(A)-1
def subsums(S):
    d={0:[()]}
    for x in S:
        for k,v in list(d.items()): d.setdefault(k+x,[]).extend(t+(x,) for t in v)
    return d

print("== Theorem 54 ==")
A=[-5,-4,-1,2,3,5]
parts=[B for k in range(1,6) for B in itertools.combinations(A,k) if sum(B)==0 and -5 in B]
print("zero-sum blocks containing -5 (proper):",parts)
print("(2,-1,3,5,-4,-5): BW valid",bw_ok([2,-1,3,5,-4,-5],A),"vertices",verts([2,-1,3,5,-4,-5]))

print("== Theorem 57 example ==")
U1=[308,269,423];U2=[349,284,367];V1=[285,391,324];V2=[259,263,478]
U=U1+U2;V=V1+V2; A=U+[-v for v in V]
print("group sums",[sum(g) for g in (U1,U2,V1,V2)],"distinct magnitudes",len(set(U+V))==12)
su=subsums(U); sv=subsums(V); inter=sorted(set(su)&set(sv)); print("spectrum intersection",inter)
groups=lambda t,G: all(set(g)<=set(t) or not set(g)&set(t) for g in G)
print("all equalities by whole groups:",all(groups(t,[U1,U2]) for s in inter for t in su[s]) and all(groups(t,[V1,V2]) for s in inter for t in sv[s]))
seq=[-285,308,-391,349,269,-324,284,-259,423,-263,-478,367]; v=verts(seq)
print("ordering BW valid",bw_ok(seq,A),"width",max(v)-min(v),"W",max(A)-min(A)-1)

print("== five-group obstruction ==")
G=[[18,1,41],[32,42,28],[35,9,26],[8,34,40],[44,10,20]]
print("totals",[sum(g) for g in G])
good=0
for orders in itertools.product(*[list(itertools.permutations(g)) for g in G]):
    sets=[]
    for o in orders:
        h=sum(o); vs={h}
        for x in o[:-1]: h-=x; vs.add(h)
        sets.append(vs)
    if all(not (sets[i]&sets[j]) for i in range(5) for j in range(i+1,5)): good+=1
print("orderings with pairwise disjoint nonzero vertex sets:",good,"of",6**5)

print("== Theorem 53 k=3 via my implementation of Theorem 51 ==")
def thm53(k):
    s=6*k-6; D=s+2; l=(k+1)*(s+1); c=[None]+[1+(i-1)*D for i in range(1,k+1)]
    M=(l+1)*c[k]+1; L=M*(l+1)
    B=[None]+[[L+M*j+c[i] for j in range(1,l+1)] for i in range(1,k+1)]
    F=[None]+[sum(B[i]) for i in range(1,k+1)]
    b=[0]+[L+M+c[i] for i in range(1,k)]+[0]
    return B,F,b
def thm51(B,F,b,k):
    R={b[i]+F[i+1] for i in range(1,k)}
    E=[None]+[sorted([x for x in B[i] if x!=b[i]] if i<k else B[i],reverse=True) for i in range(1,k+1)]
    term=[None]+[b[i] for i in range(1,k+1)]
    cur=[None]+[F[i] for i in range(1,k+1)]; path=[None]+[[] for _ in range(k)]
    while any(E[i] for i in range(1,k+1)):
        i=max((j for j in range(1,k+1) if E[j]),key=lambda j:cur[j])
        forb={cur[j] for j in range(1,k+1) if j!=i}|{term[j] for j in range(1,k+1) if j!=i}|R
        ch=None
        for a in E[i]:
            nh=cur[i]-a
            if len(E[i])==1:
                if nh==term[i]: ch=a
                break
            if nh<=term[i] or nh in forb: continue
            ch=a; break
        if ch is None: return None
        E[i].remove(ch); cur[i]-=ch; path[i].append(ch)
    seq=[F[1]]+[-a for a in path[1]]
    for i in range(2,k+1): seq+=[F[i],-b[i-1]]+[-a for a in path[i]]
    return seq
for k in (3,4):
    B,F,b=thm53(k); A=[F[i] for i in range(1,k+1)]+[-x for i in range(1,k+1) for x in B[i]]
    seq=thm51(B,F,b,k)
    v=verts(seq); W=max(A)-min(A)-1
    print(f"k={k} n={len(A)} inverse-free {not any(-x in A for x in A)} sum {sum(A)} cycle simple {len(set(v))==len(v)} multiset {sorted(seq)==sorted(A)} width {max(v)-min(v)} W {W}")
print("6521131 prime",isprime(6521131),"81248309 prime",isprime(81248309))
