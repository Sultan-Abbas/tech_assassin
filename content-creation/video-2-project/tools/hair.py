import numpy as np,json,re
from body import mesh,smin,smax,rbox,V
from concurrent.futures import ProcessPoolExecutor
def cat(P,n):
    P=np.array(P,'f8');P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for u in np.linspace(0,len(P)-3-1e-6,n):
        i=int(u);t=u-i;a,b,c,d=P[i:i+4];o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o)
LK=[]
for i,(y0,ym,d,z) in enumerate([[.80,.74,.02,.96],[.92,.92,.12,.86],[.98,1.06,.22,.66],[1.02,1.16,.3,.4],[1.02,1.2,.32,.1],[1.0,1.18,.3,-.2],[.96,1.12,.26,-.5]]):LK.append(([[.74,y0-.1,z-.12],[.5,y0+.1,z-.02],[.16,ym+.17,z+.04],[-.32,ym+.2,z+.05],[-.78,ym-.03-.02*i,z-.02],[-1.06,ym-.42,z-.12],[-1.1,.16+.06*i,z-.2]],.235+.012*(i%3)))
LK+=[([[-.2,1.24,.82],[-.62,1.12,.88],[-.95,.86,.78],[-1.13,.52,.6],[-1.17,.2,.5]],.2),([[-.45,1.3,.5],[-.85,1.14,.5],[-1.12,.8,.4],[-1.2,.45,.28]],.2),([[.8,1.0,.52],[.55,1.24,.58],[.22,1.4,.55],[-.2,1.48,.5],[-.62,1.34,.44],[-.95,1.05,.34]],.21)]
for i,(y,z) in enumerate([[.82,.82],[.95,.6],[1.04,.32],[1.04,0],[1.0,-.35]]):LK.append(([[.34,y+.16,z-.05],[.68,y+.2,z-.01],[.96,y,z-.05],[1.07,y-.3,z-.1],[1.07,.2+.04*i,z-.14]],.2))
LK.append(([[.45,1.24,.42],[.82,1.2,.38],[1.1,.95,.28],[1.21,.66,.18]],.19))
SG=[]
for k,(P,r) in enumerate(LK):
    C=cat(P,46);t=np.gradient(C,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];o=C-V(0,.2,-.1);b=np.cross(t,o);b/=np.linalg.norm(b,axis=1)[:,None];u=np.linspace(0,1,46);w=np.minimum(1,.55+1.5*u)*np.where(u>.6,1-.72*(np.clip(u-.6,0,1)/.4)**1.7,1)
    for q,(of,rr) in enumerate(((-.62,.60),(0,.74),(.62,.60))):
        S=C+b*(of*r*w*(1+.12*np.sin(k*2+q*1.7+u*3)))[:,None];SG.append((S,rr*r*w))
def strand(p,S,R):
    d=np.full(p.shape[:-1],9.)
    for i in range(len(S)-1):
        v=S[i+1]-S[i];h=np.clip((p-S[i])@v/(v@v),0,1);d=np.minimum(d,np.linalg.norm(p-S[i]-h[...,None]*v,axis=-1)-(R[i]+(R[i+1]-R[i])*h))
    return d
def f(p):
    d=rbox(p,V(0,.55,-.24),V(1.03,.65,.81),.4)
    for s in(-1,1):d=smin(d,rbox(p,V(s*.965,.36,.34),V(.095,.42,.24),.09),.05)
    for S,R in SG:
        m=.14;lo,hi=S.min(0)-R.max()-m,S.max(0)+R.max()+m;k=((p>lo)&(p<hi)).all(-1)
        if k.any():d[k]=smin(d[k],strand(p[k],S,R),.032)
    return d
def go(c):
    lo,hi=c
    return None
v,n,F,i=mesh(f,V(-1.6,-.35,-1.35),V(1.65,1.95,1.45),.027)
from scipy.sparse import coo_matrix
E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);A=coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(len(v),)*2).tocsr();A=A+A.T;n0=n.copy()
for _ in range(18):n=A@n+n*3;n/=np.linalg.norm(n,axis=1)[:,None]
print('hair',i,'normals still outward',round(float(((n*n0).sum(1)>0).mean()),5))
v.astype('f4').tofile('bd/rv.bin');n.astype('f4').tofile('bd/rn.bin');F.astype('u4').tofile('bd/ri.bin')
