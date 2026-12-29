import json,numpy as np,wave,soundfile as sf
from scipy.ndimage import uniform_filter1d as uf
from scipy.signal import resample
import os
def meme(n):f=f'audio/{n}.wav';return sf.read(f)[0] if os.path.exists(f) else np.zeros((3*48000,2))   # a missing meme sound is just silent
src=open('sfx/synth.py').read().split("# title hit")[0];E=json.load(open('ev.json'));ev=E['ev'];D=E['dur'];M=json.load(open('mark.json'))
src=src.replace("N=SR*10","N=int(SR*%f)"%D);i=src.index("add(nz(10,60,500)");k=src.index("def breath");exec(src[:i]+src[k:])
W=lambda i,j:ev[i]['w'][j][1]
def poof(t,g=.2):add(boom(.12,330,170,30),t,g);add(nz(.05,1200,7000)*np.exp(-T(.05)*80),t,g*.35)
def key(t,g=.09):add(tick(R.uniform(2700,3400),.025),t,g);add(boom(.03,260,190,80),t,g*.6)
def thud(t,g=.4):add(boom(.5,130,48,9),t,g);add(nz(.08,500,5000)*np.exp(-T(.08)*50),t,g*.25)
def fsnap(t,g=.5):add(nz(.09,1400,9000)*np.exp(-T(.09)*75),t,g);add(boom(.05,900,500,70),t,g*.6)
def chirp(t,g,f,pan):
    for p in range(3):
        d=.034;x=T(d);add(np.sin(2*np.pi*f*x)*np.sin(np.pi*x/d)**2*(1+.25*np.sin(4*np.pi*f*x)),t+p*.05,g,pan)
def knock(t,g=.4):add(boom(.16,240,120,26),t,g);add(metal(.25,[1450,2310,3720],22),t,g*.22);add(nz(.03,900,6000)*np.exp(-T(.03)*120),t,g*.4)
def paper(t,g=.1):add(whoosh(.13,.5,1200,7500),t,g,R.uniform(-.5,.5))
def bubble(t,g=.1,f=420):
    d=R.uniform(.05,.1);x=T(d);add(np.sin(2*np.pi*np.cumsum(f*(1+1.1*x/d))/SR)*np.sin(np.pi*x/d)**1.5,t,g,R.uniform(-.5,.5))
def cartoon(n,t,g,up=1.35,ks=(0,1,2)):
    for q,k in enumerate(ks):
        x=sf.read(f'sfx/voc_{n}_{k}.wav')[0];x=x/abs(x).max();u=up*(1+.09*(q-1));x=resample(x,int(len(x)*2/u));add(x,t+q*.045,g/len(ks)**.5,(q-1)*.55)
def hum(a,b,g):
    # closed-mouth "mmm" on one note, three voices, breathing in and out; no tune and no instrument
    n=int((b-a)*SR);x=np.arange(n)/SR;y=np.zeros(n)
    for v,(f0,am) in enumerate(((98,1),(98.7,.8),(196.6,.35))):
        dr=np.interp(x,np.arange(0,b-a+1,.35),R.normal(0,.006,len(np.arange(0,b-a+1,.35))));f=f0*(1+dr+.006*np.sin(2*np.pi*(4.6+v*.3)*x+v));ph=2*np.pi*np.cumsum(f)/SR
        for h in range(1,14):
            F=f0*h;A=1/(1+((F-240)/110)**2)+.22/(1+((F-1050)/160)**2)+.1/(1+((F-2150)/220)**2);y+=am*A*np.sin(h*ph+v*h*.7)/h**.35
    y+=.05*nz((n+1)/SR,300,1800)[:n];br=.62+.38*np.sin(2*np.pi*x/3.4-1.2);y*=br*np.clip(x/.8,0,1)*np.clip((b-a-x)/.8,0,1);add(y/abs(y).max(),a,g)
# scene 1
for x in np.linspace(.14,M['SENT']-.14,24):key(x+R.uniform(-.012,.012),.1)
fsnap(M['SENT'],.12);add(whoosh(.35,.7,300,4500),M['SENT'],.18)
for q in range(5):add(tick(1900+q*120,.03),M['RESP']+.18+q*.1,.09)
add(whoosh(.3,.9,500,7000),M['GON']-.28,.2);fsnap(M['GON'],.16);thud(M['GON'],.28)
for q in range(12):paper(M['GON']+.12+q*.14,.075)
V2=E['v']==2;LG=1.4;WOW=M['WOW'] if V2 else M['SL']-3;JK=M['JK']
for q in(M['MS'],M['CLD']):poof(q,.22);bubble(q+.03,.12,480)
from scipy.signal import resample
wv=meme('wow');wv=wv[int(.24*SR):int(2.6*SR)];nw=len(wv);k9=np.clip((M['SL']+.12-WOW-np.arange(nw)/SR)/.35,0,1)*np.minimum(1,np.arange(nw)/200)
if V2:
    for c,pn in((0,-1),(1,1)):add(wv[:,c]*k9,WOW,.6,pn)
    fsnap(WOW,.12)
