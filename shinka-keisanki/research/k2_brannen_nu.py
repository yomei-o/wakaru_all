import numpy as np
# Brannen form: sqrt(m_i) = mu (1 + sqrt2 cos(delta + 2pi i/3)), allowing negative sqrt (the formula itself decides signs)
def masses(delta,mu=1.0):
    s=mu*(1+np.sqrt(2)*np.cos(delta+2*np.pi*np.arange(3)/3)); return np.sort(s**2), s
dl_lep=0.222239
print("leptons check: delta=2/9 ->", np.round(masses(2/9)[0]/masses(2/9)[0][0],2))
for name,dnu in [('Brannen 2/9+pi/12',2/9+np.pi/12),('lepton delta+pi/12 (measured)',dl_lep+np.pi/12)]:
    m,s=masses(dnu); r=(m[1]**2-m[0]**2)/(m[2]**2-m[0]**2)
    print(f"{name}: delta={dnu:.5f}  sqrt-mass signs {np.sign(s)}  ratio dm21/dm31 = {r:.5f}")
d21,d21e=7.42e-5,0.21e-5; d31,d31e=2.515e-3,0.028e-3   # NuFIT 5.x, normal ordering
R=d21/d31; Re=R*np.sqrt((d21e/d21)**2+(d31e/d31)**2)
print(f"measured ratio dm21/dm31 = {R:.5f} ± {Re:.5f}")
dnu=2/9+np.pi/12; m,s=masses(dnu); scale=np.sqrt(d31/(m[2]**2-m[0]**2)); M=m*scale
print(f"absolute masses (fixing dm31): m = {M} eV ; sum = {M.sum():.5f} eV")
# which delta reproduces the measured ratio?
ds=np.linspace(0.3,0.7,400001); rs=[]
for d in ds:
    m,_=masses(d); rs.append((m[1]**2-m[0]**2)/(m[2]**2-m[0]**2))
rs=np.array(rs); i=np.argmin(abs(rs-R)); 
print(f"delta needed for measured ratio: {ds[i]:.5f}  (Brannen value {2/9+np.pi/12:.5f}; diff {ds[i]-(2/9+np.pi/12):+.5f})")
# sensitivity: d ratio / d delta
j=np.argmin(abs(ds-(2/9+np.pi/12))); print(f"d(ratio)/d(delta) at Brannen point = {np.gradient(rs,ds)[j]:.3f}; ratio error -> delta error {Re/abs(np.gradient(rs,ds)[j]):.5f}")
