# 虚数 i は、計算途中の「保存量」と「解像度」か
import numpy as np
rng=np.random.default_rng(1)
print("(1) 保存：更新 ψ → e^{−iHt}ψ は長さ |ψ| を保つ。i を取ると（e^{−Ht}、e^{+Ht}）保てない")
n=6; M=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); H=(M+M.conj().T)/2
w,V=np.linalg.eigh(H); psi=rng.normal(size=n)+1j*rng.normal(size=n); psi/=np.linalg.norm(psi)
for lab,f in [("e^{−iHt}",lambda t:np.exp(-1j*w*t)),("e^{−Ht}",lambda t:np.exp(-w*t)),("e^{+Ht}",lambda t:np.exp(w*t))]:
    s=" ".join(f"{np.linalg.norm(V@(f(t)*(V.conj().T@psi))):.3g}" for t in [0,1,2,5,10])
    print(f"  {lab:<9}: |ψ| = {s}（t = 0, 1, 2, 5, 10）")
print("\n(2) i は「長さを保つ 90° の回転」：実数の 2×2 行列 J = [[0, −1], [1, 0]] で J² = −1")
J=np.array([[0,-1],[1,0]]); print("  J² =",(J@J).tolist(),"、e^{Jθ} は回転行列：", np.round(np.array([[np.cos(1),-np.sin(1)],[np.sin(1),np.cos(1)]]),3).tolist())
# 実数だけで同じ計算（次元を倍にする）
Hr=np.block([[H.real,-H.imag],[H.imag,H.real]]); Jr=np.block([[np.zeros((n,n)),-np.eye(n)],[np.eye(n),np.zeros((n,n))]])
from numpy.linalg import eigh
wr,Vr=eigh(Hr); x=np.concatenate([psi.real,psi.imag]); t=3.0
Ur=Vr@np.diag(np.cos(wr*t))@Vr.T-Jr@Vr@np.diag(np.sin(wr*t))@Vr.T   # e^{−J H t}（J と H は可換）
xr=Ur@x; pc=V@(np.exp(-1j*w*t)*(V.conj().T@psi))
print(f"  実数 2n 次元で同じ更新：確率の最大のずれ {np.abs((xr[:n]**2+xr[n:]**2)-abs(pc)**2).max():.1e}（1 つの系なら実数だけで再現できる）")
print("\n(3) 解像度：格子の点しかない信号を、1 マス未満ずらす。位相 e^{−ikδ} を掛ける（虚数）か、実数の線形補間か")
N=128; xg=np.arange(N); f=lambda s: np.exp(np.cos(2*np.pi*s/N*3))+0.5*np.sin(2*np.pi*s/N*7)
g=f(xg); k=2*np.pi*np.fft.fftfreq(N)
for d in [0.3,0.5,0.01]:
    ph=np.fft.ifft(np.fft.fft(g)*np.exp(-1j*k*d)).real; li=(1-d)*g+d*np.roll(g,1)
    ex=f(xg-d); print(f"  δ = {d}: 位相で {np.abs(ph-ex).max():.1e}、線形補間で {np.abs(li-ex).max():.1e}")
print("  位相は「格子の点と点の間の位置」を、帯域内なら厳密に覚えている")
print("\n(4) 内部の時計：止まった粒子（量子ウォーク、m = 0.1）の位相は 1 ステップに m だけ進む。位相を読めば 1 ステップより細かい時刻がわかる")
m=0.1; U=np.array([[np.cos(m),-1j*np.sin(m)],[-1j*np.sin(m),np.cos(m)]]); ev,Vv=np.linalg.eig(U); s=Vv[:,np.argmin(np.angle(ev))]
v=s.copy(); ph=[]
for st in range(5): ph.append(np.angle(v[0]/s[0])); v=U@v
print("  位相（rad）:",np.round(np.unwrap(ph),4).tolist(),"→ 1 ステップあたり",round(-np.diff(np.unwrap(ph)).mean(),4))
print("  確率 |ψ|² は止まった粒子では一定で、時刻の情報はすべて位相（虚数の側）に入っている")
