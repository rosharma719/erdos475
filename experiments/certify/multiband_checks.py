"""Checks for multi-band compression: Theorem 98/99 construction on the Theorem 104 family (k=20, p=587),
Theorem 105 example, the F_23 ordering, and a random test of Theorem 98."""
import random
from sympy import isprime
def verts(s):
    v=[0]
    for x in s[:-1]: v.append(v[-1]+x)
    return v
def reset_pairs(pairs):
    """pairs (H,L) for one path, ordered by decreasing L, edges -L,+H"""
    out=[]
    for H,L in sorted(pairs,key=lambda t:-t[1]): out+=[-L,H]
    return out
def multiband(bands,u,v):
    """bands: list of (Xpairs, Ypairs) in path-own coordinates; X edges = labels; Y edges = negated labels"""
    X=[];Y=[]
    for xp,yp in bands: X+=reset_pairs(xp); Y+=reset_pairs(yp)
    return X+[u]+[-e for e in reversed(Y)]+[-v]
# Theorem 104 family
k=20; Ls=[4+14*i for i in range(k)]
bands=[]; A=[]
for L in Ls:
    B=[L+1,L+2,L+10,-(L+3),-(L+4),-(L+5)]; A+=B
    # X: pair (+(L+10), -(L+3)) ; Y (own coords: edges are negated labels): pairs from (L+4 vs L+1),(L+5 vs L+2): H=neg magnitude, L=pos
    bands.append(([(L+10,L+3)],[(L+4,L+1),(L+5,L+2)]))
u=Ls[-1]+11; vv=u+k; A+=[u,-vv]
seq=multiband(bands,u,vv); V=verts(seq); p=587
W=max(A)-min(A)-1
print("Thm104 k=20: n",len(A),"sum",sum(A),"inverse-free",not any(-x in A for x in A),"multiset ok",sorted(seq)==sorted(A),
      "integer simple",len(set(V))==len(V),"width",max(V)-min(V),"W",W,"p prime",isprime(p),"simple mod p",len({x%p for x in V})==len(V),
      "labels distinct mod p",len({a%p for a in A})==len(A))
def canon(x,p):
    rr=sorted(t%p for t in x); j=sum(rr)//p; return rr[:len(rr)-j], [p-t for t in rr[len(rr)-j:]]
mins=[]; gm=0
for lam in range(1,p):
    Uc,Vc=canon([lam*a for a in A],p); mins.append(sum(Uc))
    if len(Uc)==len(Vc):
        m=len(Uc); w=sorted(Uc+Vc)
        if 2*(sum(w[m:])-sum(w[:m]))//2 < 2*w[m] and (sum(w[m:])-sum(w[:m]))<2*w[m]: gm+=1
print("   min canonical mass over all dilations",min(mins),"; dilations passing the global median test",gm)
# Theorem 105 example
A=[1,6,7,-2,-3,-4,-5]; s=[1,6,-2,-3,7,-5,-4]; V=verts(s)
print("Thm105 ordering vertices",V,"distinct",len(set(V))==7,"width",max(V)-min(V),"W",max(A)-min(A)-1)
# F_23 example
s=[3,5,7,9,11,13,12,14,16,18,17,20,22,21,19]; V=[x%23 for x in verts(s)]
print("F_23 ordering: set",sorted(s)==[3,5,7,9,11,12,13,14,16,17,18,19,20,21,22],"sum mod 23",sum(s)%23,"vertices",V,"distinct",len(set(V))==15)
# random test of Theorem 98
random.seed(8); bad=0; tests=0
for _ in range(20000):
    w=random.randint(0,30); x=random.randint(0,40)
    old=list(range(x-w,x+1))
    k2=random.randint(1,5); pairs=[]
    for _ in range(k2):
        Lm=random.randint(1,40); H=Lm+random.randint(1,10); pairs.append((H,Lm))
    Ls_=[l for _,l in pairs]
    if len(set(Ls_))<k2 or len({h for h,_ in pairs})<k2: continue
    D=sum(h-l for h,l in pairs); last=sorted(pairs,key=lambda t:-t[1])[-1][0]
    if not w<last-D: continue
    tests+=1; h=x; vs=set(); 
    for e in reset_pairs(pairs): h+=e; vs.add(h)
    newv=list(vs)
    ok=len(vs)==2*k2 and not (vs & set(old)) and h==max(vs|set(old)) and max(vs|set(old))-min(vs|set(old))==D+max(Ls_)
    bad+= not ok
print("Thm98 random tests",tests,"failures",bad)
