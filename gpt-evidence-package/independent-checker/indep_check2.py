import itertools
from fractions import Fraction as Fr
from indep_check import *
fails=[]; names=[]
def chk2(n,c,d=""):
    names.append(n)
    if not c: fails.append((n,d)); print("FAIL",n,d)
nchk=0
# Lemma 4.1 on all up-sets of P_kappa (m<=4) incl. diagonal predecessor claim and V=2^i
for m in (1,2,3,4):
    parts=strict_parts(m)
    for kap in parts:
        Dg=diagram(kap); S=set(Dg)
        for rho in subparts(kap):
            th=sorted(S-set(diagram(rho))); T=set(th)
            diag=[x for x in th if x[0]==x[1]]
            v=V(th,diag)
            three=any(leq(x,y) and x!=y and leq(y,z) and y!=z for x in th for y in th for z in th)
            nonmin=[d for d in diag if any(leq(y,d) and y!=d for y in th)]
            # claim: diagonal (c,c) nonminimal in theta iff c>0 and (c-1,c) in theta
            for d in diag:
                c=d[0]; pred = c>0 and (c-1,c) in T
                chk2(f"L4.1 pred {kap} {rho} {d}",pred==(d in nonmin)); nchk+=1
            iso=[x for x in th if x not in diag and not any((leq(x,y) or leq(y,x)) and x!=y for y in th)]
            exp=0 if (three or nonmin) else 2**len(iso)
            chk2(f"L4.1 {kap} {rho}",v==exp,(v,exp)); nchk+=1
# Pieri coefficients: (4.2) with c_rho=(-1)^{|theta|-1}V(theta); and Rem 4.4 example (3,2)
for m in (1,2,3,4):
    W=words(m)
    Hp={k:interp(H_values(m,k,W[k],sum(k)+3),sum(k)) for k in strict_parts(m)}
    for kap in strict_parts(m):
        if not kap: continue
        S=set(diagram(kap))
        for j in range(0,4):
            lhs=Hp[kap](j)-Hp[kap](j-1)
            rhs=0
            for rho in subparts(kap):
                if rho==kap: continue
                th=sorted(S-set(diagram(rho))); dg=[x for x in th if x[0]==x[1]]
                rhs+=(-1)**(len(th)-1)*V(th,dg)*Hp[rho](j)
            chk2(f"(4.2) m{m} {kap} j={j}",lhs==rhs,(lhs,rhs)); nchk+=1
    # Remark 6.5: H_k(-3/2)=2^{-k1} H_{k'}(-1), k1>=2
    for kap in strict_parts(m):
        if kap and kap[0]>=2:
            kp=kap[1:]; lhs=Hp[kap](Fr(-3,2)); rhs=Fr(1,2**kap[0])*Hp[kp](-1) if kp else Fr(1,2**kap[0])*1
            chk2(f"Rem6.5 {kap}",lhs==rhs,(lhs,rhs)); nchk+=1
# Rem 4.4 explicit example
S=set(diagram((3,2)))
coef={}
for rho in [(3,1),(2,1),(3,),(2,),(1,),()]:
    th=sorted(S-set(diagram(rho))); dg=[x for x in th if x[0]==x[1]]
    coef[rho]=(-1)**(len(th)-1)*V(th,dg)
chk2("Rem4.4 example coefficients",coef=={(3,1):2,(2,1):-1,(3,):-1,(2,):1,(1,):0,():0},coef); nchk+=1
print("Rem4.4 coefficients:",coef)
# negative controls: the checker must be able to fail
W=words(3); P=interp(H_values(3,(3,),W[(3,)],6),3)
noparity=lambda kap,j: count_maps(kap,1,2*j-1,True,False)
ctrl1 = all(P(-j)==(-1)**3*noparity((3,),j) for j in range(1,5))
ctrl2 = P(Fr(-1,2))==Fr(1,4)
ctrl3 = V([(0,0),(0,1),(1,1)],[(0,0),(1,1)])==0  # nonminimal diagonal should give 0; wrong claim: nonzero
print("negative controls (each should print False for 'would-pass-wrongly'):",ctrl1,ctrl2)
chk2("control: parity-free count must NOT match",not ctrl1); chk2("control: wrong H(-1/2) must NOT match",not ctrl2)
import json; json.dump({"checks":names,"fail":fails},open("indep_check2_result.json","w"),indent=1,default=str)
print("extra checks:",len(names),"failed:",len(fails))
