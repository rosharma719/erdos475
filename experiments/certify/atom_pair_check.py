"""Theorem 123: B zero-sum atom in Z_n, a,-a not in B, a != -a  =>  B u {a,-a} sequenceable, with >= m(m-3)! valid circular orders (m=|B|>=3)."""
import itertools, random
from math import factorial
def is_atom(B,n):
    return sum(B)%n==0 and not any(sum(S)%n==0 for k in range(1,len(B)) for S in itertools.combinations(B,k))
def count_valid(A,n):
    A=list(A); first=A[0]; c=0
    for perm in itertools.permutations(A[1:]):
        s=[first]+list(perm); v=0; seen={0}; ok=True
        for x in s[:-1]:
            v=(v+x)%n
            if v in seen: ok=False; break
            seen.add(v)
        c+=ok
    return c   # circular orders (rotation fixed by first element)
random.seed(4); tests=bad=0; low=0
for _ in range(4000):
    n=random.randint(7,23); m=random.randint(2,5)
    B=random.sample(range(1,n),m)
    if not is_atom(B,n): continue
    cand=[a for a in range(1,n) if a not in B and (-a)%n not in B and (2*a)%n!=0]
    if not cand: continue
    a=random.choice(cand); A=B+[a,(-a)%n]
    if len(set(A))<len(A): continue
    tests+=1; c=count_valid(A,n)
    if c==0: bad+=1
    if m>=3 and c<m*factorial(m-3): low+=1
print("Thm123 tests",tests,"non-sequenceable",bad,"count below m(m-3)!",low)