# 30 days of sleep: crickets, two snores, then the alarm
SL=M['SL']
def cricket(t,g,f,pan,n=4):
    # crisp wing pulses with overtones and a tiny echo, so they cut through on a phone
    for p in range(n):
        d=.026;x=T(d);w=np.sin(np.pi*x/d)**1.2;s=(np.sin(2*np.pi*f*x)+.42*np.sin(2*np.pi*1.5*f*x+1)+.25*np.sin(2*np.pi*2*f*x))*w*(.7+.3*np.sign(np.sin(2*np.pi*210*x)))
        for dl,a,pn in((0,1,pan),(.085,.18,-pan*.7),(.17,.08,pan*.3)):add(s,t+p*.041+dl,g*a*(.8+.2*np.sin(np.pi*(p+1)/(n+1))),pn)
def snore(t,g):
    # in: a rough "khrrr" with throat formants; out: a soft "shooo" with a little whistle
    x=T(1.05);u=x/1.05;ph=np.cumsum(27+9*u+1.5*np.sin(2*np.pi*3*x))/SR;pul=np.exp(-(ph%1)*6.5);n=nz(1.05,150,3200);e=np.clip(u/.18,0,1)*np.clip((1-u)/.12,0,1)*(.55+.45*u)
    fm=butter(2,[320,620],'bp',fs=SR,output='sos');f2=butter(2,[1000,1700],'bp',fs=SR,output='sos');z=n*pul;b=1.5*sosfilt(fm,z)+1.1*sosfilt(f2,z)+.35*z+.25*pul*np.sin(2*np.pi*140*x);b=b*e;b=np.tanh(2.2*b/abs(b).max());add(b,t,g)
    x=T(.85);u=x/.85;add(nz(.85,600,3600)*np.sin(np.pi*u)**1.3,t+1.12,g*.26);add(np.sin(2*np.pi*np.cumsum(1050-380*u+14*np.sin(2*np.pi*7*x))/SR)*np.sin(np.pi*u)**2,t+1.16,g*.12)
from scipy.signal import butter,sosfilt
[cricket(q,.34,4350,-.4) for q in ((JK+.30,JK+.72,ev[2]['end']+.12) if not V2 else ())];
if not V2:
    lw=meme('hehe-boy')
    for c,pn in((0,-1),(1,1)):add(lw[:,c]*LG,ev[1]['end']+.05,1,pn)
snore(SL+.42,.38);snore(SL+2.12,.38)
for q in np.arange(SL+.10,M['A3']-.35,.62):cricket(q,.30,4350,-.45)
for q in np.arange(SL+.38,M['A3']-.35,.93):cricket(q,.17,4900,.6,3)
al=T(.62);ring=sum(np.sin(2*np.pi*f*al)*a for f,a in((2093,1),(2637,.7),(4186,.35)))*(.55+.45*np.sign(np.sin(2*np.pi*17*al)))*np.clip((.62-al)/.08,0,1)*np.minimum(1,al/.01);add(ring,M['A3']-.36,.06);add(ring,M['A3']+.02,.03)
ya=T(.6);add(nz(.6,300,1800)*np.sin(np.pi*ya/.6)**2,M['A3']+.28,.05);thud(M['A3']+.36,.3)
fsnap(M['A3']+.95,.14);add(whoosh(.35,.7,300,4000),W(4,0)-.33,.16)
for x in np.linspace(W(4,1),M['A4']-.06,12):key(x+R.uniform(-.015,.015),.1)
# the find
t=T(.7);add(np.sin(2*np.pi*np.cumsum(260*np.exp(-t*3.2)+38)/SR)*np.exp(-t*3.5),M['A4']+.02,.24);poof(M['HIT'],.22);add(boom(.7,80,45,5),M['HIT'],.25)
F=M['FALL'];add(whoosh(.35,.8,300,2500),F,.08)
for q,g in((0,.3),(.33,.14),(.66,.06)):add(boom(.09,420,260,45),F+.4+q,g);add(metal(.12,[2100,3300,5200],40),F+.4+q,g*.4)
add(nz(2.6,120,900)*np.interp(T(2.6),[0,.4,2.3,2.6],[0,1,1,0]),F,.012)
g=T(.16);add(np.sin(2*np.pi*np.cumsum(np.interp(g,[0,.07,.16],[190,95,240]))/SR)*np.sin(np.pi*g/.16),F+.95,.26);add(boom(.06,150,90,40),F+1.08,.2)
add(whoosh(.2,.9,400,4000),M['PALM']-.02,.13);P=M['PALM']+.2;add(nz(.07,500,6500)*np.exp(-T(.07)*70),P,.42);add(boom(.12,260,140,30),P,.3)
for i,q in enumerate(M['knock']):knock(q,.34 if i<3 else .26)
# agent
fsnap(M['A6']+.02,.55);add(metal(.3,[2600,4100],16),M['A6']+.05,.07);add(whoosh(.36,.85,250,3000),M['A6']+.14,.18);thud(M['A6']+.5,.4)
for i in range(5):
    a=M['TOON']+i*.17;poof(a+.2,.13);poof(a+.42,.13);bubble(a,.12,500+i*60)
