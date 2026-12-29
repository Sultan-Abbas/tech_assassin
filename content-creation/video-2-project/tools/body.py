# one continuous hoodie surface (smooth unions), plus the hand; normals come from the surface itself
import numpy as np,json,sys
from skimage.measure import marching_cubes
from concurrent.futures import ProcessPoolExecutor
V=lambda *a:np.array(a,'f8')
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
smax=lambda a,b,k:-smin(-a,-b,k)
def cone(p,a,b,r0,r1):
    d=b-a;h=np.clip(((p-a)@d)/(d@d),0,1);return np.linalg.norm(p-a-h[...,None]*d,axis=-1)-(r0+(r1-r0)*h)
def rbox(p,c,b,r):q=np.abs(p-c)-(b-r);return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def ell(p,c,r):q=(p-c)/r;l=np.linalg.norm(q,axis=-1);return (l-1)*min(r)
def torus(p,c,R,r,sz=1):q=p-c;return np.hypot(np.hypot(q[...,0],q[...,2]/sz)-R,q[...,1])-r
def curve(a,b,c,n=7):
    t=np.linspace(0,1,n)[:,None];return (1-t)**2*a+2*t*(1-t)*b+t*t*c
def arm_pts(sg,q):
    sh=V(sg*1.0,-2.12,-.04);e0,w0=V(sg*1.5,-3.2,.0),V(sg*1.56,-5.0,.12)
    if q==0:return sh,e0,w0
    e1,w1=V(sg*1.55,-2.95,1.12),V(sg*.40,-1.24,1.30);s=q*q*(3-2*q);e=e0+(e1-e0)*s;w=w0+(w1-w0)*q;w[2]+=.75*np.sin(np.pi*q);w[0]+=sg*.25*np.sin(np.pi*q);d=w-e;w=e+d/np.linalg.norm(d)*(1.85+.15*q);return sh,e,w
def hoodie(p,q,arm=None):
    x=p.copy();y=x[...,1]
    d=rbox(x,V(0,-3.9,-.04),V(1.12,2.2,.56),.5);d=smin(d,ell(x,V(0,-2.15,-.04),V(1.12,.52,.54)),.3)
    for sg in(-1,1):
        s,e,w=arm_pts(sg,q if sg>0 else 0);L=curve(s,e+(e-(s+w)/2)*.55,w,44);a=None;m=len(L)-1
        for i in range(m):
            r=lambda u:.42-.03*u;c=cone(x,L[i],L[i+1],r(i/m),r((i+1)/m));a=c if a is None else np.minimum(a,c)
        dw=(L[-1]-L[-2]);dw/=np.linalg.norm(dw);tt=(x-L[-1])@dw;a=smax(a,tt-.0,.05)                      # flat sleeve end
        cf=np.linalg.norm(x-L[-1]-tt[...,None]*dw,axis=-1)-.43;a=smin(a,smax(cf,np.abs(tt+.13)-.12,.06),.05)  # cuff
        a=smax(a,-smax(np.linalg.norm(x-L[-1]-tt[...,None]*dw,axis=-1)-.295,-(tt+.52),.07),.04)               # hollow opening
        d=smin(d,a,.26)
    d=smin(d,ell(x,V(0,-1.72,-.42),V(.86,.34,.42)),.18)                                                   # hood resting behind
    d=smin(d,torus(x,V(0,-1.56,.0),.775,.125,.94),.10)
    d=smax(d,-smax(np.hypot(x[...,0],x[...,2]/.95)-.665,-(y+1.63),.04),.03);return d                          # neck opening
def hand(p):
    d=smin(rbox(p,V(0,.44,0),V(.32,.35,.12),.115),ell(p,V(0,.42,0),V(.36,.44,.21)),.12);d=smin(d,cone(p,V(0,-.30,0),V(0,.2,0),.185,.2),.14)
    for x0,x1,l,r in((-.24,-.31,.78,.088),(-.085,-.105,.92,.094),(.08,.09,.93,.094),(.235,.275,.82,.09)):d=smin(d,cone(p,V(x0,.62,0),V(x1,.62+l*.62,-.06),r+.006,r-.006),.045)
    return smin(d,smin(cone(p,V(.2,.3,.0),V(.43,.52,-.01),.13,.115),cone(p,V(.43,.52,-.01),V(.53,.76,-.05),.115,.1),.04),.09)
