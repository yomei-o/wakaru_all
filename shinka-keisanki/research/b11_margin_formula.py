import numpy as np, json
d=json.load(open('b9_margin.json')); g=np.array(json.load(open('p1_zeros.json'))); x=2*g
tc=np.array([np.nan if v is None else v for v in d['tc']]); N=300
X=x[N-1]; I=(np.log(X/(4*np.pi))+1)/(4*np.pi*X)
rows=[]
k=0
while k<249:
    if not np.isnan(tc[k]) and not np.isnan(tc[k+1]) and abs(tc[k]-tc[k+1])<1e-3:
        a,b=k,k+1; zm=(x[a]+x[b])/2; D=x[b]-x[a]
        others=np.delete(np.concatenate([x,-x]),[a,b])
        S=np.sum(1/(zm-others)**2)+0  # tail: ~2*int rho/x^2 small; tail force is linear (-4zI) -> contributes to dDelta/dt = -4I*Delta -> S_eff += 2I
        S+=2*I
        arg=1-S*D*D/2
        pred=np.log(arg)/(4*S) if arg>0 else np.nan
        rows.append((g[a],D/2,tc[a],-D*D/8,pred)); k+=2
    else: k+=1
R=np.array(rows)
print(f"pairs: {len(R)}")
iso=np.abs(R[:,3]/R[:,2]-1); frm=np.abs(R[:,4]/R[:,2]-1)
print(f"isolated -D^2/8 : median rel err {np.nanmedian(iso):.3f}, 90% {np.nanpercentile(iso,90):.3f}")
print(f"formula ln(1-S D^2/2)/(4S): median rel err {np.nanmedian(frm):.3f}, 90% {np.nanpercentile(frm,90):.3f}, nan {np.isnan(R[:,4]).sum()}")
for r in R[np.argsort(-R[:,2])][:8]: print(f"  gamma {r[0]:.2f} gap {r[1]:.3f}: ODE {r[2]:.4f} | isolated {r[3]:.4f} | formula {r[4]:.4f}")
for r in R[np.argsort(R[:,0])][:3]: print(f"  low: gamma {r[0]:.2f} gap {r[1]:.3f}: ODE {r[2]:.4f} | isolated {r[3]:.4f} | formula {r[4]:.4f}")
