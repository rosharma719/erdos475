import itertools, random, sympy
from fractions import Fraction
# (1) kernel of (c_A) -> sum c_A R_A
for m in (4,5,6,7):
    x=sympy.symbols('x1:%d'%(m+1))
    subs=[A for k in range(m+1) for A in itertools.combinations(range(m),k)]
    def R(A):
        e=sum(sympy.prod(c) for c in itertools.combinations(x,len(A))) if A else 1
        return sympy.Poly(sympy.expand(e*sympy.prod([x[i] for i in range(m) if i not in A])),*x)
    Rs=[R(A) for A in subs]
    monos=sorted(set(mo for r in Rs for mo in r.monoms()))
    M=sympy.Matrix([[r.coeff_monomial(mo) for r in Rs] for mo in monos])
    ker=M.nullspace()
    # predicted: c_A = d_{|A|}, d_j=-d_{m-j}
    pred=[]
    for j in range(m+1):
        if j<m-j:
            v=[ (1 if len(A)==j else (-1 if len(A)==m-j else 0)) for A in subs]
            pred.append(sympy.Matrix(v))
    P=sympy.Matrix.hstack(*pred); K=sympy.Matrix.hstack(*ker)
    same= sympy.Matrix.hstack(P,K).rank()==P.rank()==K.rank()
    print(f"m={m}: kernel dim {len(ker)}, predicted {len(pred)}, spans equal: {same}")
# (2) D_n D_{n+1} = 0 for arbitrary W on edge tuples
random.seed(3)
def check(n):
    a=[Fraction(random.randint(-30,30)) for _ in range(n-1)]; a.append(-sum(a))
    Wtab={}
    def W(t):
        if t not in Wtab: Wtab[t]=Fraction(random.randint(-99,99))
        return Wtab[t]
    def verts(e): 
        v=[Fraction(0)]; 
        for x in e[:-1]: v.append(v[-1]+x)
        return v
    def Qp(vs,i): 
        r=Fraction(1)
        for j,w in enumerate(vs):
            if j!=i: r*=(vs[i]-w)
        return r
    def insert(e,i): return tuple(e[:i])+(Fraction(0),)+tuple(e[i:])
    tot=Fraction(0); e=tuple(a); vs=verts(e)
    for i in range(len(e)):
        e1=insert(e,i); v1=verts(e1)
        for j in range(len(e1)):
            tot+=Qp(vs,i)*Qp(v1,j)*W(insert(e1,j))
    return tot
print("D_n D_{n+1} W = 0 for random W:",[check(n)==0 for n in (4,5,6,7)])
