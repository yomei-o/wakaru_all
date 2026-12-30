# 遅れは「足し算」か「掛け算」か：時計の速さ N = √(−g₀₀) の作り方で β が決まり、水星の近日点が変わる
# 足し算：g₀₀ = −(1 − 2U)（67 の線形のまま） → g₀₀ = −1 + 2U − 2βU² で β = 0
# 掛け算：負荷の層ごとに時計の速さが一定の割合で遅れる → N = e^{−U}、g₀₀ = −e^{−2U} = −1 + 2U − 2U² + … で β = 1
# 1PN の運動方程式（試験粒子、G = M = 1、c = 1）：
#   a = −n/r² + (1/r²)[(2(β+γ)/r − γ v²) n + 2(1+γ)(n·v) v]
import numpy as np
def acc(x,v,beta,gam):
    r=np.linalg.norm(x); n=x/r; v2=v@v
    return -n/r**2+(1/r**2)*((2*(beta+gam)/r-gam*v2)*n+2*(1+gam)*(n@v)*v)
def precession(beta,gam,a=400.0,e=0.5,orbits=6):
    rp=a*(1-e); vp=np.sqrt((1+e)/(a*(1-e)))
    x=np.array([rp,0.]); v=np.array([0.,vp]); T=2*np.pi*a**1.5; dt=T/40000
    peri=[]; rprev=[np.inf,np.inf]; t=0; rmin=np.inf; rmax=0
    def f(s):
        return np.concatenate([s[2:],acc(s[:2],s[2:],beta,gam)])
    s=np.concatenate([x,v])
    while t<orbits*T*1.02:
        k1=f(s);k2=f(s+dt/2*k1);k3=f(s+dt/2*k2);k4=f(s+dt*k3); s=s+dt/6*(k1+2*k2+2*k3+k4); t+=dt
        r=np.hypot(*s[:2]); rmin=min(rmin,r); rmax=max(rmax,r)
        if rprev[1]>rprev[0]<r: peri.append(np.arctan2(s[1],s[0]))   # 1 ステップ前が最小
        rprev=[r,rprev[0]]
    peri=np.unwrap(peri); return np.mean(np.diff(peri)), (rmin+rmax)/2, (rmax-rmin)/(rmax+rmin)   # 実際の軌道の a, e
print("1PN の軌道を数値積分（a ≈ 400 M、e ≈ 0.5）。一周ごとの近日点の進み。公式には、実際に回った軌道の近日点・遠日点から求めた a, e を使う")
for lab,b,g in [("ニュートン（β = γ = 0 でも 1PN の補正は残る、参考）",0,0),("足し算の遅れ・67 の線形の表（β = 0、γ = 1）",0,1),("掛け算の遅れ（β = 1、γ = 1）= 一般相対論",1,1),("時計だけ・スカラー（β = 1、γ = 0）",1,0)]:
    d,a,e=precession(b,g); th=6*np.pi/(a*(1-e*e))*(2+2*g-b)/3
    print(f"  {lab}: 数値 {d:.6f} rad/周、公式 6π/(a(1−e²))·(2+2γ−β)/3 = {th:.6f}、比 {d/th:.4f}")
print("\n水星（42.98″/世紀 が一般相対論）に当てはめると")
for lab,b,g in [("足し算（β = 0, γ = 1）",0,1),("掛け算（β = 1, γ = 1）",1,1),("時計だけの足し算（β = 0, γ = 0）",0,0)]:
    print(f"  {lab}: {(2+2*g-b)/3*42.98:.1f}″/世紀")
print("  観測：42.98 ± 0.04″/世紀（惑星の摂動を引いた残り）。メッセンジャーと惑星暦で β − 1 = (−4.1 ± 7.8) × 10⁻⁵")
print("\nシュワルツシルト（等方座標）の g₀₀ を U = M/r で展開：")
U=np.array([1e-3,1e-2,5e-2]); g=((1-U/2)/(1+U/2))**2
for u,gg in zip(U,g): print(f"  U = {u}: −g₀₀ = {gg:.10f}、1 − 2U + 2U² = {1-2*u+2*u*u:.10f}、e^(−2U) = {np.exp(-2*u):.10f}")
print("  → U² までは掛け算の e^(−2U) と一致（β = 1）。U³ からずれる（2PN、掛け算だけでは足りない）")
