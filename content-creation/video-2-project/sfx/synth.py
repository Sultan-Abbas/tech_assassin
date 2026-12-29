import numpy as np, wave
SR=48000;N=SR*10;o=np.zeros((N,2));R=np.random.default_rng(5)
def add(x,t,g=1,pan=0):
    i=int(t*SR);x=x[:max(0,N-i)];o[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.414;o[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.414
T=lambda d:np.arange(int(d*SR))/SR
def filt(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);F*=1/(1+(f/hi)**6)*(1-1/(1+(f/max(lo,1))**4));return np.fft.irfft(F,len(x))
nz=lambda d,lo,hi:(lambda y:y/np.abs(y).max())(filt(R.standard_normal(int(d*SR)),lo,hi))
def boom(d=1.2,f0=130,f1=38,k=5):
    t=T(d);f=f1+(f0-f1)*np.exp(-t*22);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*k)
def whoosh(d,peak=.7,lo=300,hi=4500):
    t=T(d)/d;e=np.where(t<peak,(t/peak)**2.5,((1-t)/(1-peak))**2);return nz(d,lo,hi)*e
def metal(d,fs,k):
    t=T(d);return sum(np.sin(2*np.pi*f*t+i)*np.exp(-t*k*(1+i*.35))/(1+i*.4) for i,f in enumerate(fs))
def tick(f=2400,d=.03):
    t=T(d);return (np.sin(2*np.pi*f*t)*.5+R.standard_normal(len(t))*.5)*np.exp(-t*170)
# quiet air, no notes
add(nz(10,60,500)*np.interp(T(10),[0,.3,5.9,6.05,6.3,9.7,9.75],[0,1,1,.2,1,1,0]),0,.02)
def breath(d,inhale=True):
    t=T(d)/d;x=sum(g*nz(d,f*.8,f*1.25) for f,g in ([(900,.5),(1900,1),(3300,.7)] if inhale else [(500,1),(1200,.7),(2400,.35)]))
    e=np.where(t<.8,(t/.8)**1.4,((1-t)/.2)) if inhale else np.where(t<.15,t/.15,((1-t)/.85)**1.6)
    x=x*e;return x/np.abs(x).max()
# title hit, sewing machine running
add(boom(.8,110,45,6),0,.45);add(nz(.12,800,6000)*np.exp(-T(.12)*40),0,.2)
for i,x in enumerate(np.arange(.12,1.9,.1013)): add(tick(1500 if i%2 else 2300),x,.16,-.2);add(boom(.06,160,90,50),x,.1,-.2)
add(whoosh(.7,.8,200,1800),.35,.13,.6);add(whoosh(.36,.92,400,7000),1.6,.55,.3)
# smash
H=1.95;add(boom(1.4,170,36,4),H,1);add(nz(.5,150,9000)*np.exp(-T(.5)*11),H,.7);add(metal(1.1,[523,811,1240,1873,2790,3911],5),H,.13)
for _ in range(70): add(metal(.14,[R.uniform(1400,6500)],45)+.4*tick(R.uniform(2000,6000),.14),H+.05+R.exponential(.2),R.uniform(.02,.09),R.uniform(-.8,.8))
# eighty small hits
for i in range(80):
    x=2.5+i/79*1.05;add(boom(.12,240,95,35),x,.13,R.uniform(-.7,.7));add(nz(.05,900,8000)*np.exp(-T(.05)*90),x,.1+.05*i/80,R.uniform(-.7,.7))
add(boom(.9,120,40,5),3.56,.6)
# sign: drop, thread snaps, fall
add(whoosh(.3,.6,300,2500),3.86,.2);add(tick(700,.05),4.15,.2)
def snap(): 
    a=nz(.06,1500,11000)*np.exp(-T(.06)*90);t=T(.35);p=np.sin(2*np.pi*(190+160*np.exp(-t*30))*t)*np.exp(-t*14);p[:len(a)]+=a*1.3;return p
add(snap(),4.42,.42,.5);add(snap(),4.9,.5,-.5);add(whoosh(.45,.5,150,1600),4.95,.35);add(boom(.9,90,34,5),5.42,.6);add(nz(.2,150,2500)*np.exp(-T(.2)*25),5.42,.22)
# riser into Today
add(whoosh(.62,.97,500,9000),5.48,.4);add(boom(1.1,150,42,5),6.1,.8);add(nz(.35,1000,12000)*np.exp(-T(.35)*12),6.1,.22)
add(breath(.55),5.5,.3)
add(breath(.6,False),6.45,.22)
# heartbeat and hammer rising
for x in [6.8,7.55,8.2,8.75]: add(boom(.22,85,48,16),x,.55);add(boom(.2,75,44,18),x+.17,.38)
add(whoosh(.75,.8,200,2200),7.2,.2,.6);add(whoosh(.3,.85,400,5000),8.52,.32,.4)
add(breath(.75),7.75,.28)
add(breath(.6),8.85,.36)
o[int(9.75*SR):]*=np.exp(-np.arange(N-int(9.75*SR))/SR*60)[:,None]
o=np.tanh(o*1.15);o*=.89/np.abs(o).max()
w=wave.open('sfx.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes());w.close()
