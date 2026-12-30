# 電磁気力は「位相の換算表」か：2 次元格子、隣どうしの換算 U = e^{iθ}（リンク）
import numpy as np
rng=np.random.default_rng(2)
L=160
def H(psi,thx,thy):   # ホッピング t = 1、リンクの位相つき：(Hψ)(x) = −Σ U ψ(隣)
    return -(np.exp(1j*thx)*np.roll(psi,-1,1)+np.roll(np.exp(-1j*thx)*psi,1,1)+np.exp(1j*thy)*np.roll(psi,-1,0)+np.roll(np.exp(-1j*thy)*psi,1,0))
def evolve(psi,thx,thy,T,dt=0.05,every=20):
    out=[]; n=int(T/dt)
    for s in range(n+1):
        if s%every==0:
            P=abs(psi)**2; yy,xx=np.mgrid[0:L,0:L]; out.append(((P*xx).sum(),(P*yy).sum(),P.sum()))
        k1=-1j*H(psi,thx,thy); k2=-1j*H(psi+dt/2*k1,thx,thy); k3=-1j*H(psi+dt/2*k2,thx,thy); k4=-1j*H(psi+dt*k3,thx,thy)
        psi=psi+dt/6*(k1+2*k2+2*k3+k4)
    return psi,np.array(out)
yy,xx=np.mgrid[0:L,0:L]
def packet(x0,y0,k0,s=8.0):
    p=np.exp(-((xx-x0)**2+(yy-y0)**2)/(4*s*s)+1j*k0*xx); return p/np.sqrt((abs(p)**2).sum())
print("(1) マスごとに位相のゼロ点を勝手に付け直す：ψ → e^{iα}ψ、リンク θ → θ + α(x) − α(隣)。確率は変わるか")
B=0.01; thx=-B*(yy-80);   # ランダウゲージを波束の位置に合わせる（運動の運動量 = k − A）
thy=np.zeros((L,L))
psi0=packet(80,80,0.3)
_,o1=evolve(psi0.copy(),thx,thy,40)
al=rng.uniform(0,2*np.pi,(L,L))
thx2=thx+al-np.roll(al,-1,1); thy2=thy+al-np.roll(al,-1,0)
_,o2=evolve(psi0*np.exp(1j*al),thx2,thy2,40)
print(f"  ランダムな付け直しの前後で、重心の軌跡の最大のずれ {np.abs(o1[:,:2]-o2[:,:2]).max():.1e}（確率は同じ）")
print("\n(2) 換算表を一周したずれ（1 マスの四角形あたり B）だけが意味をもつ：一様な B でサイクロトロン運動")
k0=0.3; v=2*np.sin(k0); wc=2*B*np.cos(k0)   # 格子：群速度 2 sin k、有効質量の逆数 2 cos k
T=2*np.pi/wc
psi,o=evolve(packet(80,80+0,k0),thx,thy,T*1.0,every=40)
xc,yc=o[:,0],o[:,1]
R=0.5*(xc.max()-xc.min()); Ry=0.5*(yc.max()-yc.min())
print(f"  一周の時間（格子の予言 2π/(2B cos k)）= {T:.0f}、軌道の半径 x 方向 {R:.1f}、y 方向 {Ry:.1f}、予言 v/ω_c ≈ k/B = {k0/B:.1f}（格子の補正つき sin k/(B cos k) = {np.sin(k0)/(B*np.cos(k0)):.1f}）")
print(f"  一周後の重心 ({xc[-1]:.1f}, {yc[-1]:.1f})（出発 (80, 80)）、確率の合計 {o[-1,2]:.6f}")
print("\n(3) アハラノフ–ボーム：場のない輪でも、輪を貫く換算のずれ Φ でエネルギーが変わる（周期 2π）")
Nr=12
for Phi in [0,np.pi/2,np.pi,2*np.pi]:
    Hm=np.zeros((Nr,Nr),complex)
    for j in range(Nr):
        Hm[j,(j+1)%Nr]=-np.exp(1j*Phi/Nr); Hm[(j+1)%Nr,j]=-np.exp(-1j*Phi/Nr)
    print(f"  Φ = {Phi/np.pi:.1f}π: 一番低いエネルギー {np.linalg.eigvalsh(Hm)[0]:.5f}")
