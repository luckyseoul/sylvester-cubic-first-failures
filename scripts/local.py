# brute-force: F(x,y) = m solvable mod q for prime powers q (local solvability claim)
F=lambda x,y: x**3-3*x*y*y+y**3
ms=[557,1671,2809,8427,3743,11229,593,1779]
qs=[64,243,125,343,121,169,289,361,23**2,29**2,557**2,53**3,197**2,593**2,37**2]
bad=[]
for m in ms:
    for q in qs:
        if q>400000: continue
        ok=False
        R=range(q)
        cubes={}
        # solve F(x,y)=m mod q by scanning y, then x
        for y in R:
            for x in R:
                if (F(x,y)-m)%q==0: ok=True;break
            if ok: break
        if not ok: bad.append((m,q))
print("unsolvable (m,q):",bad)
