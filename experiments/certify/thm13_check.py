import itertools, sympy
from fractions import Fraction
def check(r,k):
    sigs=[v for v in itertools.product((0,1),repeat=r) if sum(v)==k]
    elems=[('*',None)]+[(s,c) for s in sigs for c in (0,1)]
    n=len(elems); idx={e:i for i,e in enumerate(elems)}
    Z=[[1 if (e[0]!='*' and e[0][j]==1) else 0 for e in elems] for j in range(r)]
    M=sympy.Matrix([[1]*n]+Z)
    e_star=sympy.Matrix([[1 if i==0 else 0 for i in range(n)]])
    forces=M.rank()==M.col_join(e_star).rank()
    # minimality: removing any split stops forcing
    minimal=all(sympy.Matrix([[1]*n]+[Z[i] for i in range(r) if i!=j]).rank()!=sympy.Matrix([[1]*n]+[Z[i] for i in range(r) if i!=j]).col_join(e_star).rank() for j in range(r))
    # coefficient: solve lambda^T M = e_star
    sol=sympy.Matrix(M.T).solve_least_squares(e_star.T)
    dens={sympy.fraction(x)[1] for x in sol}
    # non-covering ordering a_1..a_M, b_1..b_M, x*
    order=[idx[(s,0)] for s in sigs]+[idx[(s,1)] for s in sigs]+[0]
    Zsets=[frozenset(i for i in range(n) if Z[j][i]) for j in range(r)]
    realized=False
    for L in range(2,n-1):
        for st in range(n):
            arc=frozenset(order[(st+t)%n] for t in range(L))
            comp=frozenset(range(n))-arc
            if arc in Zsets or comp in Zsets: realized=True
    print(f"r={r},k={k}: n={n}; family forces e_*: {forces}; minimal: {minimal}; coefficient denominators {sorted(dens)}; some split realized in the explicit order: {realized}")
for r,k in [(4,2),(5,2),(5,3),(6,3)]: check(r,k)
