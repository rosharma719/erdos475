import random, sys
sys.argv=[sys.argv[0],'23']
src=open('boundary_compression_checks.py').read()
pre=src.split('print("== 24-element example ==")')[0]; exec(pre)
random.seed(11); tests=bad=0
for _ in range(200000):
    p=random.choice([29,31,37,41,43,53,61]); k=random.randrange(0,p//3); T=p+k
    def arm():
        hi=min(p,(T+1)//2)
        if hi-k-1<4: return None
        big=random.sample(range(k+1,hi),4); rest=T-sum(big)
        if rest<0: return None
        L=big[:]
        while rest>0:
            x=random.randint(1,min(rest,p-1)); L.append(x); rest-=x
        return L
    U=arm(); W=arm()
    if U is None or W is None: continue
    tests+=1; bad+= pair33(U,W,T,k) is None
print("Theorem 34 random multisets: tests",tests,"without a Theorem-33 pair:",bad)
