# Thue-equation check of which eligible targets are represented (n or 3n) by F, unconditional (thueinit flag 1)
import cypari2
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
tnf=pari.thueinit(pari('x^3-3*x+1'),1)
def rep(m):
    s=pari.thue(tnf,m); return [list(map(int,v)) for v in s]
F=lambda x,y: x**3-3*x*y*y+y**3
def elig(p): return pari.isprime(p) and p%18 in (1,17)
primes=[p for p in range(2,1001) if elig(p)]
print("eligible primes <=1000:",len(primes))
fails=[p for p in primes if not rep(p) and not rep(3*p)]
print("failing primes <=1000:",fails)
# sanity: certificate method should see represented ones; show a witness for 17
print("witness 17:",rep(17)[:2], rep(51)[:2])
first7=primes[:7]; print("first seven eligible:",first7)
prods=sorted(set(a*b for i,a in enumerate(first7) for b in first7[i:]))
print("failing products (with repetition) of first seven:",[ (m,[p for p in first7 if m%p==0]) for m in prods if not rep(m) and not rep(3*m)])
# least failing square and least failing product of distinct eligible primes
ep=[p for p in range(2,4000) if elig(p)]
sq=[p*p for p in ep if p<=60]
print("squares up to 53^2:",[(int(pari.sqrtint(m)), bool(rep(m) or rep(3*m))) for m in sq])
pd=sorted(a*b for i,a in enumerate(ep) for b in ep[i+1:] if a*b<=3743)
fp=[m for m in pd if not rep(m) and not rep(3*m)]
print("distinct products <=3743:",len(pd),"failing:",fp)
# check witnesses for smaller ones exist
for m in (557,1671,2809,8427,3743,11229): print(m, rep(m))
