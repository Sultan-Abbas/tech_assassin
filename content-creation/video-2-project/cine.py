import numpy as np,json
from scipy.signal import fftconvolve,butter,sosfilt
SR=48000;J=json.load(open('ev.json'));ev=J['ev'];D=J['dur'];M=json.load(open('mark.json'));N=int(SR*D);R=np.random.default_rng(21);W=lambda i,j:ev[i]['w'][j][1]
dry=np.zeros((N+SR*4,2));wet=np.zeros_like(dry);T=lambda d:np.arange(int(d*SR))/SR
bp=lambda x,lo,hi,o=2:sosfilt(butter(o,[lo,hi],'bp',fs=SR,output='sos'),x);nz=lambda d,lo,hi:(lambda y:y/abs(y).max())(bp(R.standard_normal(int(d*SR)),lo,hi))
def put(x,t,g,pan=0,send=.4):
    i=max(0,int(t*SR));x=x[:len(dry)-i]
    for c,p in((0,np.sqrt((1-pan)/2)*1.414),(1,np.sqrt((1+pan)/2)*1.414)):dry[i:i+len(x),c]+=x*g*p;wet[i:i+len(x),c]+=x*g*p*send
def hit(t,g,d=1.5,f=(95,36),send=.5):
    x=T(d);s=np.sin(2*np.pi*np.cumsum(f[1]+(f[0]-f[1])*np.exp(-x*16))/SR)*np.exp(-x*2.9);s=np.tanh(s*2.2)*.62   # a little drive so phones can play it
    put(s,t,g,0,send);put(nz(.35,110,900)*np.exp(-T(.35)*13),t,g*.55,0,send+.3);put(nz(.09,900,5000)*np.exp(-T(.09)*55),t,g*.16,0,.8)
def riser(t0,t1,g,lo=250,hi=5200):
    d=t1-t0;x=T(d)/d;a=nz(d,lo,lo*3.2);b=nz(d,hi*.4,hi);y=(a*(1-x)+b*x)*x**2.4*np.clip((1-x)/.03,0,1);put(y,t0,g,0,.35)
def suck(t1,d,g):y=nz(d,300,3800)*(T(d)/d)**4;put(y,t1-d,g,0,.2)
def rumble(t0,t1,g):
    d=t1-t0;x=T(d);y=nz(d,38,170)*(.75+.25*np.sin(2*np.pi*.9*x))*np.clip(x/.25,0,1)*np.clip((d-x)/.5,0,1);put(y,t0,g,0,.25)
def drop(t,g,d=1.1):x=T(d);put(np.tanh(1.8*np.sin(2*np.pi*np.cumsum(34+120*np.exp(-x*3.4))/SR)*np.exp(-x*2.2))*.7,t,g,0,.35)
def shimmer(t,g,d=1.4):
    for i in range(26):
        f=R.uniform(2600,7600);x=T(R.uniform(.25,.7));put(np.sin(2*np.pi*f*x)*np.exp(-x*9)*np.minimum(1,x/.004),t+R.uniform(0,d*.55),g*R.uniform(.3,1)/5,R.uniform(-.8,.8),.9)
def shing(t,g):
    x=T(1.5);y=sum(a*np.sin(2*np.pi*f*x*(1+.012*np.exp(-x*9)))*np.exp(-x*k) for f,a,k in((2137,.6,3.2),(3391,1,3.6),(4873,.8,4.4),(6620,.55,5.5),(8410,.3,7)));put(y/abs(y).max()*np.minimum(1,x/.012),t,g,.15,.6);s=nz(.32,3200,11000)*np.sin(np.pi*np.minimum(1,T(.32)/.32))**2;put(s,t-.2,g*.6,-.2,.4)
def clank(t,g):
    x=T(.8);y=sum(a*np.sin(2*np.pi*f*x)*np.exp(-x*k) for f,a,k in((311,1,9),(742,.7,11),(1267,.5,14),(2210,.35,20)));put(y/abs(y).max(),t,g,0,.6)
S=M
riser(S['GON']-1.0,S['GON'],.10);hit(S['GON'],.2,1.0)

if J['v']==1:pass   # the laugh is cut dead instead
else:hit(S['WOW'],.12,1.0)
suck(S['SL'],.3,.16);drop(S['SL'],.26,1.0);hit(S['A3']+.36,.3,1.5);
suck(S['A4'],.4,.22);drop(S['A4'],.3);rumble(S['A4']+.1,S['FALL']+.15,.11);hit(S['HIT'],.34,1.3,(80,33))
for i,k in enumerate(S['knock']):hit(k,.13 if i<3 else .1,.6,(120,48),.6)
riser(S['A6']-1.0,S['A6']-.02,.2);hit(S['A6'],.36,1.8);shimmer(S['A6']+.05,.2);hit(S['A6']+.5,.3,1.2,(110,40))
suck(S['A7'],.3,.12);shimmer(S['PLAN'],.09,.9)
riser(S['TAP']-.7,S['TAP'],.1);hit(S['TAP'],.16,.8)
suck(S['HAND'],.35,.16);hit(S['HAND'],.32,1.3);clank(S['HAND'],.13);hit(S['MCP'],.17,.9);
for i,c in enumerate(S['cards']):hit(c,.09+.012*i,.5,(130,55),.4)
drop(S['A9']-.02,.2,.9);hit(S['BUZZ'],.2,1.1);suck(W(21,4),.5,.12);shimmer(W(21,4),.12)
riser(S['DONE']-.75,S['DONE'],.13);hit(S['DONE'],.3,1.3);shimmer(S['DONE']+.03,.2)
hit(ev[25]['t']-.1,.18,1.0);riser(S['A12']-1.1,S['A12']-.02,.17);hit(S['A12'],.4,2.2,(100,34),.7);shing(S['A12']+.12,.13)
L=T(2.4);ir=R.standard_normal((len(L),2))*np.exp(-L*2.9)[:,None];ir=sosfilt(butter(2,[140,4800],'bp',fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0))
y=dry+.75*np.stack([fftconvolve(wet[:,c],ir[:,c])[:len(dry)] for c in(0,1)],1);y=y[:N]
g=np.ones(N);a,b=int((S['FALL']+.1)*SR),int((S['A5']-.02)*SR);f=int(.35*SR);g[a:a+f]=np.linspace(1,0,f);g[a+f:b]=0;y*=g[:,None];np.save('cine.npy',y);print('cine peak',round(abs(y).max(),2))