add(whoosh(.35,.6,300,5000),M['A7']-.05,.2);poof(M['A7']+.12,.18);poof(M['A7']+.6,.14)
L=M['LLM'];poof(L,.2)
for q in np.arange(L-.1,M['PLAN']+.9,.085):bubble(q+R.uniform(0,.04),R.uniform(.05,.12),R.uniform(260,620))
for q in range(4):add(tick(1900+q*160,.03),M['PLAN']+.18+q*.14,.11)
poof(M['ADD'],.22);poof(ev[15]['end'],.18);fsnap(M['TAP'],.2);bubble(M['TAP']+.03,.16,520)
add(whoosh(.35,.6,300,5000),M['A8']-.05,.16);add(whoosh(.14,.9,600,6000),M['HAND']-.14,.16);knock(M['HAND'],.32);poof(M['MCP']-.02,.24)
for q,x in enumerate(M['cards']):poof(x,.24);add(boom(.07,300+q*45,240+q*45,40),x,.14)
for q in range(5):add(tick(2500,.03),M['REM']+q*.07+.05,.09)
# reminder
B=M['BUZZ']
dg=sf.read('sfx/notification.wav')[0];add(dg,B,.62)
x=T(.34);add((np.sin(2*np.pi*172*x)+.5*np.sin(2*np.pi*344*x))*np.interp(x,[0,.02,.32,.34],[0,1,1,0]),B+.62,.07)
for q in np.arange(M['A9']+.05,B,.6):chirp(q,.1,4550,-.5)
cartoon('ooh',ev[21]['end']+.02,.1,1.4);poof(W(21,4),.14)
fsnap(M['DONE'],.2);poof(M['DONE']+.03,.3);cartoon('yay',M['DONE']+.12,.2,1.4)
for q in range(8):paper(M['DONE']+.05+q*.07,.05)
fsnap(M['DONE']+.3,.12)
poof(M['A11']+.1,.18)
for i in range(4):bubble(M['A11']+.4+i*.12,.12,480+i*60)
thud(ev[25]['t']-.1,.24);add(whoosh(.35,.7,300,4000),ev[26]['t']-.3,.15)
for q in range(2):
    s0=ev[26]['t']+.1;st=(M['A13']-s0)/2
    for x in np.linspace(s0+q*st+.03,s0+(q+.5)*st,9):key(x,.055)
thud(M['A12']+.03,.36);add(whoosh(.45,.8,250,2600),M['A12'],.13);bubble(M['A12']+.2,.1,520);bubble(M['A12']+.62,.12,620)
S_=W(27,1)+.1;q=M['A13']
while q<S_-.05:add(whoosh(.16,.5,900,6000),q,.13);key(q+.08,.05);q+=.17                                   # thumb-scrolling, then a dead stop
thud(S_,.4);fsnap(S_,.16)
for i in range(3):poof(W(27,3)-.03+i*.13,.16);bubble(W(27,3)+i*.13,.09,440+i*90)
I_=ev[28]['t']-.1;add(whoosh(.25,.7,400,4000),I_-.12,.1);poof(I_,.18);bubble(I_+.3,.11,600)
N_=W(28,3)+.1;x=T(.05);add(np.sin(2*np.pi*190*x)*np.exp(-x*90),N_,.4);add(nz(.02,1800,8000)*np.exp(-T(.02)*200),N_,.22)
for k,f in enumerate((783.99,1046.5)):x=T(.4);add((np.sin(2*np.pi*f*x)+.2*np.sin(4*np.pi*f*x))*np.exp(-x*10)*np.minimum(1,x/.003),N_+.62+k*.09,.11)
U_=W(29,4);bubble(ev[29]['t'],.1,380)
for k,f in enumerate((523.25,659.26,783.99,1046.5)):x=T(.35);add((np.sin(2*np.pi*f*x)+.3*np.sign(np.sin(2*np.pi*f*x))*.3)*np.exp(-x*12)*np.minimum(1,x/.003),U_+k*.065,.12)   # level up
FT=M['FT'];x=T(.05);add(np.sin(2*np.pi*190*x)*np.exp(-x*90),FT,.55);add(nz(.02,1800,8000)*np.exp(-T(.02)*200),FT,.3)                # finger tap
for q,(f0,f1,g) in enumerate(((620,930,.34),(1174.7,1174.7,.20),(1760,1760,.22))):                                                    # "followed": a pop, then two quick bright notes
    x=T(.09 if q==0 else .5);f=f0+(f1-f0)*np.minimum(1,x/.05);y_=np.sin(2*np.pi*np.cumsum(f)/SR)+(.25*np.sin(4*np.pi*np.cumsum(f)/SR) if q else 0);add(y_*np.exp(-x*(30 if q==0 else 9))*np.minimum(1,x/.003),FT+(.07,.13,.22)[q],g)
