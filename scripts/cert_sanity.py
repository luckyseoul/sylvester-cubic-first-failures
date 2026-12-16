# sanity: the mod-72 residue test must NOT rule out represented targets (19, 3*19, 17)
import cypari2
pari=cypari2.Pari()
tnf=pari.thueinit(pari('x^3-3*x+1'),1)
th=pari('Mod(t,t^3-3*t+1)'); M=9*19*37*73
def c2(x):
    L=[int(c) for c in pari.Vec(pari.lift(x))]; L=[0]*(3-len(L))+L; return L[0]%M
def cnt(B):
    n=0
    for a in range(72):
        for b in range(72):
            if c2(B*th**a*(th-1)**b)==0: n+=1
    return n
K=pari.nfinit(pari('t^3-3*t+1'))
for p in (19,17):
    for e in (0,1):
        print(p,e,"represented:",bool(pari.thue(tnf,3**e*p)))
    P=pari.idealprimedec(K,p)[0]; g=pari.bnfisprincipal(pari.bnfinit(pari('t^3-3*t+1')),P)[1]
    gen=pari.Mod(pari.lift(pari.nfbasistoalg(K,g)),pari('t^3-3*t+1'))
    for e in (0,1):
        print("  count for",p,"e=",e,":",cnt(gen*(-1-th)**e))
