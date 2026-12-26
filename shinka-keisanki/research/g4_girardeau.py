# Bose–Fermi 対応（Girardeau 1960）：1 次元のぶつからないボース粒子 ψ_B = |ψ_F|
# 位置の統計（密度・対相関）は自由フェルミ粒子＝GUE＝零点と同じ。違いは運動量分布だけ。
import numpy as np, itertools
L = 1.0
def ks(N): return 2 * np.pi * (np.arange(N) - (N - 1) / 2)          # N 奇数：基底状態の運動量
def psiF(X, N):   # X: (..., N)
    k = ks(N); M = np.exp(1j * X[..., :, None] * k[None, :])          # (..., N, N)
    return np.linalg.det(M)
# 1) 総当たり（N = 3）：対相関と 1 体密度行列
N, M = 3, 120
y = (np.arange(M) + 0.5) / M
X2, X3 = np.meshgrid(y, y, indexing='ij')
def rho_brute(x, boson):
    A = psiF(np.stack([np.full_like(X2, 0.0), X2, X3], -1), N)
    B = psiF(np.stack([np.full_like(X2, x), X2, X3], -1), N)
    if boson: A, B = np.abs(A), np.abs(B)
    return N * np.mean(np.conj(A) * B).real
norm = N * np.mean(np.abs(psiF(np.stack([np.random.rand(200000, 3)], 0)[0], N))**2)  # 規格化
# 2) 行列式の公式：ρ_B(x) = (1/L) Σ_ab conj φ_a(0) φ_b(x) cof(A)_ab、A_ab = δ_ab − 2∫_0^x conj φ_a φ_b
def rho_det(x, N):
    k = ks(N); d = k[None, :] - k[:, None]
    with np.errstate(invalid='ignore', divide='ignore'):
        I = np.where(np.abs(d) < 1e-12, x, (np.exp(1j * d * x) - 1) / (1j * np.where(d == 0, 1, d)))
    A = np.eye(N) - 2 * I
    C = np.linalg.det(A) * np.linalg.inv(A).T
    return (np.conj(np.ones(N))[:, None] * np.exp(1j * k * x)[None, :] * C).sum().real
xs = [0.0, 0.1, 0.25, 0.4, 0.5]
print('N=3  x   fermion_brute  boson_brute  boson_det')
for x in xs:
    print(f'   {x:.2f}  {rho_brute(x, False)/norm*N:9.4f}  {rho_brute(x, True)/norm*N:9.4f}  {rho_det(x, 3):9.4f}')
# 3) 運動量分布 n(k) = ∫ ρ(x) e^{-ikx} dx（L = 1、k = 2πm）
print('\nN   n_F(0)  n_B(0)  n_B(0)/sqrt(N)   n_B(k=2pi*(N+1)/2) (fermion: 0)')
xg = (np.arange(4000) + 0.5) / 4000
for N in [3, 5, 9, 17, 33, 65, 129]:
    r = np.array([rho_det(x, N) for x in xg])
    n0 = r.mean(); mh = (N + 1) // 2
    nk = (r * np.cos(2 * np.pi * mh * xg)).mean()
    print(f'{N:3d}  1.000  {n0:6.3f}  {n0/np.sqrt(N):6.3f}   {nk:7.4f}')
# 4) 対相関（位置の統計）は同じ：g(x) = 1 − (sin πNx / N sin πx)^2（自由フェルミ粒子 = CUE）
N = 3
for x in [0.05, 0.15, 0.3, 0.5]:
    A = psiF(np.stack([np.zeros(M*M), np.full(M*M, x), np.random.rand(M*M)], -1), N)
    g = np.mean(np.abs(A)**2) * (N - 1) / norm   # norm = N∫|ψ|²
    print(f'g({x}) sampled {g:.4f}   1-(sin/..)^2 {1-(np.sin(np.pi*N*x)/(N*np.sin(np.pi*x)))**2:.4f}  (boson: same |psi|^2)')