def topo(v,F,ed,c):
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components as cc
    N=len(v);u=np.unique(ed,axis=0);k,_=cc(coo_matrix((np.ones(len(u)),(u[:,0],u[:,1])),shape=(N,N)),False)
    b=np.unique(ed,axis=0)[c==1];L=0
    if len(b):q,i=np.unique(b,return_inverse=True);i=i.reshape(-1,2);L,_=cc(coo_matrix((np.ones(len(i)),(i[:,0],i[:,1])),shape=(len(q),)*2),False)
    return dict(pieces=int(k),holes=int(k-(N-len(u)+len(F)+L)//2))
def mesh(f,lo,hi,h):
    ax=[np.arange(l,u+h,h) for l,u in zip(lo,hi)];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1);v,F,_,_=marching_cubes(f(G),0,spacing=(h,)*3);v+=lo
    for _ in range(2):   # slide points onto the exact surface
        e=2e-3;g=np.stack([f(v+e*np.eye(3)[i])-f(v-e*np.eye(3)[i]) for i in range(3)],-1)/(2*e);v-=f(v)[:,None]*g/np.maximum((g*g).sum(1),1e-6)[:,None]
    n=g/np.maximum(np.linalg.norm(g,axis=1),1e-9)[:,None];fn=np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]])
    if (fn*n[F].mean(1)).sum()<0:F=F[:,::-1];fn=-fn
    A=np.linalg.norm(fn,axis=1);ok=A>1e-9;al=((fn*n[F].mean(1)).sum(1)[ok]>0).mean()
    ed=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1);_,c=np.unique(ed,axis=0,return_counts=True)
    out=(f(v+n*.01)>f(v-n*.01)).mean();return v,n,F,dict(verts=len(v),tris=len(F),outward=round(float(out),5),face_agrees=round(float(al),5),non_manifold=int((c>2).sum()),open_edges=int((c==1).sum()),**topo(v,F,ed,c))
def run(k):
    q=k/9;v,n,F,i=mesh(lambda p:hoodie(p,q),V(-2.25,-4.75,-1.25),V(2.45,-1.2,2.45),.034)
    v.astype('f4').tofile(f'bd/v{k}.bin');n.astype('f4').tofile(f'bd/n{k}.bin');F.astype('u4').tofile(f'bd/i{k}.bin')
    s,e,w=arm_pts(1,q);L=curve(s,e+(e-(s+w)/2)*.55,w,44);d=L[-1]-L[-2];d/=np.linalg.norm(d)
    f=d*(1-.42*q)+V(-.12,.98,-.12)*.42*q;f/=np.linalg.norm(f);z=V(0,.1,1)*q+V(.3,.3,1)*(1-q);z-=f*(z@f);z/=np.linalg.norm(z);x=np.cross(f,z);base=L[-1]+d*.12
    return dict(m=np.stack([x,f,z],1).ravel().round(5).tolist(),w=base.round(5).tolist(),**i)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex:R=list(ex.map(run,range(10)))
    v,n,F,i=mesh(hand,V(-.7,-.65,-.5),V(.8,1.5,.5),.016);v=v*1.12;v.astype('f4').tofile('bd/hv.bin');n.astype('f4').tofile('bd/hn.bin');F.astype('u4').tofile('bd/hi.bin')
    zs=[]
    for sg in(-1,1):   # drawstrings lie on the cloth
        P=[]
        for y in np.linspace(-1.86,-2.62,12):
            xx=sg*(.24+.03*np.sin((y+1.9)*4));z=1.2
            for _ in range(80):z-=max(.0005,float(hoodie(V(xx,y,z)[None],0)[0])*.8)
            P.append([xx,float(y),z+.022])
        zs.append(P)
    json.dump(dict(pose=R,strings=zs),open('bd/b.json','w'))
    for r in R:print({k:r[k] for k in('verts','tris','outward','face_agrees','pieces','holes')})
    print('hand',i)
    # collisions: hand against sleeve, sleeve and hand against the head
    from math import isfinite
    r=R[9];M=np.array(r['m']).reshape(3,3);hv=v@M.T+np.array(r['w']);hd=rbox(hv,V(0,-.19,0),V(.94,.89,.86),.34);print('hand inside sleeve cloth',int((hoodie(hv,1)<-.002).sum()),'hand inside head',int((hd<-.002).sum()),'gap to face',round(float(hd.min()),3))
    bv=np.fromfile('bd/v9.bin','f4').reshape(-1,3).astype(float);print('cloth inside head',int((rbox(bv,V(0,-.19,0),V(.94,.89,.86),.34)<-.002).sum()),'neck clearance',round(float((np.hypot(bv[:,0],bv[:,2])[(bv[:,1]>-1.6)]).min()-.6),3))
