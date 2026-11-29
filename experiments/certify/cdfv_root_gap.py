p=1009
P=[3,7]+list(range(20,37))+[-473]
print("len P",len(P),"sum P mod p",sum(P)%p)
def ps(seq): 
    s=0; out=[]
    for a in seq: s=(s+a)%p; out.append(s)
    return out
def zero_intervals(seq):   # proper nonwrapping intervals (1-based positions i..j) summing to 0
    out=[]
    for i in range(len(seq)):
        for j in range(i+1,len(seq)):
            if (j-i+1)<len(seq) and sum(seq[i:j+1])%p==0: out.append((i+1,j+1,j-i+1))
    return out
base=P+[-13]; s=ps(base); print("(P,-13) distinct nonempty partial sums:",len(set(s))==len(s))
for tail in ([-10,-3],[-3,-10]):
    seq=P+tail; s=ps(seq)
    rep=[(i+1,j+1,s[i]) for i in range(len(s)) for j in range(i+1,len(s)) if s[i]==s[j]]
    print(f"(P,{tail}): repeated partial sums (positions,value) {rep}; nonwrapping zero intervals {zero_intervals(seq)}")
