#!/usr/bin/env python3
"""Independent check of the manuscript's stated results for LG(m,2m), m<=4.
Route: Hilbert polynomials from the Demazure character formula (G1) computed
by BFS over W/W_P and the monomial Demazure operator. This does NOT use the
paper's counting formula, Dan's Lean modules, or Dan's JS/Python scripts."""
import itertools, sys, json
from fractions import Fraction as Fr
from collections import Counter, deque
from functools import lru_cache

def sref(i,m,mu):  # action of s_i on weight mu (tuple of m ints)
    mu=list(mu)
    if i<m-1: mu[i],mu[i+1]=mu[i+1],mu[i]
    else: mu[m-1]=-mu[m-1]
    return tuple(mu)
def alpha(i,m):
    a=[0]*m
    if i<m-1: a[i]=1;a[i+1]=-1
    else: a[m-1]=2
    return tuple(a)
def pair(mu,i,m): # <mu, alpha_i^vee>
    return mu[i]-mu[i+1] if i<m-1 else mu[m-1]
def D(i,m,f):
    out=Counter(); al=alpha(i,m)
    for mu,c in f.items():
        n=pair(mu,i,m)
        if n>=0:
            for k in range(n+1):
                out[tuple(x-k*y for x,y in zip(mu,al))]+=c
        elif n<=-2:
            for k in range(1,-n):
                out[tuple(x+k*y for x,y in zip(mu,al))]-=c
    return Counter({k:v for k,v in out.items() if v})
def kappa_of(mu): # kappa(mu)={m-i+1: mu_i=-1}, 1-indexed i
    m=len(mu); return tuple(sorted((m-i for i in range(m) if mu[i]==-1),reverse=True))
def words(m):
    om=tuple([1]*m); seen={om:[]}; q=deque([om])
    while q:
        u=q.popleft()
        for i in range(m):
            v=sref(i,m,u)
            if v not in seen: seen[v]=seen[u]+[i]; q.append(v)
    return {kappa_of(mu):w for mu,w in seen.items()}  # w = order of application
def H_values(m,kap,w,jmax):
    vals=[]
    for j in range(jmax+1):
        f=Counter({tuple([j]*m):1})
        for i in w: f=D(i,m,f)
        vals.append(sum(f.values()))
    return vals
def interp(vals,deg):
    pts=list(range(deg+1))
    def P(x):
        x=Fr(x); s=Fr(0)
        for a in pts:
            t=Fr(vals[a])
            for b in pts:
                if b!=a: t*=(x-b)/Fr(a-b)
            s+=t
        return s
    return P
# --- combinatorics (brute force) ---
def diagram(kap): return [(a,b) for a in range(len(kap)) for b in range(a,a+kap[a])]
def leq(x,y): return x[0]<=y[0] and x[1]<=y[1]
def count_maps(kap,lo,hi,strict,even_diag):
    boxes=sorted(diagram(kap)) # row-major is a linear extension
    asg={}
    def rec(k):
        if k==len(boxes): return 1
        x=boxes[k]; tot=0
        for v in range(lo,hi+1):
            if even_diag and x[0]==x[1] and v%2: continue
            ok=True
            for y,fy in asg.items():
                if leq(y,x) and y!=x:
                    if (fy<v if strict else fy<=v)==False: ok=False;break
            if ok:
                asg[x]=v; tot+=rec(k+1); del asg[x]
        return tot
    return rec(0)
def N(kap,j): return count_maps(kap,1,2*j-1,True,True) if kap else 1
def F(kap,Nn): return count_maps(kap,0,Nn,False,True) if kap else 1
def rr(kap): return max((kap[i]+2*i for i in range(len(kap))),default=0)  # 0-based i: kappa_{i+1}+2(i+1)-2
def strict_parts(m):
    out=[()]
    for k in range(1,m+1):
        for c in itertools.combinations(range(m,0,-1),k): out.append(tuple(c))
    return out
def V(P,Dset):
    P=list(P); 
    if not P: return 1
    tot=0
    for f in itertools.product((0,1),repeat=len(P)):
        g=dict(zip(P,f)); ok=all(g[d]==0 for d in Dset)
        if ok:
            for x in P:
                for y in P:
                    if x!=y and leq(x,y) and not g[x]<g[y]: ok=False
        tot+=ok
    return tot
def subparts(kap):
    S=set(diagram(kap)); return [r for r in strict_parts(max(kap)) if set(diagram(r))<=S] if kap else [()]
res={"checks":[], "fail":[]}
def chk(name,cond,detail=""):
    res["checks"].append(name)
    if not cond: res["fail"].append((name,detail)); print("FAIL",name,detail)
