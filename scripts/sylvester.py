# Independent check of Note II (Sylvester's cubic F = x^3 - 3xy^2 + y^3)
import cypari2, itertools
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
K=pari.bnfinit(pari('t^3-3*t+1'),1)
print("disc",pari.nfdisc(pari('t^3-3*t+1')),"class number",K.bnf_get_no(),"cert",pari.bnfcertify(K))
fu=K.bnf_get_fu(); print("fund units",fu)
# are theta and theta-1 a basis of units mod torsion?
th=pari('Mod(t,t^3-3*t+1)')
M_=pari.bnfisunit(K,th); N_=pari.bnfisunit(K,th-1)
print("theta in fu basis",M_,"  theta-1 in fu basis",N_)
# 2. generator table norms
tab={557:(5,-1,2),593:(2,-1,5),647:(3,-1,4),773:(4,2,3),881:(2,2,5),991:(5,4,3),53:(2,1,1),71:(1,1,2),73:(1,2,2),89:(1,-1,3),19:(1,1,1),197:(4,0,1)}
for p,(c0,c1,c2) in tab.items():
    x=c0+c1*th+c2*th**2; print(p,(c0,c1,c2),"norm",pari.norm(x))
print("norm delta",pari.norm(-1-th))
# 3. theta^72 mod M
Mmod=9*19*37*73
def red(x): # coefficient vector mod Mmod
    L=pari.Vec(pari.lift(x)); L=[int(c) for c in L]; L=[0]*(3-len(L))+L; return [c%Mmod for c in L]  # [c2,c1,c0]
print("theta^72 mod M:",red(th**72),"  (theta-1)^72 mod M:",red((th-1)**72), " M=",Mmod)
# orders mod each prime-power factor
for q in (9,19,37,73):
    o=[k for k in range(1,73) if all(c%q==(1 if i==2 else 0) for i,c in enumerate(red(th**k)))][0]
    o2=[k for k in range(1,73) if all(c%q==(1 if i==2 else 0) for i,c in enumerate(red((th-1)**k)))][0]
    print("mod",q,"order theta",o,"order theta-1",o2)
# 4. certificate
def coeff2(x): return red(x)[0]
bases=[]
for p in (557,593,647,773,881,991):
    c=tab[p]; bases.append((f"pi_{p}",c[0]+c[1]*th+c[2]*th**2))
for p in (53,71,73,89):
    c=tab[p]; bases.append((f"pi_{p}^2",(c[0]+c[1]*th+c[2]*th**2)**2))
tau=lambda x: pari.subst(pari.lift(x),'t',pari('t^2-2'))
pi19=1+th+th**2; pi197=4+th**2
for i in range(3):
    g=pi19
    for _ in range(i): g=pari('Mod(%s,t^3-3*t+1)'%tau(g))
    bases.append((f"pi_197*tau^{i}(pi_19)",pi197*g))
# precompute powers mod M
def mulmod(x,y): return pari('Mod(lift(%s),t^3-3*t+1)'%x)*y
thp=[pari('Mod(1,t^3-3*t+1)')]
for k in range(71): thp.append(thp[-1]*th)
t1p=[pari('Mod(1,t^3-3*t+1)')]
for k in range(71): t1p.append(t1p[-1]*(th-1))
# reduce coefficients to keep small
def modM(x): return pari('Mod(lift(%s),t^3-3*t+1)'%pari.lift(pari('Mod(%s,%d)'%(pari.lift(x),Mmod))))
thp=[modM(x) for x in thp]; t1p=[modM(x) for x in t1p]
total=0
for name,Bb in bases:
    for e in (0,1):
        base=modM(Bb*(-1-th)**e)
        cnt=0
        for a in range(72):
            ba=modM(base*thp[a])
            for b in range(72):
                if coeff2(ba*t1p[b])%Mmod==0: cnt+=1
        total+=1
        print(f"{name} e={e}: zero-count {cnt}")
print("choices checked:",total)
