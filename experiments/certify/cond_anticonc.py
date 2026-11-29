import random, math
from math import comb
def counts(B,p,m):
    # dp[k][t]
    dp=[[0]*p for _ in range(m+1)]; dp[0][0]=1
    for b in B:
        for k in range(m,0,-1):
            prev=dp[k-1]; cur=dp[k]
            for t in range(p):
                if prev[t]: cur[(t+b)%p]+=prev[t]
    return dp
random.seed(11); worst=0; checks=0; viol=0
for p in (31,37,41,53,61):
    for _ in range(6):
        m=random.randint(p//4,p-1); B=random.sample(range(p),m)
        dp=counts(B,p,m)
        for k in range(1,m):
            Lam=k*(m-k)*(m-1)*(2*m-1)/(3*m*p*p)
            bound=(m+1)*math.exp(-Lam)
            dev=max(abs(dp[k][t]/comb(m,k)-1/p) for t in range(p))
            checks+=1; viol+= dev>bound+1e-15
            if bound<1: worst=max(worst,dev/bound)
print(f"(m,k,t) families checked: {checks}; violations of bound (1): {viol}; max deviation/bound where bound<1: {worst:.3e}")