if __name__=="__main__":
    for m in (1,2,3,4):
        W=words(m); parts=strict_parts(m)
        Hv={}; Hp={}
        for kap in parts:
            d=sum(kap); vals=H_values(m,kap,W[kap],d+3); P=interp(vals,d)
            chk(f"m{m} {kap} polynomial (extra pts)",all(P(j)==vals[j] for j in range(d+4)))
            Hp[kap]=P
        # sanity: word length = |kappa| (dim) 
        for kap in parts: chk(f"m{m} {kap} len(word)=|kappa|",len(W[kap])==sum(kap))
        jm={1:6,2:5,3:4,4:3}[m]
        for kap in parts:
            P=Hp[kap]; d=sum(kap)
            if not kap: continue
            for j in range(0,jm+1):
                if sum(kap)<=9 or j<=2:
                    chk(f"m{m} Thm1.1a {kap} j={j}",P(j)==F(kap,2*j))
            for j in range(1,jm+1):
                chk(f"m{m} Thm1.1b {kap} j={j}",P(-j)==(-1)**d*N(kap,j),(P(-j),(-1)**d*N(kap,j)))
            r=rr(kap); Wd=-(-r//2)
            s=lambda x:(-1)**d*P(-x)
            chk(f"m{m} Thm1.4 {kap}",all(s(j)==0 for j in range(1,Wd+1)) and all(s(j)>0 for j in range(Wd+1,Wd+6)) and all(s(j)<=s(j+1) for j in range(1,Wd+8)))
            # Thm 1.5
            chk(f"m{m} Thm1.5 H(-1/2) {kap}",P(Fr(-1,2))==Fr(1,2**kap[0]))
            kp=kap[1:]
            for a in range(1,6):
                v=P(-a-Fr(1,2)); zero=(len(kp)>0 and a<=-(-rr(kp)//2))
                chk(f"m{m} Thm1.5i {kap} a={a}",(v==0)==zero,v)
                if not zero:
                    exp=(-1)**(d-kap[0]) if 2*a<=kap[0] else (-1)**d
                    if 2*a==kap[0]: pass
                    chk(f"m{m} Thm1.5ii {kap} a={a}",(v>0)==(exp>0) and v!=0,(v,exp)) if 2*a!=kap[0] else None
                    Nk=N(kp,a)
                    chk(f"m{m} Thm1.5iii {kap} a={a}",abs(v)>=Fr(Nk,2**kap[0]) and (2*a>kap[0] or abs(v)==Fr(Nk,2**kap[0])) and (2**kap[0]*v).denominator==1,(v,Nk))
            if m>=1:
                for M in range(2*m+1,2*m+8,2):
                    v=(-1)**d*2**m*P(-Fr(M,2)); chk(f"m{m} Cor1.6 {kap} M={M}",v>0 and v.denominator==1,v)
        # Lemma 2.1, 4.2 and Prop 4.3 (4.1 at integer & half-integer)
        for kap in parts:
            if not kap: continue
            r=rr(kap)
            for j in range(1,5):
                chk(f"m{m} L2.1a {kap} j={j}",(N(kap,j)>0)==(j>=-(-r//2)+1))
                chk(f"m{m} L2.1a mono {kap} j={j}",N(kap,j)<=N(kap,j+1))
        for kap in parts:
            d=sum(kap); P=Hp[kap]
            subs=[r_ for r_ in subparts(kap) if r_!=kap]
            for x in [Fr(1,2),Fr(3,2),Fr(5,2),1,2,3,Fr(-1,2),Fr(-3,1)]:
                x=Fr(x)
                lhs=(-1)**d*P(-(x+1))
                rhs=(-1)**d*P(-x)+sum(V(sorted(set(diagram(kap))-set(diagram(rho))),[(c,c) for c in range(8) if (c,c) in set(diagram(kap))-set(diagram(rho))])*(-1)**sum(rho)*Hp[rho](-x) for rho in subs)
                chk(f"m{m} Prop4.3 {kap} x={x}",lhs==rhs,(lhs,rhs))
    # Table 1 (LG(3,6))
    W=words(3); tab={(1,):[0,-1,-2,-3,-4],(2,):[0,1,4,9,16],(3,):[0,0,-3,-13,-34],(2,1):[0,0,-1,-5,-14],(3,1):[0,0,2,15,56],(3,2):[0,0,-1,-13,-70],(3,2,1):[0,0,0,1,14]}
    half={(1,):["1/2","-1/2","-3/2","-5/2","-7/2"],(2,):["1/4","1/4","9/4","25/4","49/4"],(3,):["1/8","1/8","-7/8","-55/8","-175/8"],(2,1):["1/4","0","-1/4","-5/2","-35/4"],(3,1):["1/8","0","3/8","25/4","245/8"],(3,2):["1/8","0","-1/8","-17/4","-259/8"],(3,2,1):["1/8","0","0","1/8","35/8"]}
    for kap,row in tab.items():
        d=sum(kap); P=interp(H_values(3,kap,W[kap],d+3),d)
        chk(f"Table1 ints {kap}",[P(-j) for j in range(1,6)]==row,[P(-j) for j in range(1,6)])
        chk(f"Table1 halves {kap}",[P(-Fr(2*a+1,2)) for a in range(5)]==[Fr(x) for x in half[kap]],[str(P(-Fr(2*a+1,2))) for a in range(5)])
    # Example 1.2 and intro polynomial (m=2)
    W2=words(2); P=interp(H_values(2,(2,1),W2[(2,1)],6),3)
    chk("Ex1.2 / intro H(j)=(j+1)(j+2)(2j+3)/6",all(P(j)==Fr((j+1)*(j+2)*(2*j+3),6) for j in range(-6,7)))
    chk("Ex1.2 counts j=3,4 -> 1,5",(N((2,1),3),N((2,1),4))==(1,5) and N((2,1),1)==0 and N((2,1),2)==0)
    # Remark 4.4 / 5.1 numbers
    chk("Rem5.1 s3(3,2)=1,s4=13",(N((3,2),3),N((3,2),4))==(1,13))
    boxes=lambda k,r_: sorted(set(diagram(k))-set(diagram(r_)))
    print("checks run:",len(res["checks"]),"failed:",len(res["fail"]))
    json.dump(res,open("indep_check_result.json","w"),indent=1,default=str)
