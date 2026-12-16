# Figures for "The first failures of Sylvester's 1879 cubic-form prediction".
# Needs cypari2 (PARI/GP) for the unconditional Thue solver.
import pathlib, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import cypari2
INK="#162e43"; TEAL="#076b67"; AMBER="#c2780a"; SOFT="#58687a"
plt.rcParams.update({"font.family":"DejaVu Sans","axes.edgecolor":INK,"axes.labelcolor":INK,
    "xtick.color":INK,"ytick.color":INK,"text.color":INK,"axes.spines.top":False,"axes.spines.right":False})
out=pathlib.Path(__file__).parent
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
tnf=pari.thueinit(pari('x^3-3*x+1'),1)
rep=lambda m:[tuple(map(int,v)) for v in pari.thue(tnf,m)]
elig=lambda p: bool(pari.isprime(p)) and p%18 in (1,17)
primes=[p for p in range(2,1001) if elig(p)]
status={p:(bool(rep(p)) or bool(rep(3*p))) for p in primes}
fails=[p for p in primes if not status[p]]
print("eligible",len(primes),"fails",fails)

# Figure 1: which eligible primes up to 1000 are reached
fig,ax=plt.subplots(figsize=(9,2.6),dpi=160)
ok=[p for p in primes if status[p]]
ax.scatter(ok,[0]*len(ok),s=40,color=TEAL,label=f"n or 3n is a value of F ({len(ok)})",zorder=3)
ax.scatter(fails,[0]*len(fails),s=70,color=AMBER,marker="X",label=f"neither is a value ({len(fails)})",zorder=4)
for p in fails: ax.annotate(str(p),(p,0),xytext=(0,12),textcoords="offset points",ha="center",color=AMBER,fontsize=9)
ax.axhline(0,color=SOFT,lw=0.6,zorder=1)
ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_xlim(0,1010); ax.set_ylim(-1,1.2)
ax.set_xlabel("eligible prime n  (n ≡ ±1 mod 18)")
ax.legend(frameon=False,loc="lower left",fontsize=9,ncol=2,bbox_to_anchor=(0,-0.02))
ax.set_title("Sylvester's pattern holds for every eligible prime below 557",loc="left",fontweight="bold",fontsize=11)
fig.tight_layout(); fig.savefig(out/"fig1_eligible_primes.png"); plt.close(fig)

# Figure 2: the real curves F = 19 (hit by lattice points) and F = 557 (missed)
F=lambda x,y: x**3-3*x*y*y+y**3
fig,axs=plt.subplots(1,2,figsize=(9,4.4),dpi=160)
R=12; g=np.linspace(-R,R,1200); X,Y=np.meshgrid(g,g)
for ax,m in zip(axs,(19,557)):
    ax.contour(X,Y,F(X,Y),levels=[m],colors=[INK],linewidths=1.6)
    pts=np.array([(x,y) for x in range(-R,R+1) for y in range(-R,R+1)])
    ax.scatter(pts[:,0],pts[:,1],s=3,color=SOFT,alpha=0.5)
    sols=[s for s in rep(m) if abs(s[0])<=R and abs(s[1])<=R]
    if sols:
        sx,sy=zip(*sols); ax.scatter(sx,sy,s=60,color=TEAL,zorder=5,label="integer solutions")
        ax.legend(frameon=True,facecolor="white",edgecolor="none",fontsize=9,loc="lower left")
    ax.set_aspect("equal"); ax.set_xlim(-R,R); ax.set_ylim(-R,R)
    ax.set_title(f"x³ − 3xy² + y³ = {m}",loc="left",fontweight="bold",fontsize=11,color=TEAL if sols else AMBER)
    ax.set_xlabel("x"); ax.set_ylabel("y")
axs[1].text(-11.3,0.3,"no integer solutions anywhere\n(nor for 3·557 = 1671)",color=AMBER,fontsize=9,bbox=dict(facecolor="white",edgecolor="none",pad=2))
fig.tight_layout(); fig.savefig(out/"fig2_curves.png"); plt.close(fig)
print("ok")
