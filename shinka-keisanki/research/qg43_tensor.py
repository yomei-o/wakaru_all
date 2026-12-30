# 重力の場を「表」（対称テンソル h_{μν}）にする。線形化：□ h̄_{μν} = −16π T_{μν}（G = c = 1）、静的なら ∇² h̄_{μν} = −16π T_{μν}
# h_{μν} = h̄_{μν} − ½ η_{μν} h̄（トレースの反転）、η = diag(−1, 1, 1, 1)
import numpy as np
N=97; c=N//2
def poisson(src,iters=6000):
    u=np.zeros((N,N,N))
    for it in range(iters):
        u[1:-1,1:-1,1:-1]=(u[2:,1:-1,1:-1]+u[:-2,1:-1,1:-1]+u[1:-1,2:,1:-1]+u[1:-1,:-2,1:-1]+u[1:-1,1:-1,2:]+u[1:-1,1:-1,:-2]+src[1:-1,1:-1,1:-1])/6
    return u   # ∇²u = −src
z,y,x=np.mgrid[0:N,0:N,0:N]-c
blob=np.exp(-(x**2+y**2+z**2)/(2*2.0**2)); blob/=blob.sum()
U=poisson(blob)   # ∇²U = −blob（U ~ 1/(4πr)）
eta=np.diag([-1.,1,1,1])
def h_from_T(T):   # T: 4×4 の数（空間の形は blob と同じ）→ h_{μν} = 16π U (T − ½ η T^α_α)
    tr=np.einsum('ab,ab',np.linalg.inv(eta),T)
    return 16*np.pi*(T-0.5*eta*tr)
def bend(hcoef,k,b=12):   # 直線 (x, y = b, z = 0) に沿って α = ½ ∫ ∂_y (h_{μν}k^μk^ν) dx
    f=np.einsum('ab,a,b',hcoef,k,k)*U
    dy=(f[c,c+b+1,:]-f[c,c+b-1,:])/2
    return 0.5*dy.sum()
k=np.array([1.,1,0,0])   # 試しの光、+x 向き
print("(1) 止まった質量（T₀₀ = ρ、他は 0）：トレースの反転で h₀₀ と h_xx が自動的に同じ大きさになる")
Ts=np.zeros((4,4)); Ts[0,0]=1
h=h_from_T(Ts); print("  h_{μν} の係数（× U）：h₀₀ =",round(h[0,0],3)," h_xx = h_yy = h_zz =",round(h[1,1],3),"（4π·2 = 25.13）")
a_full=bend(h,k); hc=np.zeros((4,4)); hc[0,0]=h[0,0]; a_clock=bend(hc,k)
print(f"  光の曲がり：表の全部 {a_full:.4f}、時計 h₀₀ だけ {a_clock:.4f}、比 {a_full/a_clock:.3f}（γ = 1 が自動的に出る）")
print("  ゆっくり動く物（k = (1,0,0,0)）は h₀₀ だけを感じる：", round(np.einsum('ab,a,b',h,[1,0,0,0],[1,0,0,0]),3), "（ニュートンの 2Φ に相当）")
print("\n(2) 源が光のビーム（エネルギー ε、向き n）：T_{μν} = ε n_μ n_ν、n = (1, n̂)。トレース 0")
for lab,nh in [("試しの光と平行",[1,0,0]),("反平行",[-1,0,0]),("直角（y 向き）",[0,1,0]),("直角（z 向き）",[0,0,1])]:
    n_up=np.array([1.,*nh]); n_dn=eta@n_up; T=np.outer(n_dn,n_dn)   # 添字を下げた n_μ n_ν
    hb=h_from_T(T); a=bend(hb,k)
    print(f"  ビームが{lab}：曲がり {a:.4f}（止まった質量の {a/a_full:.3f} 倍）、(1 − n̂·m̂)² = {(1-np.dot(nh,[1,0,0]))**2:.0f}")
print("  → 平行に飛ぶ光どうしは引き合わない、正面から向かい合う光は止まった質量の 4 倍（トールマン–エーレンフェスト–ポドルスキー 1931）")
print("\n(3) スカラー（トレースだけ、ノルドシュトローム）なら：h_{μν} ∝ η_{μν} T^α_α")
hs=-8*np.pi*eta*np.einsum('ab,ab',np.linalg.inv(eta),Ts)
print(f"  止まった質量で光の曲がり {bend(hs,k):.2e}（η_{{μν}}k^μk^ν = 0 なので光は曲がらない）")
