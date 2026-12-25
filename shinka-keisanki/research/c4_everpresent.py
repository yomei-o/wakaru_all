# Toy "ES-universe": baseline = running average of Planck-scale vacuum fluctuations over N(t) ∝ t^4 cells (past light cone).
# Residual Lambda(t) = S(N)/N with S a random walk (sum of ±1 per cell). Check: |Lambda| ~ 1/sqrt(N) ∝ t^-2 ∝ H^2  (tracking), random sign flips.
import numpy as np
rng=np.random.default_rng(0)
ts=np.geomspace(1,1e6,601)     # time in arbitrary units (t^4 cells)
N=ts**4
def path():
    dN=np.diff(np.concatenate([[0],N])); S=np.cumsum(rng.standard_normal(len(N))*np.sqrt(dN))
    return S/N
P=np.array([path() for _ in range(2000)])
ratio=P*ts**2                  # Lambda / H^2  with H ~ 1/t
print("E|Lambda|*sqrt(N) at early/mid/late:",np.round(np.abs(P[:,[100,300,600]]).mean(0)*np.sqrt(N[[100,300,600]]),3))
print("Lambda/H^2: std at early/mid/late:",np.round(ratio[:,[100,300,600]].std(0),3)," -> O(1) at all times = tracking")
flips=(np.diff(np.sign(P[:,300:]),axis=1)!=0).sum(1)
print("sign flips over last 3 decades of t: mean",flips.mean())
# correlation in log-time: how fast does Lambda/H^2 decorrelate per e-fold of t?
lt=np.log(ts); i=300
for dl in [0.5,1,2,4]:
    j=i+int(round(dl/(lt[1]-lt[0]))); print(f"  corr(Lambda/H^2 at t, at t*e^{dl}) = {np.corrcoef(ratio[:,i],ratio[:,j])[0,1]:.3f}  (theory (t/t')^2 = {np.exp(-2*dl):.3f})")
