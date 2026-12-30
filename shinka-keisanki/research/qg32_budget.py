# 決まりを仮定せず、「有限の計算資源」から作り直す
# (1) 予算の分け方：動き v と内部の時計 r を、一定の予算で分ける。足し算 r + v = 1 か、2 乗の和 r² + v² = 1 か
# (2) 量子セル・オートマトン（1 次元ディラックの量子ウォーク）：1 ステップに隣へ 1 マスしか動けない局所的な更新だけを仮定
import numpy as np
print("(1) ミューオンの寿命（CERN の蓄積リング、Bailey ら 1977）：γ = 29.327、静止寿命 2.19698 μs")
g=29.327; v=np.sqrt(1-1/g**2); t0=2.19698
print(f"  v = {v:.6f} c")
print(f"  2 乗の和の予算 r = √(1 − v²)：実験室の寿命 {t0/np.sqrt(1-v**2):.2f} μs")
print(f"  足し算の予算   r = 1 − v   ：実験室の寿命 {t0/(1-v):.0f} μs")
print(f"  測定値：64.419 ± 0.058 μs → 2 乗の和だけが合う")
print("\n(2) 量子ウォーク：状態 (右向き, 左向き) を、混ぜる（角度 m）→ 右は右へ、左は左へ 1 マス")
def walk(m,N=2401,T=300,k0=0.0,sig=12.0):
    x=np.arange(N)-N//2; psi=np.zeros((2,N),complex)
    env=np.exp(-x**2/(4*sig**2)+1j*k0*x)
    U=np.diag([np.exp(-1j*k0),np.exp(1j*k0)])@np.array([[np.cos(m),-1j*np.sin(m)],[-1j*np.sin(m),np.cos(m)]])
    ev,V=np.linalg.eig(U); j=np.argmin(np.angle(ev)); s=V[:,j]   # 固有値 e^{−iω}、ω > 0 の枝
    psi[0]=s[0]*env; psi[1]=s[1]*env
    psi/=np.sqrt((abs(psi)**2).sum()); cm,sm=np.cos(m),np.sin(m); out=[]
    for t in range(T+1):
        P=(abs(psi)**2).sum(0); out.append(((P*x).sum(),P))
        a=cm*psi[0]-1j*sm*psi[1]; b=-1j*sm*psi[0]+cm*psi[1]
        psi=np.array([np.roll(a,1),np.roll(b,-1)])
    return x,out
# 光円錐：1 点から出発した状態は、t ステップ後に |x| ≤ t の外に厳密に 0
N=401; x=np.arange(N)-N//2; psi=np.zeros((2,N),complex); psi[0,N//2]=1
m=0.3; cm,sm=np.cos(m),np.sin(m)
for t in range(100):
    a=cm*psi[0]-1j*sm*psi[1]; b=-1j*sm*psi[0]+cm*psi[1]; psi=np.array([np.roll(a,1),np.roll(b,-1)])
P=(abs(psi)**2).sum(0); print(f"  点から出発し 100 ステップ：|x| > 100 の確率 = {P[np.abs(x)>100].sum():.1e}（局所的な更新だけで、最高速度 1 マス/ステップが決まる）")
print("\n  分散関係 cos ω = cos m · cos k（数値の群速度と比較、m = 0.1）")
m=0.1
for k0 in [0.05,0.1,0.3,1.0]:
    xx,out=walk(m,k0=k0,T=400,sig=40.0); vnum=(out[-1][0]-out[100][0])/300
    w=np.arccos(np.cos(m)*np.cos(k0)); vth=np.cos(m)*np.sin(k0)/np.sin(w); vrel=k0/np.sqrt(k0**2+m**2)
    print(f"  k = {k0:4.2f} : 群速度 数値 {vnum:.4f}、理論 {vth:.4f}、特殊相対論 p/E = {vrel:.4f}")
print("\n  質量 0（m = 0）：ω = k が厳密 → 光は波長によらず同じ速さ（エネルギーによる速さのずれが 0）")
print("  質量があると、格子の目盛り（k ~ 1）でずれる：E² = m² + k² からのずれ")
for k in [0.01,0.1,0.3,1.0]:
    m=0.01; w=np.arccos(np.cos(m)*np.cos(k)); print(f"  m = 0.01, k = {k:4}: ω = {w:.6f}、√(m²+k²) = {np.sqrt(m*m+k*k):.6f}、相対ずれ {abs(w-np.sqrt(m*m+k*k))/w:.1e}")
print("\n(3) 内部の時計：止まった粒子の時計の振動数は ω(0) = m。動く粒子では？ dω/dm の比で、内部の進み ∂ω/∂m = (m/ω)（連続極限）")
for k in [0.0,0.05,0.1,0.3]:
    m=0.1; h=1e-6; w=lambda mm: np.arccos(np.cos(mm)*np.cos(k))
    r=(w(m+h)-w(m-h))/(2*h); print(f"  k = {k:4}: 内部の進み ∂ω/∂m = {r:.4f}、√(1 − v²) (v = 群速度) = {np.sqrt(1-(np.cos(m)*np.sin(k)/np.sin(w(m)))**2) if k>0 else 1.0:.4f}")
