import numpy as np
w=np.linspace(-300,300,3000001); dw=w[1]-w[0]
def test(name,G,w0):
    G0=np.interp(w0,w,G); m=np.abs(w-w0)>1e-6
    C=-np.sum((G0-G[m])/(w[m]-w0)**2)*dw/np.pi/G0
    out=[]
    for tau in [20,50,200]:
        x=(w-w0)*tau/2; R=np.sum(G*tau/(2*np.pi)*np.sinc(x/np.pi)**2)*dw/G0
        out.append(f"tau={tau}: (R/R_GR-1)*tau={((R-1)*tau):+.3f}")
    print(f"{name:38s} predicted C={C:+.3f} ({'anti-Zeno' if C>0 else 'Zeno'})  |  "+"  ".join(out))
for wc in [2,10]:
    G=np.where(w>0,w*np.exp(-w/wc),0.0); test(f"ohmic, wc={wc}, w0=1",G,1.0)
G=np.where(w>0,w**3*np.exp(-w/5),0.0); test("super-ohmic w^3, wc=5, w0=1",G,1.0)
G=np.where(w>0,np.sqrt(w)*np.exp(-w/5),0.0); test("sub-ohmic sqrt(w), wc=5, w0=1",G,1.0)
G=np.exp(-(w-3)**2/2)+0.05; test("gaussian peak at 3 + flat, w0=1",G,1.0)
G=np.exp(-(w-1)**2/2)+0.05; test("gaussian peak at w0",G,1.0)
