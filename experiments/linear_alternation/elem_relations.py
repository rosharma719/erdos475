import itertools, sympy
from math import comb, factorial
# counts at m=11
m=11
T=sum(factorial(m)//(factorial(r)**2*factorial(m-2*r)) for r in range(0,m//2+1))
print("central trinomial T_11 =",T,"; non-constant balanced cyclic patterns =",(T-1)//m)
def canon(e):
    return min(tuple(e[i:]+e[:i]) for i in range(len(e)))
pats=set()
for r in range(0,m//2+1):
    for Z in itertools.combinations(range(m),r):
        rest=[i for i in range(m) if i not in Z]
        for B in itertools.combinations(rest,r):
            e=[1]*m
            for i in Z: e[i]=0
            for i in B: e[i]=2
            pats.add(canon(e))
pats.discard(tuple([1]*m))
fixed=sum(1 for e in pats if canon(list(e)[::-1])==e)
print("balanced cyclic patterns",len(pats),"reflection-fixed",fixed,"effective",(len(pats)-fixed)//2)
neck=set(canon(list(b)) for b in itertools.product((0,1),repeat=m))
nf=sum(1 for e in neck if canon(list(e)[::-1])==e)
print("binary necklaces",len(neck),"reflection-fixed",nf,"antisymmetric dim",(len(neck)-nf)//2)
# identity (1) and independence theorem for small m
for mm in (4,5,6,7):
    x=sympy.symbols('x1:%d'%(mm+1))
    def R(A):
        e=sum(sympy.prod(c) for c in itertools.combinations(x,len(A))) if A else 1
        return sympy.expand(e*sympy.prod([x[i] for i in range(mm) if i not in A]))
    def M(Z,B): return sympy.prod([x[i] for i in range(mm) if i not in Z and i not in B])*sympy.prod([x[i]**2 for i in B])
    okid=True
    for A in itertools.chain.from_iterable(itertools.combinations(range(mm),k) for k in range(mm+1)):
        As=set(A); rhs=0
        for k in range(len(A)+1):
            for Z in itertools.combinations(A,k):
                for B in itertools.combinations([i for i in range(mm) if i not in As],k):
                    rhs+=M(Z,B)
        if sympy.expand(R(A)-rhs)!=0: okid=False
    # antisymmetric combos c_{JA}=-c_A: basis R_A - R_{JA} over pairs A != JA
    subs=[A for k in range(mm+1) for A in itertools.combinations(range(mm),k)]
    seen=set(); basis=[]
    for A in subs:
        JA=tuple(sorted(mm-1-i for i in A))
        if A==JA or (JA,A) in seen or (A,JA) in seen: continue
        seen.add((A,JA)); basis.append(sympy.expand(R(A)-R(JA)))
    monos=sorted(set(mo for b in basis for mo in sympy.Poly(b,*x).monoms()))
    Mat=sympy.Matrix([[sympy.Poly(b,*x).coeff_monomial(mo) for mo in monos] for b in basis])
    print(f"m={mm}: identity (1) holds for all A: {okid}; antisymmetric relations independent: {Mat.rank()==len(basis)} ({Mat.rank()}/{len(basis)})")
