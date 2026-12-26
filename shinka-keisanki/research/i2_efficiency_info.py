# 番外⑨の効率 η = (E[w z])² / E[w²]（線形の重み w = z が 1）を、選択の情報量 D = KL(Q‖P) で書く
#   ボルツマン w ∝ e^{bz}（大集団の極限）：Q = N(b,1) → D = b²/2、E[wz]/E[w] = b、E[w²]/E[w]² = e^{b²} = e^{2D}
#   → η = 2D e^{−2D}、最大 1/e は D = ½ ナット
#   正の重み一般：コーシー・シュワルツで η ≤ E[z_+²] = ½（w ∝ max(z,0) で等号）
#   情報の上限：(E_Q z)² ≤ 2D、E[w²]/E[w]² = 1 + χ²(Q‖P) ≥ e^{D}（レニー 2 ≥ KL）→ η ≤ 2D e^{−D} ≤ 2/e
import numpy as np
rng = np.random.default_rng(0)
z = rng.standard_normal(4_000_000)
def stats(w):
    w = w / w.mean()
    EQz = np.mean(w * z); M2 = np.mean(w**2)
    D = np.mean(w * np.log(np.where(w > 0, w, 1)))      # KL(Q‖P) = E_P[w ln w]
    return EQz, M2, D, EQz**2 / M2
print('weight          E_Q[z]   E[w^2]   D(nats)   eta     2De^-2D   2De^-D   sqrt(2D)')
for b in [0.5, 1.0, 1.5, 2.0]:
    EQz, M2, D, eta = stats(np.exp(b * z))
    print(f'Boltzmann b={b:3}  {EQz:.4f}  {M2:8.3f}  {D:.4f}   {eta:.4f}  {2*D*np.exp(-2*D):.4f}   {2*D*np.exp(-D):.4f}   {np.sqrt(2*D):.4f}')
for name, w in [('z_+ (truncated)', np.maximum(z, 0)), ('top 50%', (z > 0).astype(float)), ('top 27%', (z > 0.6128).astype(float)),
                ('top 10%', (z > 1.2816).astype(float))]:
    EQz, M2, D, eta = stats(w)
    print(f'{name:15s} {EQz:.4f}  {M2:8.3f}  {D:.4f}   {eta:.4f}  {"":8s}  {2*D*np.exp(-D):.4f}   {np.sqrt(2*D):.4f}')
# どんな正の重みでも η ≤ ½ を、ランダムな正の重み関数で探して確かめる（ES で重み関数を探す）
best = 0
for _ in range(3000):
    c = rng.standard_normal(6)
    w = np.exp(np.polynomial.polynomial.polyval(np.clip(z[:200000], -5, 5), c * [0, 1, .3, .1, .03, .01]))
    if not np.all(np.isfinite(w)): continue
    zz = z[:200000]; w = w / w.mean(); eta = np.mean(w * zz)**2 / np.mean(w**2)
    best = max(best, eta)
print('random positive weight functions: best eta =', round(best, 4), '(theorem: <= 0.5)')
