import sys, json
from math import gcd
KA=[0,2,7,16,32,46,62,76,84,92,106,122,136,152,161,166,168]
KB=[0,2,4,9,34,60,64,86,90,94,120,124,128,150,154,180,205]
def padd(a,b):
    n=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def xm1(d): return [-1]+[0]*(d-1)+[1]
def pdiv(a,f):  # f monic
    a=a[:]; q=[0]*(len(a)-len(f)+1)
    for i in range(len(a)-len(f),-1,-1):
        c=a[i+len(f)-1]; q[i]=c
        if c:
            for j,y in enumerate(f): a[i+j]-=c*y
    assert all(x==0 for x in a), "nonzero remainder"
    return q
def mu(n):
    r=1;p=2
    while n>1:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            r=-r
        p+=1
    return r
n=210
divs=[d for d in range(1,n+1) if n%d==0]
D=[1];N=[1]
Dd=[];Nd=[]
for d in divs:
    m=mu(n//d)
    if m==1: D=pmul(D,xm1(d)); Dd.append(d)
    elif m==-1: N=pmul(N,xm1(d)); Nd.append(d)
PHI=pdiv(D,N)
assert len(PHI)==49
def P(ks):
    r=[0]*(max(ks)+1)
    for k in ks: r[k]+=1
    return r
def sigma(a,ks): return sorted((a*k)%210 for k in ks)
def ev(g,p,poly):
    r=0
    for c in reversed(poly): r=(r*g+c)
    return r
def subsetsums_fail(ks,g,p):
    # return number of proper nonempty subsets (masks) with sum%p==0
    r=[pow(g,k,p) for k in ks]
    sums=[0]
    for x in r: sums=sums+[(s+x)%p for s in sums]
    return [m for m in range(1,len(sums)-1) if sums[m]==0]
def isprime(p):
    if p<2: return False
    i=2
    while i*i<=p:
        if p%i==0: return False
        i+=1
    return True
def roots(p):
    # elements of order exactly 210 mod p
    for h in range(2,p):
        g=pow(h,(p-1)//210,p)
        if all(pow(g,210//q,p)!=1 for q in (2,3,5,7)): return g
def find_pts(ks, start=10**6):
    p=start-start%210+1
    pts=[]; bad=None
    while True:
        p+=210
        if not isprime(p): continue
        g0=roots(p)
        # all 48 order-210 roots: g0^u, u unit
        for u in range(1,210):
            if gcd(u,210)!=1: continue
            g=pow(g0,u,p)
            f=subsetsums_fail(ks,g,p)
            if bad is None: cand=f
            else: cand=[m for m in bad if m in set(f)]
            if bad is None or len(cand)<len(bad):
                pts.append((p,g)); bad=cand
                if not bad: return pts
            break  # one root per prime is enough per iteration
def main():
    out={}
    out['phi']=PHI; out['Dd']=Dd; out['Nd']=Nd
    sA=sigma(17,KA)
    sets={'A':KA,'B':KB,'S17A':sA}
    for name,ks in sets.items():
        out['Q_'+name]=pdiv(P(ks),PHI)
        pts=find_pts(ks)
        out['pts_'+name]=pts
        print(name,ks,pts,file=sys.stderr)
    json.dump(out,open(sys.argv[1],'w'))
main()