fx=o.copy();o[:]=0;hum(M['A6']+.6,M['A9']-.1,.05);hum(M['A10']+.2,D-.1,.05);hm=o.copy()
v=np.load('voice_l.npy');v=np.pad(v,(0,max(0,N-len(v))))[:N];env=uf(np.abs(v),4800,mode='constant');dk=1-.6*np.clip(env/.05,0,1)
fx*=.64*dk[:,None];hm*=(1-.35*np.clip(env/.05,0,1))[:,None];hm*=0
for i in(7,8,9,10,13,19,23,27,28,29):
    a,b=int((ev[i]['t']-.05)*SR),int((ev[i]['end']+.05)*SR);w_=np.ones(N);w_[a:b]=.74;fx*=uf(w_,960)[:,None]
mu=np.load('sky.npy')*10**(-35/20);sl=uf(np.abs(v),12000,mode='constant');mu*=(1-.6*np.clip(sl/.03,0,1))[:,None];import sys;NM=len(sys.argv)>1;mu*=0 if NM else 1
ci=np.load('cine.npy')*.72*(1-.62*np.clip(sl/.03,0,1))[:,None]
v=v*10**(2.8/20);pk=uf(np.abs(v),240,mode='constant');v=v/np.maximum(1,pk/.2)**.35   # his voice up; only the loudest syllables are eased

y=fx+mu+ci+v[:,None];y[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None];y=np.tanh(y*1.05)
w=wave.open('mix8nm.wav' if NM else 'mix9.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);s=lambda x,a,b:x[int(a*SR):int(b*SR)]
print('peak',abs(y).max(),'hum alone',db(s(hm,18,33)),'aww',db(s(fx,P+.2,P+.8)),'crickets',db(s(fx,F+.45,P-.2)),'buzz',db(s(fx,B,B+.4)))
print('voice minus effects per line:',[round(db(s(v,e['t'],e['end']))-db(s(fx,e['t'],e['end'])),1) for e in ev])

print('voice minus music:',[round(float(db(s(v,e['t'],e['end']))-db(s(mu,e['t'],e['end']))),1) for e in ev])
print('music in cricket silence',db(s(mu,M['A4']+.1,M['A6'])),'opening',db(s(mu,0,.3)),'end',db(s(mu,M['A12'],D-.4)))

from scipy.signal import butter,sosfilt
h=butter(2,250,'hp',fs=SR,output='sos');vh=sosfilt(h,v);bh=sosfilt(h,fx+mu+ci,axis=0)
print('voice minus everything, speech range:',[round(float(db(s(vh,e['t'],e['end']))-db(s(bh,e['t'],e['end']))),1) for e in ev])
print('cine in crickets',db(s(ci,M['FALL']+.5,M['A5']-.1)),'A6',db(s(ci,M['A6'],M['A6']+.2)),'logo',db(s(ci,M['A12'],M['A12']+.25)))

print('wow',db(s(fx,WOW+.1,WOW+.8)),'voice joke',db(s(v,ev[2]['t'],ev[2]['end'])),'billionaire',db(s(v,ev[1]['t'],ev[1]['end'])))

print('snore',db(s(fx,SL+.6,SL+1.4)),'sleep crickets',db(s(fx,SL+.1,SL+.45)),'music agent',db(s(mu,M['A6'],M['A9'])),'music peak',db(s(mu,M['DONE'],M['A12'])))

if not V2:print('hehe boy',db(s(fx,ev[1]['end']+.1,JK-.05)),'after cut',db(s(y,JK+.02,JK+.25)),'joke',db(s(v,ev[1]['t'],ev[1]['end'])))
