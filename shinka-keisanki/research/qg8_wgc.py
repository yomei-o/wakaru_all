# 弱い重力予想（WGC）：荷電粒子を積分すると (F²)² 項（係数 > 0、オイラー–ハイゼンベルク）が出る。
# 磁荷 P のブラックホール（G = 1）：f(r) = 1 − 2M/r + P²/r² − 2γP⁴/r⁶（γ ∝ 係数、γ > 0）
# (1) 極限の質量 M_ext(γ) = min_r M(r)、M(r) = (r/2)(1 + P²/r² − 2γP⁴/r⁶)：γ > 0 で P/M_ext > 1
# (2) 包絡線：dM_ext/dγ = ∂M/∂γ|_{r_ext} = −P⁴/r_ext⁵
# 注：M(r) には r → 0 で −γP⁴/r⁵ → −∞ の枝があるが、そこは場が強すぎて有効理論が壊れる。極限は r ≈ P の局所的な最小。
# 局所最小があるのは γ/P² < 2/135（x³ − x² + 10γ/P² = 0 が x ≈ 1 に根を持つ条件）
# (3) Goon–Penco の関係：dM_ext/dγ = −lim_{T→0} T (∂S/∂γ)_{M,P}、S = π r_h²
import numpy as np
P=1.0
def Mof(r,g): return 0.5*r*(1+P*P/r**2-2*g*P**4/r**6)
def f(r,M,g): return 1-2*M/r+P*P/r**2-2*g*P**4/r**6
def Mext(g):
    r=np.linspace(0.75,1.3,200001); m=Mof(r,g); i=np.argmin(m)
    lo,hi=r[max(i-2,0)],r[i+2]
    for _ in range(100):
        a=lo+(hi-lo)/3;b=hi-(hi-lo)/3
        if Mof(a,g)<Mof(b,g): hi=b
        else: lo=a
    rr=(lo+hi)/2; return Mof(rr,g),rr
def rh(M,g):   # 外側の地平線：大きい r から f の符号が変わる点
    r=np.linspace(0.8,10,400001); v=f(r,M,g); s=np.where(np.diff(np.sign(v))!=0)[0]
    j=s[-1]; lo,hi=r[j],r[j+1]
    for _ in range(80):
        mid=(lo+hi)/2
        if np.sign(f(mid,M,g))==np.sign(f(lo,M,g)): lo=mid
        else: hi=mid
    return (lo+hi)/2
print(f"{'γ':>6} {'M_ext':>10} {'P/M_ext':>9} {'r_ext':>8} {'dM_ext/dγ（数値）':>18} {'−P⁴/r_ext⁵':>11}")
for g in [0,0.001,0.003,0.01]:
    m,r=Mext(g); d=1e-5; dm=(Mext(g+d)[0]-Mext(max(g-d,0))[0])/(2*d if g>0 else d)
    print(f"{g:6g} {m:10.6f} {P/m:9.5f} {r:8.5f} {dm:18.6f} {-P**4/r**5:11.6f}")
print("(3) Goon–Penco：M を極限に近づけ、−T·∂S/∂γ（M, P 固定）が dM_ext/dγ に近づくか（γ = 0.003）")
g=0.003; m0,r0=Mext(g); dg=1e-6
for eps in [1e-2,1e-3,1e-4,1e-5,1e-6,1e-7,1e-8]:
    dg=eps*1e-3; M=m0+eps; r1=rh(M,g); T=(2*M/r1**2-2*P*P/r1**3+12*g*P**4/r1**7)/(4*np.pi)
    dS=(np.pi*rh(M,g+dg)**2-np.pi*rh(M,g-dg)**2)/(2*dg)
    print(f"  M − M_ext = {eps:7.0e}   T = {T:.3e}   ∂S/∂γ = {dS:10.4f} (> 0)   −T·∂S/∂γ = {-T*dS:9.5f}   （包絡線 {-P**4/r0**5:.5f}）")
print("現実の電子：電気力 / 重力 = e²/(G m_e²) =",f"{(1.602176634e-19)**2/(4*np.pi*8.8541878128e-12)/(6.67430e-11*(9.1093837015e-31)**2):.3e}","→ q/m は WGC の下限の",f"{np.sqrt((1.602176634e-19)**2/(4*np.pi*8.8541878128e-12)/(6.67430e-11*(9.1093837015e-31)**2)):.2e}","倍")
