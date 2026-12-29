import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
SR=48000;x,_=sf.read('audio/recording-13.wav')
# (event, source start, source end, gap before, [(word, source start)...])
import sys,math
VER=int(open('ver').read());GAP=5.2 if VER==1 else 6.3
S=[(0,600.37,601.64,.30,'Teach 600.40 me 600.61 agentic 600.80 memory 601.28'),(0,602.58,602.99,.07,'and 602.60 make 602.80'),(0,603.48,604.37,.05,'a 603.49 20-day 603.55 plan. 604.03'),
(1,200.72,201.60,.24,'Plan 200.76 toh 201.02 ban 201.14 gaya. 201.34'),
(1,202.24,205.40,.16,'Ab 202.27 soch 202.50 raha 202.80 hoon, 203.00 Microsoft 203.40 mein 204.18 jaoon 204.32 ya 204.62 Claude 204.88 mein, 205.21'),
(1,205.92,208.32,.14,'kyunke 205.95 ek 206.20 naye 206.34 CEO 206.62 ki 207.11 bhi 207.23 toh 207.34 zaroorat 207.45 hogi 207.82 na. 208.05'),
(2,300.58,300.92,2.35,'Kya 300.63'),(2,301.27,301.99,.32,'thanda 301.31 joke 301.55 tha. 301.77'),
(3,12.86,14.99,GAP,'Okay, 12.88 chalo, 13.46 aaj 13.77 kuch 13.89 naya 14.07 seekhte 14.25 hain. 14.65'),
(3,15.34,16.22,.18,'Ek 15.35 kaam 15.53 karta 15.75 hoon, 16.03'),
(4,16.50,18.18,.16,'AI 16.52 se 16.81 ek 17.06 plan 17.26 bana 17.51 leta 17.76 hoon, 17.96'),
(4,18.27,20.21,.10,'taake 18.28 main 18.55 us 18.92 ke 19.10 saath 19.22 stick 19.45 reh 19.75 sakoon. 19.92'),
(5,107.97,108.22,.97,'Hain? 107.98'),(6,108.47,108.86,.22,'Yeh 108.48 kya? 108.67'),
(7,24.60,26.22,2.75,"The 24.66 plan 24.79 wasn't 25.14 the 25.45 problem, 25.58"),
(8,26.64,27.74,.20,'woh 26.68 toh 26.82 chat 26.93 mein 27.16 hi 27.27 reh 27.36 gaya. 27.55'),
(9,28.30,28.90,.32,'So 28.33 I 28.50 built 28.58'),(9,29.40,30.70,.12,'an 29.42 AI 29.83 agent 30.27'),
(10,31.19,31.94,.18,'that 31.24 helps 31.45 you 31.71'),(11,31.94,33.05,0,'to 31.97 stick 32.13 to 32.41 your 32.55 plan. 32.79'),
(12,34.715,35.32,.45,'The 34.73 brain, 34.90'),(12,35.56,36.05,.16,'the 35.62 LLM, 35.77'),(13,36.05,36.84,0,'makes 36.07 the 36.35 plan. 36.49'),
(14,37.19,37.82,.28,'Phir 37.20 sochta 37.35 hai, 37.68'),
(15,39.95,40.68,.30,'phir 39.97 poochta 40.17 hai: 40.51'),(15,41.04,41.66,.20,'add 41.08 kar 41.27 doon? 41.45'),
(16,42.90,43.62,.50,'I 42.96 say 43.07 yes. 43.26'),
(17,44.14,45.12,.32,'Toh 44.17 apne 44.29 haathon 44.56 se, 44.88'),(18,100.76,101.74,.16,'MCP 100.79 tools, 101.24'),
(19,47.46,49.0,.18,'us 47.48 task 47.68 ko 47.97 add 48.18 kar 48.42 deta 48.56 hai, 48.76'),(20,49.0,50.04,0,'reminder 49.04 ke 49.52 saath. 49.68'),
(21,53.52,54.05,1.85,'This 53.56 time, 53.74'),(21,54.72,55.84,.12,'the 54.76 plan 54.91 sticks 55.17 to 55.48 me. 55.61'),
(22,59.03,59.665,.62,'Day 59.06 1 59.26'),(23,59.665,60.06,0,'done. 59.68'),
(24,61.14,62.35,1.10,'This 61.17 was 61.32 my 61.61 use 61.79 case. 62.01'),(25,62.35,63.10,0,"What's 62.38 yours? 62.72"),
(26,105.72,107.32,.34,'What 105.74 do 106.03 you 106.15 want 106.27 your 106.49 agent 106.71 to 106.98 do? 107.11'),
(27,700.80,702.90,.36,'So 700.82 stop 701.20 scrolling, 701.52 start 702.24 learning. 702.56'),(28,703.60,704.54,.14,'Install 703.64 the 703.98 app 704.12 now, 704.30'),(29,704.54,705.48,0,'your 704.58 brain 704.84 deserves 705.05'),(29,705.66,706.42,.05,'an 705.68 upgrade 705.86 too. 706.18'),(30,707.40,708.52,.26,'Follow 707.44 TechAssassin. 707.80')]
y2,_=sf.read('audio/recording-14.wav');x=np.concatenate([x,np.zeros(100*SR-len(x)),y2])
for s0,f in((200,'audio/recording-15.wav'),(300,'audio/recording-16.wav'),(400,'audio/recording-17.wav'),(500,'audio/recording-19.wav'),(600,'audio/recording-20.wav'),(700,'audio/recording-36.wav')):x=np.concatenate([x,np.zeros(s0*SR-len(x)),sf.read(f)[0]])   # retakes from Recording 14 sit at 100 s
if VER==2:S=[q for q in S if q[0]!=2]
h=sosfilt(butter(2,85,'hp',fs=SR,output='sos'),x);h=h+.28*sosfilt(butter(2,[2300,6000],'bp',fs=SR,output='sos'),h)
lv=lambda z:(lambda r:20*np.log10(np.sqrt((r[r>np.percentile(r,55)]**2).mean())+1e-9))(np.array([np.sqrt((z[i:i+960]**2).mean()) for i in range(0,max(1,len(z)-960),960)]))
TG=-22.487508683221392   # loudness every line is matched to, in dB
g0={}
for e,a,b,_,_ in S:g0.setdefault(e,[]).append(h[int(a*SR):int(b*SR)])
G={e:TG-lv(np.concatenate(v)) for e,v in g0.items()};G[28]=G[29]=(G[28]+G[29])/2;print('gain dB',{e:round(q,1) for e,q in G.items()})
t=0;ev={};out=np.zeros(SR*80)
for e,a,b,gap,ws in S:
    if a==12.86:t=math.ceil(t*30)/30   # keeps both versions frame-aligned from here on
    t+=gap;z=h[int(a*SR):int(b*SR)].copy();f=min(240,len(z)//4)
    if gap>0 or t<1:z[:f]*=np.linspace(0,1,f)
    z[-f:]*=np.linspace(1,0,f) if not any(q[1]==b and q[3]==0 for q in S) else 1
    z*=10**(G[e]/20);z=np.tanh(z/.42)*.42;i=int(t*SR);out[i:i+len(z)]+=z;q=ws.split();W=[(q[k],t+float(q[k+1])-a) for k in range(0,len(q),2)];d=t+b-a;W=[[w,round(s,4),round(W[k+1][1] if k+1<len(W) else d,4)] for k,(w,s) in enumerate(W)]
    r=ev.setdefault(e,dict(t=W[0][1],end=0,w=[]));r['w']+=W;r['end']=round(d,4);t=d
if VER==2:ev[2]=dict(t=ev[1]['end'],end=ev[1]['end']+.02,w=[])
n=int(np.ceil((t+2.1)*30));D=n/30;v=out[:int(D*SR)];np.save('voice_l.npy',v)
r=np.array([np.sqrt((v[i*1600:i*1600+1600]**2).mean()) for i in range(n)]);env=np.clip(r/np.percentile(r[r>.004],90),0,1)**.8;env[r<.0025]=0
json.dump(dict(v=VER,dur=round(D,4),ev=[ev[i] for i in range(31)],env=env.round(3).tolist()),open('ev.json','w'))
print('dur',round(D,2),'frames',n,'peak',round(abs(v).max(),2));print([(i,round(ev[i]['t'],2)) for i in ev]);sf.write('voice_new.wav',v,SR)
