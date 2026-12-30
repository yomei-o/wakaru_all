# 二重井戸の厳密なトンネル分裂（格子で対角化、偶奇に分けて桁落ちを避ける）と、インスタントンの公式
# V = (x²−a²)²/(8a²) は ω = 1、S0 = (2/3)a²。インスタントンの公式：ΔE = 2·√(6 S0/π)·e^{−S0}（この形の二重井戸の標準形、ħ = m = ω = 1）
import numpy as np
def V(x,a): return (x*x-a*a)**2/(8*a*a)
def parity(a,odd):
    L=a+7; n=4000; h=L/n; x=(np.arange(n)+ (0.5 if not odd else 1.0))*h
    if odd: x=np.arange(1,n+1)*h      # ψ(0)=0（奇）
    else:   x=(np.arange(n)+0.5)*h     # ψ'(0)=0（偶）：鏡像点 −h/2
    d=1/h**2+V(x,a); o=-0.5/h**2*np.ones(n-1)
    H=np.diag(d)+np.diag(o,1)+np.diag(o,-1)
    if not odd: H[0,0]-=0.5/h**2       # 鏡像で ψ(−h/2)=ψ(h/2)
    return np.linalg.eigvalsh(H)[0]
print(f"{'a':>4} {'S0':>7} {'ΔE 厳密':>12} {'インスタントン':>12} {'比':>7}")
for a in [1.5,2,2.5,3,3.5,4,4.5,5]:
    S0=2*a*a/3; dE=parity(a,True)-parity(a,False); inst=2*np.sqrt(6*S0/np.pi)*np.exp(-S0)
    print(f"{a:4g} {S0:7.3f} {dE:12.4e} {inst:12.4e} {dE/inst:7.4f}")
